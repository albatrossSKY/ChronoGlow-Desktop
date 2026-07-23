import sys
import os
import json
import datetime
from PyQt6.QtCore import Qt, QTimer, QPoint, QRectF, QTime, QDate
from PyQt6.QtGui import (
    QPainter, QColor, QLinearGradient, QFont, QPen, QBrush,
    QPainterPath, QAction, QIcon, QCursor, QPixmap
)
from PyQt6.QtWidgets import (
    QApplication, QWidget, QMenu, QDialog, QVBoxLayout, QHBoxLayout,
    QLabel, QComboBox, QTimeEdit, QLineEdit, QCheckBox,
    QPushButton, QGroupBox, QSpinBox, QSystemTrayIcon
)

CONFIG_FILE = os.path.join(os.path.expanduser("~"), ".chronoglow_desktop_widget.json")
ICON_FILE = os.path.join(os.path.dirname(__file__), "app_icon.ico")

DEFAULT_CONFIG = {
    "slot1": "year",           # "year", "month", "workday", "quarter", "goal", "none"
    "slot2": "workday",        # "year", "month", "workday", "quarter", "goal", "none"
    "slot1_orientation": "horizontal", # "horizontal" or "vertical"
    "slot2_orientation": "horizontal", # "horizontal" or "vertical"
    "theme": "sunset",         # "sunset", "cyberpunk", "aurora", "cosmic"
    "opacity": 0.92,           # 0.4 to 1.0
    "precision": 1,            # 0, 1, 2, 3
    "locked": False,
    "borderless": True,        # True = 100% borderless floating cards
    "always_on_top": True,     # True guarantees visibility over desktop background
    "shift_start": "09:00",
    "shift_end": "17:00",
    "exclude_weekends": True,
    "goal_name": "PROJECT LAUNCH",
    "goal_start": "2026-01-01",
    "goal_target": "2026-12-31",
    "pos_x": -1,
    "pos_y": -1
}

def load_config():
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, "r") as f:
                cfg = json.load(f)
                merged = DEFAULT_CONFIG.copy()
                merged.update(cfg)
                return merged
        except Exception:
            pass
    return DEFAULT_CONFIG.copy()

def save_config(cfg):
    try:
        with open(CONFIG_FILE, "w") as f:
            json.dump(cfg, f, indent=2)
    except Exception as e:
        print("Failed to save config:", e)


