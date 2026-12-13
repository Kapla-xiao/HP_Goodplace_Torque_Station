"""Eleven contiguous motion signals; X4 reset and X1 start use independent blocks."""
from dataclasses import dataclass

STATUS_ADDRESS = 6100
STATUS_COUNT = 11
RESET_STATUS_ADDRESS = 6160
RESET_STATUS_COUNT = 4
START_STATUS_ADDRESS = 6170
START_STATUS_COUNT = 2
START_SESSION = 6171
RESET_REQUEST = 6600
RESET_CANCEL = 6601
RESET_IDENTITY = 6164
RESET_MAGIC = 0x5253
RESET_ACTIVE_STATES = (*range(1,10),11,12,13)
RESET_STATES = {0:'待机',1:'停止准备',2:'请求三轴停止',3:'等待三轴停止',
                4:'Z 轴回零准备',5:'请求 Z 轴回零',6:'等待 Z 轴回零',
                7:'双旋转轴回零准备',8:'请求双旋转轴回零',9:'等待双旋转轴回零',
                10:'复位完成',11:'异常停止准备',12:'请求异常停止',13:'等待异常停止',
                14:'复位未完成，三轴已停止',15:'无法确认三轴停止'}


@dataclass(frozen=True)
class MotionStatus:
    nut_moving: bool
    nut_stopped: bool
    nut_forward: bool
    nut_reverse: bool
    force_moving: bool
    force_stopped: bool
    force_forward: bool
    force_reverse: bool
    can_plot: bool
    ready: bool
    can_calculate: bool
    reset_stage: int = 0
    reset_event: int = 0
    reset_source: int = 0
    reset_error: int = 0
    start_event: int = 0
    start_session: int = 0

    @property
    def resetting(self):
        return self.reset_stage in RESET_ACTIVE_STATES

    @classmethod
    def from_words(cls, words):
        # 15/17 are assembled host snapshots, never a contiguous PLC read.
        if len(words) not in (11, 15, 17) or any(value not in (0, 1) for value in words[:11]):
            raise RuntimeError("PLC 状态 D6100～D6110 无效：必须连续返回 11 个 0/1。")
        result = cls(*(bool(value) for value in words[:11]), *words[11:])
        if not 0 <= result.start_event <= 65535 or not 0 <= result.start_session <= 65535:
            raise RuntimeError('PLC X1启动状态 D6170～D6171 无效。')
        if (result.reset_stage not in RESET_STATES or not 0 <= result.reset_event <= 65535
                or result.reset_source not in (0,1,2) or not 0 <= result.reset_error <= 6):
            raise RuntimeError("PLC 复位状态 D6160～D6163 无效。")
        for prefix in ("nut", "force"):
            moving, stopped, forward, reverse = (
                getattr(result, prefix + '_' + key)
                for key in ("moving", "stopped", "forward", "reverse"))
            if (moving and stopped) or (forward and reverse) or ((forward or reverse) and not moving):
                raise RuntimeError("PLC 运动/停止/方向信号矛盾，已拒绝继续执行。")
        direction = result.force_forward or result.force_reverse
        if result.can_plot and (not direction or result.resetting or result.reset_stage == 15):
            raise RuntimeError("PLC 可绘图信号与测力轴方向状态不一致。")
        if result.ready and not (not result.resetting and result.reset_stage != 15
                                 and result.nut_stopped and result.force_stopped
                                 and not any(words[i] for i in (0, 2, 3, 4, 6, 7))):
            raise RuntimeError("PLC 准备好信号与轴状态不一致。")
        return result

    def summary(self):
        def axis(prefix):
            if getattr(self, prefix + '_forward'):
                return '正转'
            if getattr(self, prefix + '_reverse'):
                return '反转'
            if getattr(self, prefix + '_moving'):
                return '运动中'
            return '已停止' if getattr(self, prefix + '_stopped') else '未就绪'
        return (f"螺母轴：{axis('nut')}；测力轴：{axis('force')}；"
                f"可绘图：{int(self.can_plot)}；准备好：{int(self.ready)}；"
                f"可计算：{int(self.can_calculate)}")


def read_words(client, address, count, device_id):
    reply = client.read_holding_registers(address, count=count, device_id=device_id)
    if reply is None or reply.isError():
        raise RuntimeError(f'D{address}读取失败：{reply}')
    if len(reply.registers) != count:
        raise RuntimeError(f'需要返回 D{address}～D{address+count-1} 共 {count} 个寄存器。')
    return list(reply.registers)


def read_reset_status(client, device_id=1):
    """Reset worker needs only its own four words, not the motion or X1 blocks."""
    return MotionStatus.from_words([0]*11 + read_words(client, RESET_STATUS_ADDRESS,
                                                     RESET_STATUS_COUNT, device_id))


def read_motion_status(client, device_id=1, *, include_reset=False, include_start=False, contiguous=False):
    try:
        if not (include_reset or include_start):
            return MotionStatus.from_words(read_words(client, STATUS_ADDRESS, STATUS_COUNT, device_id))
        if contiguous and include_reset and not include_start:
            # 一次读 D6100～D6163：同一请求内的运动与复位状态来自同一时刻，无需前后两次读复位。
            words = read_words(client, STATUS_ADDRESS,
                               RESET_STATUS_ADDRESS + RESET_STATUS_COUNT - STATUS_ADDRESS, device_id)
            motion, after = words[:STATUS_COUNT], words[RESET_STATUS_ADDRESS - STATUS_ADDRESS:]
            MotionStatus.from_words(motion)
            if after[0] in RESET_ACTIVE_STATES or after[0] == 15:
                motion[8] = motion[9] = 0
            return MotionStatus.from_words(motion + after)
        # Independent blocks can straddle a reset transition. Read the reset
        # stage/event on both sides, so stale ready bits cannot hide an X4 reset.
        for _ in range(3):
            before = read_words(client, RESET_STATUS_ADDRESS, RESET_STATUS_COUNT, device_id)
            motion = read_words(client, STATUS_ADDRESS, STATUS_COUNT, device_id)
            start = read_words(client, START_STATUS_ADDRESS, START_STATUS_COUNT, device_id) if include_start else []
            after = read_words(client, RESET_STATUS_ADDRESS, RESET_STATUS_COUNT, device_id)
            reset_owns_axes = after[0] in RESET_ACTIVE_STATES or after[0] == 15
            if before == after or reset_owns_axes:
                MotionStatus.from_words(motion)  # Validate the motion block on its own.
                if reset_owns_axes:
                    # D6160 can change earlier in a PLC scan than the final motion
                    # publication. Reset ownership overrides the previous ready/plot
                    # bits; never treat this transition as a competing stop request.
                    motion[8] = motion[9] = 0
                return MotionStatus.from_words(motion + after + start)
        raise RuntimeError('读取期间复位状态持续变化，无法获得一致状态。')
    except Exception as exc:
        raise RuntimeError(f"PLC 状态读取失败（运动D6100～D6110，复位D6160，启动D6170）：{exc}；"
                           "请确认新版 PLC 工程已编译下载并处于 RUN 状态。") from exc
