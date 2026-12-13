"""QTextBrowser 日志显示工具。"""

from PySide6.QtCore import QDateTime, QObject, Signal, Slot
from PySide6.QtGui import QTextCursor


class PlotLog(QObject):
    """将带时间和级别的日志安全地显示到 QTextBrowser。"""

    _write_requested = Signal(str, str)
    _clear_requested = Signal()

    def __init__(self, text_browser, max_lines=1000, show_timestamp=True):
        super().__init__(text_browser)
        self.text_browser = text_browser
        self.show_timestamp = bool(show_timestamp)
        self.max_lines = max(1, int(max_lines))
        document = self.text_browser.document()
        document.setMaximumBlockCount(0)
        self._entry_count = int(not document.isEmpty())
        self._document_revision = document.revision()
        self._write_requested.connect(self._append_to_browser)
        self._clear_requested.connect(self._clear_browser)

    def append(self, message, level="INFO"):
        """追加一条日志；可从主线程或工作线程调用。"""
        self._write_requested.emit(str(message), str(level).upper())

    def info(self, message):
        self.append(message, "INFO")

    def warning(self, message):
        self.append(message, "WARNING")

    def error(self, message):
        self.append(message, "ERROR")

    def clear(self):
        self._clear_requested.emit()

    @Slot(str, str)
    def _append_to_browser(self, message, level):
        document = self.text_browser.document()
        if document.revision() != self._document_revision:
            self._entry_count = int(not document.isEmpty())
        if self._entry_count >= self.max_lines:
            self.text_browser.clear()
            self._entry_count = 0

        parts = []
        if self.show_timestamp:
            parts.append(QDateTime.currentDateTime().toString("yyyy-MM-dd HH:mm:ss"))
        parts.append(level)
        prefix = " ".join(f"[{part}]" for part in parts)
        line = f"{prefix} {message}" if prefix else message

        cursor = self.text_browser.textCursor()
        cursor.movePosition(QTextCursor.MoveOperation.End)
        if not document.isEmpty():
            cursor.insertBlock()
        cursor.insertText(line)
        self.text_browser.setTextCursor(cursor)
        self.text_browser.ensureCursorVisible()
        self._entry_count += 1
        self._document_revision = document.revision()

    @Slot()
    def _clear_browser(self):
        self.text_browser.clear()
        self._entry_count = 0
        self._document_revision = self.text_browser.document().revision()
