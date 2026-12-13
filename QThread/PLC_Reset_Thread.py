"""PLC reset requests and status/X1 event monitor; GUI never performs PLC I/O."""
import threading
import time
import secrets
from pymodbus.client import ModbusTcpClient
from PySide6.QtCore import QThread, Signal
from PLC.PLC_Lib.PLC_Status import (read_motion_status, read_reset_status, RESET_REQUEST, RESET_CANCEL,
                               RESET_IDENTITY, RESET_MAGIC, RESET_STATES, START_SESSION)


class PLC_Reset_Thread(QThread):
    """默认执行复位；monitor_only=True 时持续监视复位状态和 X1 事件。"""

    status = Signal(object)
    start_pressed = Signal(object, int)
    result = Signal(bool,str)

    def __init__(self, host, port=502, device_id=1, parent=None, cancel_only=False, *, monitor_only=False):
        super().__init__(parent)
        self.host,self.port,self.device_id=host,port,device_id
        self.cancel=threading.Event()
        self.cancel_only=cancel_only
        self.monitor_only=monitor_only
        self._start_lock=threading.Lock()
        self._start_enabled=False
        self._start_epoch=0

    def set_start_enabled(self,enabled):
        with self._start_lock:
            if bool(enabled)!=self._start_enabled:
                self._start_enabled=bool(enabled)
                self._start_epoch+=1

    def start_permission(self):
        with self._start_lock:
            return self._start_enabled,self._start_epoch

    def invalidate_start_events(self):
        with self._start_lock:
            self._start_epoch+=1

    def run(self):
        client=ModbusTcpClient(self.host,port=self.port,timeout=0.3 if self.monitor_only else 0.5,retries=0)
        if self.monitor_only:
            last=object()
            epoch=-1
            session=None
            synchronized=False
            counter=None
            handshake_deadline=0
            try:
                while not self.cancel.is_set():
                    event=None
                    try:
                        if not client.connect(): raise RuntimeError('PLC disconnected')
                        status=read_motion_status(client,self.device_id,include_start=True)
                        key=(status.reset_stage,status.reset_event,status.reset_source,status.reset_error)
                        if synchronized and status.start_session!=session:
                            self.invalidate_start_events()
                        enabled,current_epoch=self.start_permission()
                        if epoch!=current_epoch or session is None or (synchronized and status.start_session!=session):
                            # Establish a NEW baseline on connect, idle/busy transitions and PLC restart.
                            # Events collected while offline/busy are never replayed.
                            epoch=current_epoch
                            session=0
                            if enabled:
                                session=secrets.randbelow(65535)+1
                                if session==status.start_session:session=session%65535+1
                            reply=client.write_register(START_SESSION,session,device_id=self.device_id)
                            if reply is None or reply.isError():raise RuntimeError('X1会话许可写入失败')
                            synchronized=False
                            counter=status.start_event
                            handshake_deadline=time.monotonic()+3
                        elif status.start_session==session:
                            if synchronized and enabled and status.start_event!=counter:
                                event=(status,current_epoch)
                            counter=status.start_event
                            synchronized=True
                        elif time.monotonic()>=handshake_deadline:
                            raise RuntimeError('PLC未回显X1会话许可，请下载新版PLC工程')
                        if self.start_permission()!=(enabled,current_epoch):
                            event=None
                    except Exception:
                        self.invalidate_start_events()
                        client.close()
                        status,key=None,None
                        session=None
                        synchronized=False
                    if key!=last:
                        self.status.emit(status)
                        last=key
                    if event is not None:
                        self.start_pressed.emit(*event)
                    self.cancel.wait((0.2 if synchronized else 0.02) if status else 1.0)
            finally:
                client.close()
            return

        requested=False
        def write(address,value):
            response=client.write_coil(address,value,device_id=self.device_id)
            if response is None or response.isError(): raise RuntimeError(f'复位命令 M{address} 写入失败')
        try:
            if not client.connect(): raise RuntimeError('PLC 连接失败，未请求复位。')
            identity=client.read_holding_registers(RESET_IDENTITY,count=1,device_id=self.device_id)
            if identity is None or identity.isError() or identity.registers != [RESET_MAGIC]:
                raise RuntimeError('PLC 尚未接入工位1复位接口，请先编译下载新版工程。')
            initial=read_reset_status(client,self.device_id)
            event=initial.reset_event
            accepted=initial.resetting
            if self.cancel_only:
                if not accepted:
                    self.result.emit(True,'PLC 当前没有正在执行的复位。')
                    return
                self.cancel.set()
            if not accepted:
                write(RESET_REQUEST,False)
                if self.cancel.wait(0.05): raise RuntimeError('复位请求已取消，未触发回零。')
                requested=True  # a lost write reply must never be retried
                try:
                    write(RESET_REQUEST,True)
                    time.sleep(0.05)
                finally:
                    write(RESET_REQUEST,False)
            deadline=time.monotonic()+155
            ack_deadline=time.monotonic()+3
            cancel_sent=False
            while True:
                if self.cancel.is_set() and not cancel_sent:
                    write(RESET_CANCEL,True)
                    cancel_sent=True
                status=read_reset_status(client,self.device_id)
                self.status.emit(status)
                accepted=accepted or status.reset_event!=event
                if accepted and status.reset_stage in (10,14,15):
                    success=status.reset_stage==10 and not cancel_sent
                    self.result.emit(success,RESET_STATES[status.reset_stage]+f'；原因码 {status.reset_error}')
                    return
                if not accepted and time.monotonic()>=ack_deadline:
                    raise RuntimeError('PLC 未确认复位请求，未自动重发。')
                if time.monotonic()>=deadline: raise RuntimeError('等待PLC复位结果超时。')
                time.sleep(0.05)
        except Exception as exc:
            message=str(exc)
            if requested or 'initial' in locals() and initial.resetting:
                try:
                    write(RESET_CANCEL,True)
                    message+='；已请求取消复位，尚未确认三轴停止，请检查现场状态。'
                except Exception:
                    message+='；取消复位通讯失败，无法确认停止，请使用现场停止装置。'
            self.result.emit(False,message)
        finally:
            client.close()