# Theme Palette Definition
THEME_PALETTES = {
    "sunset": {
        "bg_glass": QColor(25, 18, 38, 210),
        "border_glass": QColor(255, 255, 255, 95),
        "text_main": QColor(255, 255, 255),
        "text_sub": QColor(255, 255, 255, 200),
        "track_bg": QColor(255, 255, 255, 45),
        "year": [(0.0, QColor("#00c6ff")), (0.5, QColor("#f6d365")), (1.0, QColor("#fda085"))],
        "month": [(0.0, QColor("#80e6ff")), (0.6, QColor("#f395ca")), (1.0, QColor("#ff5e97"))],
        "workday": [(0.0, QColor("#f107a3")), (0.5, QColor("#7b2cbf")), (1.0, QColor("#00f2fe"))],
        "quarter": [(0.0, QColor("#00b09b")), (0.5, QColor("#96c93d")), (1.0, QColor("#00f2fe"))],
        "goal": [(0.0, QColor("#a855f7")), (0.5, QColor("#ec4899")), (1.0, QColor("#f59e0b"))],
    },
    "cyberpunk": {
        "bg_glass": QColor(10, 15, 30, 230),
        "border_glass": QColor(0, 242, 254, 120),
        "text_main": QColor(255, 255, 255),
        "text_sub": QColor(0, 242, 254, 220),
        "track_bg": QColor(0, 242, 254, 45),
        "year": [(0.0, QColor("#ff007f")), (0.5, QColor("#7928ca")), (1.0, QColor("#00f2fe"))],
        "month": [(0.0, QColor("#00f2fe")), (0.5, QColor("#7928ca")), (1.0, QColor("#ff007f"))],
        "workday": [(0.0, QColor("#ffe600")), (0.5, QColor("#ff007f")), (1.0, QColor("#00f2fe"))],
        "quarter": [(0.0, QColor("#00f2fe")), (1.0, QColor("#ffe600"))],
        "goal": [(0.0, QColor("#ff007f")), (1.0, QColor("#ffe600"))],
    },
    "aurora": {
        "bg_glass": QColor(18, 38, 48, 220),
        "border_glass": QColor(114, 246, 215, 100),
        "text_main": QColor(255, 255, 255),
        "text_sub": QColor(200, 255, 240, 210),
        "track_bg": QColor(255, 255, 255, 45),
        "year": [(0.0, QColor("#43e97b")), (0.5, QColor("#38f9d7")), (1.0, QColor("#4facfe"))],
        "month": [(0.0, QColor("#4facfe")), (0.5, QColor("#00f2fe")), (1.0, QColor("#43e97b"))],
        "workday": [(0.0, QColor("#fa709a")), (1.0, QColor("#fee140"))],
        "quarter": [(0.0, QColor("#38f9d7")), (1.0, QColor("#43e97b"))],
        "goal": [(0.0, QColor("#4facfe")), (1.0, QColor("#fa709a"))],
    },
    "cosmic": {
        "bg_glass": QColor(12, 10, 28, 230),
        "border_glass": QColor(139, 92, 246, 100),
        "text_main": QColor(255, 255, 255),
        "text_sub": QColor(200, 190, 255, 200),
        "track_bg": QColor(255, 255, 255, 40),
        "year": [(0.0, QColor("#6366f1")), (0.5, QColor("#a855f7")), (1.0, QColor("#ec4899"))],
        "month": [(0.0, QColor("#ec4899")), (0.5, QColor("#8b5cf6")), (1.0, QColor("#3b82f6"))],
        "workday": [(0.0, QColor("#3b82f6")), (0.5, QColor("#06b6d4")), (1.0, QColor("#10b981"))],
        "quarter": [(0.0, QColor("#8b5cf6")), (1.0, QColor("#ec4899"))],
        "goal": [(0.0, QColor("#6366f1")), (1.0, QColor("#10b981"))],
    }
}


