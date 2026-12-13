from math import pi, sin

from PySide6.QtCore import QLineF, QPointF, QRectF, Qt, QTimer
from PySide6.QtGui import QColor, QFont, QPainter, QPen
from PySide6.QtWidgets import QSizePolicy, QWidget


class PlotCanvas(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumSize(320, 180)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        self.setAutoFillBackground(False)
        self.setMouseTracking(True)
        self._hover_position = None
        self._hover_sample = None
        self._hover_text = ""
        self.series = []
        self._geometry_key = None
        self._plot_bounds = None
        self._plot_pixels = []
        self._plot_lines = None
        self.show_points = True
        self.x_label = ""
        self.y_label = ""
        self.theme = "dark"
        self.theme_colors = {}
        self.set_theme(self.theme)

    def set_theme(self, selected_theme="dark"):
        self.theme = selected_theme
        if selected_theme == "light":
            self.theme_colors = {
                "grid": QColor(0, 95, 184, 35),
                "axis": QColor("#3B3B3B"),
                "text": QColor("#1F1F1F"),
                "accent": QColor("#005FB8"),
                "used": QColor("#D83B01"),
                "series": [QColor("#005FB8"), QColor("#D83B01"), QColor("#107C10")],
            }
        else:
            self.theme_colors = {
                "grid": QColor(61, 139, 255, 45),
                "axis": QColor("#D7DEE9"),
                "text": QColor("#D7DEE9"),
                "accent": QColor("#3D8BFF"),
                "used": QColor("#FFB347"),
                "series": [QColor("#3D8BFF"), QColor("#F4606C"), QColor("#BEEDC7")],
            }
        self.update()

    def set_series(self, series):
        self.series = series
        self._geometry_key = None
        self._hover_sample = None
        self._hover_text = ""
        self.update()

    def set_show_points(self, show_points):
        self.show_points = bool(show_points)
        self.update()

    def set_axis_labels(self, x_label, y_label):
        self.x_label, self.y_label = x_label, y_label
        self.update()

    def mouseMoveEvent(self, event):
        self._hover_position = event.position()
        self.update()
        super().mouseMoveEvent(event)

    def leaveEvent(self, event):
        self._hover_position = None
        self._hover_sample = None
        self._hover_text = ""
        self.update()
        super().leaveEvent(event)

    def paintEvent(self, event):
        super().paintEvent(event)
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        # 嵌入工位时由 Designer 中的容器提供背景，独立窗口自行绘制背景。
        if self.isWindow():
            painter.fillRect(self.rect(), QColor("#1E1E1E"))

        colors = self.theme_colors
        self._hover_sample = None
        self._hover_text = ""

        margin_left = 80 if self.y_label else 48
        margin_top = 24
        margin_right = 24
        margin_bottom = 60 if self.x_label else 42
        plot_rect = QRectF(
            margin_left,
            margin_top,
            max(1, self.width() - margin_left - margin_right),
            max(1, self.height() - margin_top - margin_bottom),
        )

        painter.setPen(colors["text"])
        painter.setFont(QFont("Segoe UI", 9))
        if self.x_label:
            painter.drawText(QRectF(plot_rect.left(), self.height() - 24, plot_rect.width(), 20),
                             Qt.AlignmentFlag.AlignCenter, self.x_label)
        if self.y_label:
            painter.save()
            painter.translate(18, plot_rect.center().y())
            painter.rotate(-90)
            painter.drawText(QRectF(-plot_rect.height() / 2, -12, plot_rect.height(), 24),
                             Qt.AlignmentFlag.AlignCenter, self.y_label)
            painter.restore()

        key = plot_rect.getRect()
        if self._geometry_key == key:
            # Cache batched lines only when the same geometry is drawn again.
            if self._plot_lines is None:
                self._plot_lines = [
                    [QLineF(left, right)
                     for index, (left, right) in enumerate(zip(pixels, pixels[1:]), 1)
                     if item.get("show_lines", True) and index not in item.get("breaks", ())]
                    for item, pixels in zip(self.series, self._plot_pixels)
                ]
        else:
            self._geometry_key = key
            self._plot_bounds = None
            self._plot_pixels = []
            self._plot_lines = None
            all_points = [point for item in self.series for point in item["points"]]
            if all_points:
                x_values = [point.x() for point in all_points]
                y_values = [point.y() for point in all_points]
                min_x, max_x = min(x_values), max(x_values)
                min_y, max_y = min(y_values), max(y_values)
                if min_x == max_x:
                    min_x -= 1
                    max_x += 1
                if min_y == max_y:
                    min_y -= 1
                    max_y += 1
                x_padding = (max_x - min_x) * 0.08
                y_padding = (max_y - min_y) * 0.12
                min_x -= x_padding
                max_x += x_padding
                min_y -= y_padding
                max_y += y_padding
                self._plot_bounds = (min_x, max_x, min_y, max_y)
                left, bottom = plot_rect.left(), plot_rect.bottom()
                width, height = plot_rect.width(), plot_rect.height()
                span_x, span_y = max_x - min_x, max_y - min_y
                for item in self.series:
                    self._plot_pixels.append([
                        QPointF(left + (point.x() - min_x) / span_x * width,
                                bottom - (point.y() - min_y) / span_y * height)
                        for point in item["points"]
                    ])
        if self._plot_bounds is None:
            painter.setPen(colors["text"])
            painter.drawText(self.rect(), Qt.AlignmentFlag.AlignCenter, "No Data")
            return

        min_x, max_x, min_y, max_y = self._plot_bounds
        colors = self.theme_colors
        painter.setFont(QFont("Segoe UI", 8))

        grid_pen = QPen(colors["grid"], 1)
        axis_pen = QPen(colors["axis"], 1)
        text_pen = QPen(colors["text"], 1)

        ticks = 5
        for index in range(ticks + 1):
            x = plot_rect.left() + index * plot_rect.width() / ticks
            y = plot_rect.top() + index * plot_rect.height() / ticks

            painter.setPen(grid_pen)
            painter.drawLine(QPointF(x, plot_rect.top()), QPointF(x, plot_rect.bottom()))
            painter.drawLine(QPointF(plot_rect.left(), y), QPointF(plot_rect.right(), y))

            x_value = min_x + index * (max_x - min_x) / ticks
            y_value = max_y - index * (max_y - min_y) / ticks

            painter.setPen(text_pen)
            painter.drawText(
                QRectF(x - 22, plot_rect.bottom() + 6, 44, 18),
                Qt.AlignmentFlag.AlignCenter,
                f"{x_value:.1f}",
            )
            painter.drawText(
                QRectF(30 if self.y_label else 2, y - 9,
                       plot_rect.left() - (36 if self.y_label else 8), 18),
                Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter,
                f"{y_value:.1f}",
            )

        painter.setPen(axis_pen)
        painter.drawLine(plot_rect.bottomLeft(), plot_rect.bottomRight())
        painter.drawLine(plot_rect.bottomLeft(), plot_rect.topLeft())
        hover = self._hover_position
        if hover is not None and not plot_rect.contains(hover):
            hover = None
        colors = self.theme_colors
        nearest_distance = float("inf")
        for index, item in enumerate(self.series):
            series_color = (item.get("color") or colors.get(item.get("color_role"))
                            or colors["series"][index % len(colors["series"])])
            points = self._plot_pixels[index]
            if not points:
                continue

            if hover is not None:
                for sample, pixel in zip(item["points"], points):
                    distance = (pixel.x() - hover.x()) ** 2 + (pixel.y() - hover.y()) ** 2
                    if distance <= nearest_distance:
                        nearest_distance = distance
                        self._hover_sample = (item, sample, pixel, series_color)

            painter.setPen(QPen(series_color, 2))
            if item.get("show_lines", True):
                if self._plot_lines is None:
                    breaks = item.get("breaks", ())
                    for point_index, (left, right) in enumerate(zip(points, points[1:]), 1):
                        if point_index not in breaks:
                            painter.drawLine(left, right)
                elif self._plot_lines[index]:
                    painter.drawLines(self._plot_lines[index])

            if item.get("show_points", self.show_points):
                painter.setPen(QPen(series_color, 2))
                painter.setBrush(series_color)
                for point in points:
                    painter.drawEllipse(point, 3.5, 3.5)
        colors = self.theme_colors
        painter.setFont(QFont("Segoe UI", 8))
        painter.setPen(colors["text"])

        x = plot_rect.left() + 8
        y = plot_rect.top() + 8
        for index, item in enumerate(self.series):
            series_color = (item.get("color") or colors.get(item.get("color_role"))
                            or colors["series"][index % len(colors["series"])])
            painter.setPen(QPen(series_color, 2))
            if item.get("show_lines", True):
                painter.drawLine(QPointF(x, y + 6), QPointF(x + 18, y + 6))
            if item.get("show_points", self.show_points):
                painter.setBrush(series_color)
                painter.drawEllipse(QPointF(x + 9, y + 6), 3, 3)
            painter.setPen(colors["text"])
            painter.drawText(QRectF(x + 24, y - 2, max(120, plot_rect.width() - 40), 18),
                             item.get("name", "Series"))
            y += 18
        if self._hover_sample is not None:
            _, sample, pixel, color = self._hover_sample
            # Use the actual stored sample, never an interpolated cursor value.
            lines = [str(round(sample.y()))]
            self._hover_text = "\n".join(lines)
            painter.save()
            painter.setPen(QPen(self.theme_colors["axis"], 1, Qt.PenStyle.DashLine))
            painter.drawLine(QPointF(pixel.x(), plot_rect.top()), QPointF(pixel.x(), plot_rect.bottom()))
            painter.drawLine(QPointF(plot_rect.left(), pixel.y()), QPointF(plot_rect.right(), pixel.y()))
            painter.setPen(QPen(color, 2))
            background = QColor("#FFFFFF" if self.theme == "light" else "#252B34")
            painter.setBrush(background)
            painter.drawEllipse(pixel, 5, 5)

            painter.setFont(QFont("Segoe UI", 9))
            metrics = painter.fontMetrics()
            padding = 10
            line_height = metrics.height() + 3
            width = min(max(metrics.horizontalAdvance(line) for line in lines) + 2 * padding,
                        self.width() - 16)
            height = line_height * len(lines) + 2 * padding
            x, y = self._hover_position.x() + 16, self._hover_position.y() + 16
            if x + width > self.width() - 8:
                x = self._hover_position.x() - width - 16
            if y + height > self.height() - 8:
                y = self._hover_position.y() - height - 16
            box = QRectF(max(8, x), max(8, y), width, height)
            painter.setPen(QPen(self.theme_colors["accent"], 1))
            painter.drawRoundedRect(box, 5, 5)
            painter.setPen(self.theme_colors["text"])
            for row, line in enumerate(lines):
                text = metrics.elidedText(line, Qt.TextElideMode.ElideRight, int(width - 2 * padding))
                painter.drawText(QRectF(box.left() + padding, box.top() + padding + row * line_height,
                                       width - 2 * padding, line_height),
                                 Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter, text)
            painter.restore()


def plot_definition(window, selected_theme="dark"):
    if not hasattr(window, "Plot_Canvas"):
        window.Plot_Canvas = PlotCanvas()
        window.Plot_Template.addWidget(window.Plot_Canvas)
        window.plot_animation_phase = 0.0
        window.plot_animation_timer = QTimer(window)
        window.plot_animation_timer.setInterval(35)
        window.plot_animation_timer.timeout.connect(
            lambda: refresh_animated_sine_points(window)
        )
        window.plot_animation_timer.start()

    window.Plot_Canvas.set_theme(selected_theme)
    refresh_animated_sine_points(window)


def refresh_animated_sine_points(window):
    window.plot_animation_phase = getattr(window, "plot_animation_phase", 0.0) + 0.18
    phase = window.plot_animation_phase
    point_count = 90
    x_min = 0.0
    x_max = 4.0 * pi
    step = (x_max - x_min) / (point_count - 1)

    sine_points_a = []
    sine_points_b = []
    for index in range(point_count):
        x = x_min + step * index
        sine_points_a.append((x, sin(x + phase)))
        sine_points_b.append((x, 0.72 * sin(x * 1.35 - phase * 1.25) + 0.25))

    point_sets = {
        "流动 Sin A": sine_points_a,
        "流动 Sin B": sine_points_b,
    }
    theme = getattr(window, "current_theme", "dark")
    series_colors = (
        ["#005FB8", "#D83B01", "#107C10"]
        if theme == "light"
        else ["#3D8BFF", "#F4606C", "#BEEDC7"]
    )
    series = []
    for index, (name, points) in enumerate(point_sets.items()):
        series.append({
            "name": name,
            "points": [QPointF(float(x), float(y)) for x, y in points],
            "color": QColor(series_colors[index % len(series_colors)]),
        })
    window.Plot_Canvas.set_series(series)
