from collections import deque

from PySide6.QtCore import QPointF, QRectF
from PySide6.QtGui import QColor, QPainter, QPainterPath, QPen
from PySide6.QtWidgets import QWidget


class DataPlotWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.values = deque(maxlen=1000)
        self.setMinimumSize(800, 420)

    def clear_data(self):
        self.values.clear()
        self.update()

    def append_data(self, values):
        self.values.extend(float(value) for value in values)
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.fillRect(self.rect(), QColor("#1E1E1E"))

        plot_rect = QRectF(
            65,
            20,
            max(1, self.width() - 85),
            max(1, self.height() - 65),
        )

        painter.setPen(QPen(QColor("#34404f"), 1))
        for index in range(6):
            y = plot_rect.top() + plot_rect.height() * index / 5
            painter.drawLine(
                QPointF(plot_rect.left(), y),
                QPointF(plot_rect.right(), y),
            )

        painter.setPen(QPen(QColor("#8290a3"), 1))
        painter.drawRect(plot_rect)

        if not self.values:
            painter.drawText(75, 45, "Waiting for data...")
            return

        values = list(self.values)
        minimum = min(values)
        maximum = max(values)
        value_range = maximum - minimum
        if value_range == 0:
            value_range = 1.0

        painter.setPen(QColor("#c5ceda"))
        painter.drawText(5, int(plot_rect.top() + 5), f"{maximum:g}")
        painter.drawText(5, int(plot_rect.bottom()), f"{minimum:g}")

        if len(values) == 1:
            x_step = 0.0
        else:
            x_step = plot_rect.width() / (len(values) - 1)

        path = QPainterPath()
        for index, value in enumerate(values):
            x = plot_rect.left() + index * x_step
            y = plot_rect.bottom() - (
                (value - minimum) / value_range * plot_rect.height()
            )
            point = QPointF(x, y)
            if index == 0:
                path.moveTo(point)
            else:
                path.lineTo(point)

        painter.setPen(QPen(QColor("#2da8ff"), 2))
        painter.drawPath(path)