def get_app_icon():
    if os.path.exists(ICON_FILE):
        return QIcon(ICON_FILE)
    
    pixmap = QPixmap(32, 32)
    pixmap.fill(Qt.GlobalColor.transparent)
    painter = QPainter(pixmap)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)

    painter.setBrush(QBrush(QColor("#00f2fe")))
    painter.setPen(Qt.PenStyle.NoPen)
    painter.drawEllipse(2, 2, 28, 28)

    painter.setPen(QPen(QColor("#0f0c1c"), 3, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
    painter.drawLine(8, 12, 24, 12)
    painter.drawLine(8, 20, 18, 20)
    painter.end()
    return QIcon(pixmap)


class DesktopWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.config = load_config()

        self.setWindowTitle("ChronoGlow Desktop Widget")
        self.setWindowIcon(get_app_icon())

        self.apply_window_flags()

        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        self.setMouseTracking(True)

        self.drag_position = QPoint()
        self.is_dragging = False

        # Live timer
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update)
        self.timer.start(100)

        # Initial widget sizing
        target_w, target_h = self.calculate_dimensions()
        self.setFixedSize(target_w + 20, target_h + 20)

        screen = QApplication.primaryScreen()
        if screen:
            screen_geo = screen.geometry()
            px = self.config.get("pos_x", -1)
            py = self.config.get("pos_y", -1)

            if px < 0 or py < 0 or px > screen_geo.width() - 100 or py > screen_geo.height() - 100:
                px = (screen_geo.width() - self.width()) // 2
                py = (screen_geo.height() - self.height()) // 2
                self.config["pos_x"] = px
                self.config["pos_y"] = py
                save_config(self.config)

            self.move(px, py)

        self.init_system_tray()

    def apply_window_flags(self):
        flags = Qt.WindowType.FramelessWindowHint
        if self.config.get("always_on_top", True):
            flags |= Qt.WindowType.WindowStaysOnTopHint

        self.setWindowFlags(flags)

    def init_system_tray(self):
        if QSystemTrayIcon.isSystemTrayAvailable():
            self.tray_icon = QSystemTrayIcon(self)
            self.tray_icon.setIcon(get_app_icon())
            self.tray_icon.setToolTip("ChronoGlow Desktop Widget")

            tray_menu = QMenu()
            tray_menu.setStyleSheet("""
                QMenu {
                    background-color: #1a162b;
                    color: #ffffff;
                    border: 1px solid rgba(255, 255, 255, 0.2);
                    border-radius: 8px;
                    padding: 4px;
                    font-size: 13px;
                }
                QMenu::item { padding: 6px 14px; border-radius: 6px; }
                QMenu::item:selected { background-color: rgba(0, 242, 254, 0.3); color: #00f2fe; }
            """)

            action_settings = QAction("⚙️ Widget Settings...", self)
            action_settings.triggered.connect(self.open_settings_dialog)
            tray_menu.addAction(action_settings)

            action_top = QAction("📌 Keep Always on Top", self)
            action_top.setCheckable(True)
            action_top.setChecked(self.config.get("always_on_top", True))
            action_top.triggered.connect(self.toggle_always_on_top)
            tray_menu.addAction(action_top)

            action_reset = QAction("🎯 Center Widget on Screen", self)
            action_reset.triggered.connect(self.center_on_screen)
            tray_menu.addAction(action_reset)

            tray_menu.addSeparator()

            action_toggle = QAction("👁️ Show / Hide Widget", self)
            action_toggle.triggered.connect(self.toggle_visibility)
            tray_menu.addAction(action_toggle)

            action_quit = QAction("❌ Quit Widget", self)
            action_quit.triggered.connect(QApplication.instance().quit)
            tray_menu.addAction(action_quit)

            self.tray_icon.setContextMenu(tray_menu)
            self.tray_icon.activated.connect(self.on_tray_icon_activated)
            self.tray_icon.show()

    def on_tray_icon_activated(self, reason):
        if reason == QSystemTrayIcon.ActivationReason.Trigger:
            self.toggle_visibility()

    def toggle_visibility(self):
        if self.isVisible():
            self.hide()
        else:
            self.show()
            self.raise_()
            self.activateWindow()

    def center_on_screen(self):
        screen = QApplication.primaryScreen()
        if screen:
            geo = screen.geometry()
            self.move((geo.width() - self.width()) // 2, (geo.height() - self.height()) // 2)
            self.config["pos_x"] = self.x()
            self.config["pos_y"] = self.y()
            save_config(self.config)
            self.show()
            self.raise_()
            self.activateWindow()

    def toggle_always_on_top(self):
        self.config["always_on_top"] = not self.config.get("always_on_top", True)
        save_config(self.config)
        self.apply_window_flags()
        self.show()
        self.raise_()
        self.activateWindow()

    def get_active_slots(self):
        slots = []
        if self.config["slot1"] != "none":
            slots.append((self.config["slot1"], self.config.get("slot1_orientation", "horizontal")))
        if self.config["slot2"] != "none":
            slots.append((self.config["slot2"], self.config.get("slot2_orientation", "horizontal")))
        return slots

    def calculate_dimensions(self):
        slots = self.get_active_slots()
        if not slots:
            return 340, 120

        total_w = 0
        total_h = 0

        for counter_type, orient in slots:
            if orient == "vertical":
                w, h = 160, 360
            else:
                w, h = 420, 130
            total_w = max(total_w, w)
            total_h += h + 16

        return max(total_w, 200), max(total_h, 100)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        theme_name = self.config.get("theme", "sunset")
        theme = THEME_PALETTES.get(theme_name, THEME_PALETTES["sunset"])

        slots = self.get_active_slots()
        if not slots:
            self.draw_placeholder(painter, theme)
            return

        y_offset = 10
        prec = self.config.get("precision", 1)

        for counter_type, orient in slots:
            if orient == "vertical":
                w, h = 160, 360
            else:
                w, h = 420, 130

            rect = QRectF(10, y_offset, w, h)
            self.draw_card(painter, rect, counter_type, orient, theme, prec)
            y_offset += h + 16

        target_w, target_h = self.calculate_dimensions()
        if self.width() != target_w + 20 or self.height() != target_h + 20:
            self.setFixedSize(target_w + 20, target_h + 20)

    def draw_placeholder(self, painter, theme):
        rect = QRectF(10, 10, 340, 100)
        self.draw_glass_rect(painter, rect, theme)
        painter.setPen(theme["text_main"])
        font = QFont("Outfit", 11, QFont.Weight.Bold)
        painter.setFont(font)
        painter.drawText(rect, Qt.AlignmentFlag.AlignCenter, "Right-Click Widget -> Settings\nto select 1 or 2 Progress Bars")

    def draw_glass_rect(self, painter, rect, theme):
        path = QPainterPath()
        path.addRoundedRect(rect, 20, 20)

        glass_color = QColor(theme["bg_glass"])
        opacity = self.config.get("opacity", 0.95)
        glass_color.setAlphaF(opacity * (glass_color.alpha() / 255.0))

        painter.fillPath(path, QBrush(glass_color))

        if not self.config.get("borderless", True):
            pen = QPen(theme["border_glass"], 1.2)
            painter.setPen(pen)
            painter.drawPath(path)

    def draw_card(self, painter, rect, counter_type, orient, theme, prec):
        self.draw_glass_rect(painter, rect, theme)

        title, sub_left, sub_right, percent, grad_stops = self.compute_counter_data(counter_type, theme, prec)

        if orient == "horizontal":
            self.draw_horizontal_card(painter, rect, title, sub_left, sub_right, percent, grad_stops, theme)
        else:
            self.draw_vertical_card(painter, rect, title, sub_left, sub_right, percent, grad_stops, theme)

    def compute_counter_data(self, counter_type, theme, prec):
        now = datetime.datetime.now()

        if counter_type == "year":
            year = now.year
            start = datetime.datetime(year, 1, 1)
            end = datetime.datetime(year + 1, 1, 1)
            pct = ((now - start).total_seconds() / (end - start).total_seconds()) * 100.0
            month_str = now.strftime("%b").upper()
            return f"YEAR: {year}", f"YEAR {year}", f"{month_str} {now.day}", pct, theme["year"]

        elif counter_type == "month":
            year, month = now.year, now.month
            start = datetime.datetime(year, month, 1)
            if month == 12:
                end = datetime.datetime(year + 1, 1, 1)
            else:
                end = datetime.datetime(year, month + 1, 1)
            days_in_month = (end - start).days
            pct = ((now - start).total_seconds() / (end - start).total_seconds()) * 100.0
            month_name = now.strftime("%B").upper()
            return f"MONTH: {month_name}", f"DAY {now.day} OF {days_in_month}", "", pct, theme["month"]

        elif counter_type == "quarter":
            year, month = now.year, now.month
            q_idx = (month - 1) // 3
            q_start_month = q_idx * 3 + 1
            q_end_month = q_start_month + 3
            start = datetime.datetime(year, q_start_month, 1)
            if q_end_month > 12:
                end = datetime.datetime(year + 1, 1, 1)
            else:
                end = datetime.datetime(year, q_end_month, 1)
            pct = ((now - start).total_seconds() / (end - start).total_seconds()) * 100.0
            total_days = (end - start).days
            passed_days = (now - start).days + 1
            return f"QUARTER: Q{q_idx + 1}", f"Q{q_idx + 1} {year}", f"DAY {passed_days} OF {total_days}", pct, theme["quarter"]

        elif counter_type == "workday":
            s_h, s_m = map(int, self.config.get("shift_start", "09:00").split(":"))
            e_h, e_m = map(int, self.config.get("shift_end", "17:00").split(":"))

            shift_start = now.replace(hour=s_h, minute=s_m, second=0, microsecond=0)
            shift_end = now.replace(hour=e_h, minute=e_m, second=0, microsecond=0)

            is_weekend = now.weekday() >= 5
            if is_weekend and self.config.get("exclude_weekends", True):
                pct = 100.0
                sub_txt = "WEEKEND REST"
            elif now < shift_start:
                pct = 0.0
                sub_txt = "SHIFT NOT STARTED"
            elif now >= shift_end:
                pct = 100.0
                sub_txt = "SHIFT DONE"
            else:
                pct = ((now - shift_start).total_seconds() / (shift_end - shift_start).total_seconds()) * 100.0
                sub_txt = f"SHIFT: {shift_start.strftime('%I:%M %p')} - {shift_end.strftime('%I:%M %p')}"

            time_str = now.strftime("%I:%M %p")
            return f"WORKDAY  {time_str}", sub_txt, "", pct, theme["workday"]

        elif counter_type == "goal":
            g_name = self.config.get("goal_name", "PROJECT LAUNCH").upper()
            try:
                g_start = datetime.datetime.strptime(self.config.get("goal_start", "2026-01-01"), "%Y-%m-%d")
                g_target = datetime.datetime.strptime(self.config.get("goal_target", "2026-12-31"), "%Y-%m-%d")
            except Exception:
                g_start = datetime.datetime(2026, 1, 1)
                g_target = datetime.datetime(2026, 12, 31)

            total_sec = (g_target - g_start).total_seconds()
            if total_sec > 0:
                pct = max(0.0, min(100.0, ((now - g_start).total_seconds() / total_sec) * 100.0))
            else:
                pct = 100.0

            days_left = max(0, (g_target - now).days)
            return f"{g_name}", f"TARGET: {g_target.strftime('%b %d, %Y').upper()}", f"{days_left} DAYS REMAINING", pct, theme["goal"]

        return "PROGRESS", "", "", 0.0, theme["year"]

    def draw_horizontal_card(self, painter, rect, title, sub_left, sub_right, percent, grad_stops, theme):
        prec = self.config.get("precision", 1)

        painter.setPen(theme["text_main"])
        font_title = QFont("Outfit", 14, QFont.Weight.ExtraBold)
        painter.setFont(font_title)
        painter.drawText(int(rect.x() + 20), int(rect.y() + 32), title)

        track_rect = QRectF(rect.x() + 20, rect.y() + 48, rect.width() - 40, 24)

        path_track = QPainterPath()
        path_track.addRoundedRect(track_rect, 12, 12)
        painter.fillPath(path_track, QBrush(theme["track_bg"]))
        painter.setPen(QPen(QColor(255, 255, 255, 20), 1))
        painter.drawPath(path_track)

        fill_width = (track_rect.width() * min(100.0, max(0.0, percent))) / 100.0
        if fill_width > 4:
            fill_rect = QRectF(track_rect.x(), track_rect.y(), fill_width, track_rect.height())
            path_fill = QPainterPath()
            path_fill.addRoundedRect(fill_rect, 12, 12)

            gradient = QLinearGradient(fill_rect.topLeft(), fill_rect.topRight())
            for pos, color in grad_stops:
                gradient.setColorAt(pos, color)

            painter.fillPath(path_fill, QBrush(gradient))

            sparkle_x = fill_rect.right() - 6
            sparkle_y = fill_rect.center().y()
            sparkle_path = QPainterPath()
            sparkle_path.moveTo(sparkle_x, sparkle_y - 7)
            sparkle_path.lineTo(sparkle_x + 7, sparkle_y)
            sparkle_path.lineTo(sparkle_x, sparkle_y + 7)
            sparkle_path.lineTo(sparkle_x - 7, sparkle_y)
            sparkle_path.closeSubpath()
            painter.fillPath(sparkle_path, QBrush(QColor(255, 255, 255)))

        font_sub = QFont("Space Grotesk", 9, QFont.Weight.Bold)
        painter.setFont(font_sub)

        painter.setPen(theme["text_sub"])
        painter.drawText(int(rect.x() + 20), int(rect.bottom() - 16), sub_left)

        if sub_right:
            painter.drawText(int(rect.x() + 170), int(rect.bottom() - 16), sub_right)

        pct_str = f"{percent:.{prec}f}%"
        painter.setPen(theme["text_main"])
        painter.drawText(int(rect.right() - 110), int(rect.bottom() - 16), 90, 20, Qt.AlignmentFlag.AlignRight, pct_str)

    def draw_vertical_card(self, painter, rect, title, sub_left, sub_right, percent, grad_stops, theme):
        prec = self.config.get("precision", 1)

        painter.setPen(theme["text_main"])
        font_title = QFont("Outfit", 12, QFont.Weight.ExtraBold)
        painter.setFont(font_title)
        painter.drawText(QRectF(rect.x() + 10, rect.y() + 16, rect.width() - 20, 24), Qt.AlignmentFlag.AlignCenter, title.split()[0])

        track_rect = QRectF(rect.center().x() - 14, rect.y() + 48, 28, rect.height() - 110)

        path_track = QPainterPath()
        path_track.addRoundedRect(track_rect, 14, 14)
        painter.fillPath(path_track, QBrush(theme["track_bg"]))
        painter.setPen(QPen(QColor(255, 255, 255, 20), 1))
        painter.drawPath(path_track)

        fill_height = (track_rect.height() * min(100.0, max(0.0, percent))) / 100.0
        if fill_height > 4:
            fill_rect = QRectF(track_rect.x(), track_rect.bottom() - fill_height, track_rect.width(), fill_height)
            path_fill = QPainterPath()
            path_fill.addRoundedRect(fill_rect, 14, 14)

            gradient = QLinearGradient(fill_rect.bottomLeft(), fill_rect.topLeft())
            for pos, color in grad_stops:
                gradient.setColorAt(pos, color)

            painter.fillPath(path_fill, QBrush(gradient))

            sparkle_x = fill_rect.center().x()
            sparkle_y = fill_rect.top() + 6
            sparkle_path = QPainterPath()
            sparkle_path.moveTo(sparkle_x, sparkle_y - 6)
            sparkle_path.lineTo(sparkle_x + 6, sparkle_y)
            sparkle_path.lineTo(sparkle_x, sparkle_y + 6)
            sparkle_path.lineTo(sparkle_x - 6, sparkle_y)
            sparkle_path.closeSubpath()
            painter.fillPath(sparkle_path, QBrush(QColor(255, 255, 255)))

        font_sub = QFont("Space Grotesk", 9, QFont.Weight.Bold)
        painter.setFont(font_sub)

        painter.setPen(theme["text_sub"])
        painter.drawText(QRectF(rect.x() + 5, rect.bottom() - 48, rect.width() - 10, 18), Qt.AlignmentFlag.AlignCenter, sub_left)

        pct_str = f"{percent:.{prec}f}%"
        painter.setPen(theme["text_main"])
        painter.drawText(QRectF(rect.x() + 5, rect.bottom() - 26, rect.width() - 10, 18), Qt.AlignmentFlag.AlignCenter, pct_str)

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton and not self.config.get("locked", False):
            self.is_dragging = True
            self.drag_position = event.globalPosition().toPoint() - self.frameGeometry().topLeft()
            event.accept()

    def mouseMoveEvent(self, event):
        if self.is_dragging and event.buttons() == Qt.MouseButton.LeftButton:
            self.move(event.globalPosition().toPoint() - self.drag_position)
            event.accept()

    def mouseReleaseEvent(self, event):
        if self.is_dragging:
            self.is_dragging = False
            self.config["pos_x"] = self.x()
            self.config["pos_y"] = self.y()
            save_config(self.config)

    def contextMenuEvent(self, event):
        menu = QMenu(self)
        menu.setStyleSheet("""
            QMenu {
                background-color: #1a162b;
                color: #ffffff;
                border: 1px solid rgba(255, 255, 255, 0.2);
                border-radius: 10px;
                padding: 6px;
                font-size: 13px;
            }
            QMenu::item { padding: 8px 16px; border-radius: 6px; }
            QMenu::item:selected { background-color: rgba(0, 242, 254, 0.25); color: #00f2fe; }
        """)

        settings_action = QAction("⚙️ Widget Settings...", self)
        settings_action.triggered.connect(self.open_settings_dialog)
        menu.addAction(settings_action)

        lock_txt = "🔓 Lock Widget Position" if not self.config.get("locked", False) else "🔒 Unlock Position"
        lock_action = QAction(lock_txt, self)
        lock_action.triggered.connect(self.toggle_lock)
        menu.addAction(lock_action)

        top_txt = "📌 Always On Top" if not self.config.get("always_on_top", True) else "✓ Always On Top"
        top_action = QAction(top_txt, self)
        top_action.triggered.connect(self.toggle_always_on_top)
        menu.addAction(top_action)

        menu.addSeparator()

        quit_action = QAction("❌ Close Widget", self)
        quit_action.triggered.connect(QApplication.instance().quit)
        menu.addAction(quit_action)

        menu.exec(QCursor.pos())

    def toggle_lock(self):
        self.config["locked"] = not self.config.get("locked", False)
        save_config(self.config)
        self.update()

    def open_settings_dialog(self):
        dialog = SettingsDialog(self.config, self)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            self.config = dialog.get_updated_config()
            save_config(self.config)
            self.apply_window_flags()
            self.show()
            self.raise_()
            self.activateWindow()
            self.update()


# Config / Settings Dialog Window
class SettingsDialog(QDialog):
    def __init__(self, config, parent=None):
        super().__init__(parent)
        self.config = config.copy()
        self.setWindowTitle("ChronoGlow Desktop - Widget Settings")
        self.setWindowIcon(get_app_icon())
        self.setMinimumWidth(420)
        self.setStyleSheet("""
            QDialog {
                background-color: #120e24;
                color: #ffffff;
                font-family: sans-serif;
            }
            QLabel { color: #e2e8f0; font-size: 13px; font-weight: 500; }
            QGroupBox {
                border: 1px solid rgba(255, 255, 255, 0.15);
                border-radius: 12px;
                margin-top: 12px;
                padding-top: 12px;
                font-weight: bold;
                color: #00f2fe;
            }
            QComboBox, QTimeEdit, QLineEdit, QSpinBox {
                background-color: rgba(255, 255, 255, 0.08);
                border: 1px solid rgba(255, 255, 255, 0.2);
                border-radius: 8px;
                padding: 6px 10px;
                color: #ffffff;
            }
            QPushButton {
                background-color: #00f2fe;
                color: #000000;
                font-weight: bold;
                border-radius: 10px;
                padding: 8px 16px;
            }
            QPushButton:hover { background-color: #ffffff; }
        """)

        layout = QVBoxLayout()

        grp_slots = QGroupBox("Active Progress Bars (Select 1 or 2)")
        lay_slots = QVBoxLayout()

        lay_s1 = QHBoxLayout()
        lay_s1.addWidget(QLabel("Bar 1:"))
        self.combo_s1 = QComboBox()
        self.combo_s1.addItems(["Year", "Month", "Workday", "Quarter", "Goal", "None"])
        self.combo_s1.setCurrentText(self.config["slot1"].capitalize())
        lay_s1.addWidget(self.combo_s1)

        self.combo_orient1 = QComboBox()
        self.combo_orient1.addItems(["Horizontal", "Vertical"])
        self.combo_orient1.setCurrentText(self.config.get("slot1_orientation", "horizontal").capitalize())
        lay_s1.addWidget(self.combo_orient1)
        lay_slots.addLayout(lay_s1)

        lay_s2 = QHBoxLayout()
        lay_s2.addWidget(QLabel("Bar 2:"))
        self.combo_s2 = QComboBox()
        self.combo_s2.addItems(["Year", "Month", "Workday", "Quarter", "Goal", "None"])
        self.combo_s2.setCurrentText(self.config["slot2"].capitalize())
        lay_s2.addWidget(self.combo_s2)

        self.combo_orient2 = QComboBox()
        self.combo_orient2.addItems(["Horizontal", "Vertical"])
        self.combo_orient2.setCurrentText(self.config.get("slot2_orientation", "horizontal").capitalize())
        lay_s2.addWidget(self.combo_orient2)
        lay_slots.addLayout(lay_s2)

        grp_slots.setLayout(lay_slots)
        layout.addWidget(grp_slots)

        grp_theme = QGroupBox("Aesthetic Theme & Display")
        lay_theme = QVBoxLayout()

        lay_t1 = QHBoxLayout()
        lay_t1.addWidget(QLabel("Theme Preset:"))
        self.combo_theme = QComboBox()
        self.combo_theme.addItems(["Sunset Mountain", "Cyberpunk Neon", "Aurora Glass", "Deep Cosmic"])
        theme_map = {"sunset": 0, "cyberpunk": 1, "aurora": 2, "cosmic": 3}
        self.combo_theme.setCurrentIndex(theme_map.get(self.config.get("theme", "sunset"), 0))
        lay_t1.addWidget(self.combo_theme)
        lay_theme.addLayout(lay_t1)

        lay_prec = QHBoxLayout()
        lay_prec.addWidget(QLabel("Decimal Accuracy:"))
        self.spin_prec = QSpinBox()
        self.spin_prec.setRange(0, 3)
        self.spin_prec.setValue(self.config.get("precision", 1))
        lay_prec.addWidget(self.spin_prec)
        lay_theme.addLayout(lay_prec)

        self.chk_borderless = QCheckBox("100% Borderless Cards (No Outer Outlines)")
        self.chk_borderless.setChecked(self.config.get("borderless", True))
        lay_theme.addWidget(self.chk_borderless)

        self.chk_on_top = QCheckBox("Keep Always on Top of Desktop Windows")
        self.chk_on_top.setChecked(self.config.get("always_on_top", True))
        lay_theme.addWidget(self.chk_on_top)

        grp_theme.setLayout(lay_theme)
        layout.addWidget(grp_theme)

        grp_shift = QGroupBox("Workday Shift Schedule")
        lay_shift = QVBoxLayout()
        lay_times = QHBoxLayout()

        s_h, s_m = map(int, self.config.get("shift_start", "09:00").split(":"))
        e_h, e_m = map(int, self.config.get("shift_end", "17:00").split(":"))

        lay_times.addWidget(QLabel("Start:"))
        self.time_start = QTimeEdit(QTime(s_h, s_m))
        lay_times.addWidget(self.time_start)

        lay_times.addWidget(QLabel("End:"))
        self.time_end = QTimeEdit(QTime(e_h, e_m))
        lay_times.addWidget(self.time_end)

        lay_shift.addLayout(lay_times)
        grp_shift.setLayout(lay_shift)
        layout.addWidget(grp_shift)

        btn_layout = QHBoxLayout()
        btn_save = QPushButton("Save Preferences")
        btn_save.clicked.connect(self.accept)
        btn_layout.addWidget(btn_save)

        layout.addLayout(btn_layout)
        self.setLayout(layout)

    def get_updated_config(self):
        theme_keys = ["sunset", "cyberpunk", "aurora", "cosmic"]
        self.config["slot1"] = self.combo_s1.currentText().lower()
        self.config["slot2"] = self.combo_s2.currentText().lower()
        self.config["slot1_orientation"] = self.combo_orient1.currentText().lower()
        self.config["slot2_orientation"] = self.combo_orient2.currentText().lower()
        self.config["theme"] = theme_keys[self.combo_theme.currentIndex()]
        self.config["precision"] = self.spin_prec.value()
        self.config["borderless"] = self.chk_borderless.isChecked()
        self.config["always_on_top"] = self.chk_on_top.isChecked()

        start_qtime = self.time_start.time()
        end_qtime = self.time_end.time()
        self.config["shift_start"] = f"{start_qtime.hour():02d}:{start_qtime.minute():02d}"
        self.config["shift_end"] = f"{end_qtime.hour():02d}:{end_qtime.minute():02d}"

        return self.config


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)

    widget = DesktopWidget()
    widget.show()
    widget.raise_()
    widget.activateWindow()

    sys.exit(app.exec())
