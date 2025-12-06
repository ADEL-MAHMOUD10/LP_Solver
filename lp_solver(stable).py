import sys
import math
import pyqtgraph as pg
import pyqtgraph as pg
from pyqtgraph import TextItem
from scipy.optimize import linprog

from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QGridLayout, QRadioButton, QComboBox, QMessageBox,
    QSpinBox, QButtonGroup, QPlainTextEdit, QGroupBox, QFrame, QSizePolicy,
    QScrollArea,
    QTableWidget, QTableWidgetItem
)
# noqa
from PyQt6.QtCore import Qt, QSize
from PyQt6.QtGui import QFont, QColor , QBrush

# Import styling libraries
try:
    import qdarktheme
    import qtawesome as qta
except ImportError:
    print("Please install styling libraries: pip install pyqtdarktheme qtawesome")
    sys.exit(1)


# ========================= GLOBAL STYLE CONSTANTS =========================
class Theme:
    # Primary Colors
    PRIMARY = "#2979ff"
    PRIMARY_DARK = "#1565c0"
    PRIMARY_LIGHT = "#82b1ff"
    
    # Accent Colors
    ACCENT_GREEN = "#00e676"
    ACCENT_RED = "#ff5252"
    ACCENT_CYAN = "#00e5ff"
    ACCENT_YELLOW = "#ffea00"
    
    # Background Colors
    BG_DARK = "#121212"
    BG_CARD = "#1e1e1e"
    BG_INPUT = "#2a2a2a"
    BG_HOVER = "#333333"
    
    # Text Colors
    TEXT_PRIMARY = "#ffffff"
    TEXT_SECONDARY = "#b0b0b0"
    TEXT_MUTED = "#666666"
    
    # Border Colors
    BORDER_DEFAULT = "#3d3d3d"
    BORDER_HOVER = "#555555"
    BORDER_FOCUS = "#2979ff"
    
    # Dimensions - INCREASED FOR BIGGER INPUTS
    INPUT_WIDTH = 120
    INPUT_HEIGHT = 45
    BUTTON_HEIGHT = 45
    BORDER_RADIUS = 8


# ========================= CUSTOM STYLED WIDGETS =========================
class StyledGroupBox(QGroupBox):
    """Custom GroupBox with card-like appearance."""
    def __init__(self, title="", parent=None):
        super().__init__(title, parent)
        self.setStyleSheet(f"""
            QGroupBox {{
                background-color: {Theme.BG_CARD};
                border: 1px solid {Theme.BORDER_DEFAULT};
                border-radius: {Theme.BORDER_RADIUS}px;
                margin-top: 16px;
                padding: 20px 15px 15px 15px;
                font-weight: bold;
                font-size: 13px;
            }}
            QGroupBox::title {{
                subcontrol-origin: margin;
                subcontrol-position: top left;
                left: 15px;
                padding: 0 10px;
                color: {Theme.PRIMARY_LIGHT};
                background-color: {Theme.BG_CARD};
            }}
        """)


class StyledLineEdit(QLineEdit):
    """Modern styled input field with animations."""
    def __init__(self, placeholder="0", parent=None):
        super().__init__(parent)
        self.setPlaceholderText(placeholder)
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setFixedWidth(Theme.INPUT_WIDTH)
        self.setFixedHeight(Theme.INPUT_HEIGHT)
        
        self.setStyleSheet(f"""
            QLineEdit {{
                background-color: {Theme.BG_INPUT};
                border: 2px solid {Theme.BORDER_DEFAULT};
                border-radius: {Theme.BORDER_RADIUS}px;
                padding: 10px 14px;
                font-size: 15px;
                font-family: "Segoe UI", "SF Pro Display", sans-serif;
                font-weight: 600;
                color: {Theme.TEXT_PRIMARY};
                selection-background-color: {Theme.PRIMARY};
            }}
            QLineEdit:hover {{
                background-color: {Theme.BG_HOVER};
                border-color: {Theme.BORDER_HOVER};
            }}
            QLineEdit:focus {{
                border: 2px solid {Theme.BORDER_FOCUS};
                background-color: {Theme.BG_DARK};
                box-shadow: 0 0 8px rgba(41, 121, 255, 0.4);
            }}
            QLineEdit::placeholder {{
                color: {Theme.TEXT_MUTED};
            }}
        """)


class StyledComboBox(QComboBox):
    """Modern styled dropdown."""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedWidth(85)
        self.setFixedHeight(Theme.INPUT_HEIGHT)
        
        self.setStyleSheet(f"""
            QComboBox {{
                background-color: {Theme.BG_INPUT};
                border: 2px solid {Theme.BORDER_DEFAULT};
                border-radius: {Theme.BORDER_RADIUS}px;
                padding: 8px 12px;
                font-size: 15px;
                font-weight: bold;
                color: {Theme.ACCENT_CYAN};
            }}
            QComboBox:hover {{
                border-color: {Theme.BORDER_HOVER};
                background-color: {Theme.BG_HOVER};
            }}
            QComboBox:focus {{
                border-color: {Theme.BORDER_FOCUS};
            }}
            QComboBox::drop-down {{
                border: none;
                width: 25px;
            }}
            QComboBox::down-arrow {{
                image: none;
                border-left: 5px solid transparent;
                border-right: 5px solid transparent;
                border-top: 6px solid {Theme.TEXT_SECONDARY};
                margin-right: 8px;
            }}
            QComboBox QAbstractItemView {{
                background-color: {Theme.BG_CARD};
                border: 1px solid {Theme.BORDER_DEFAULT};
                border-radius: 4px;
                selection-background-color: {Theme.PRIMARY};
                padding: 4px;
            }}
        """)


class StyledSpinBox(QSpinBox):
    """Modern styled spin box."""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedHeight(Theme.INPUT_HEIGHT)
        self.setMinimumWidth(160)
        
        self.setStyleSheet(f"""
            QSpinBox {{
                background-color: {Theme.BG_INPUT};
                border: 2px solid {Theme.BORDER_DEFAULT};
                border-radius: {Theme.BORDER_RADIUS}px;
                padding: 8px 12px;
                font-size: 14px;
                font-weight: 600;
                color: {Theme.TEXT_PRIMARY};
            }}
            QSpinBox:hover {{
                border-color: {Theme.BORDER_HOVER};
                background-color: {Theme.BG_HOVER};
            }}
            QSpinBox:focus {{
                border-color: {Theme.BORDER_FOCUS};
            }}
            QSpinBox::up-button, QSpinBox::down-button {{
                background-color: {Theme.BG_HOVER};
                border: none;
                width: 24px;
                border-radius: 4px;
                margin: 2px;
            }}
            QSpinBox::up-button:hover, QSpinBox::down-button:hover {{
                background-color: {Theme.PRIMARY_DARK};
            }}
            QSpinBox::up-arrow {{
                border-left: 4px solid transparent;
                border-right: 4px solid transparent;
                border-bottom: 5px solid {Theme.TEXT_PRIMARY};
            }}
            QSpinBox::down-arrow {{
                border-left: 4px solid transparent;
                border-right: 4px solid transparent;
                border-top: 5px solid {Theme.TEXT_PRIMARY};
            }}
        """)


class StyledButton(QPushButton):
    """Modern styled button with hover effects."""
    def __init__(self, text, color_primary, color_hover, color_pressed, parent=None):
        super().__init__(text, parent)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setFixedHeight(Theme.BUTTON_HEIGHT)
        
        self.setStyleSheet(f"""
            QPushButton {{
                background-color: {color_primary};
                color: white;
                font-weight: bold;
                font-size: 14px;
                padding: 12px 28px;
                border-radius: {Theme.BORDER_RADIUS}px;
                border: none;
            }}
            QPushButton:hover {{
                background-color: {color_hover};
            }}
            QPushButton:pressed {{
                background-color: {color_pressed};
            }}
            QPushButton:disabled {{
                background-color: {Theme.TEXT_MUTED};
            }}
        """)

class TableauWindow(QWidget):
    """Separate window to display simplex tableaus."""
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Simplex Tableaus")
        self.resize(800, 600)

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(8, 8, 8, 8)
        main_layout.setSpacing(8)

        self.scroll_widget = QWidget()
        self.scroll_layout = QVBoxLayout(self.scroll_widget)
        self.scroll_layout.setContentsMargins(0, 0, 0, 0)
        self.scroll_layout.setSpacing(12)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setWidget(self.scroll_widget)
        scroll.setFrameShape(QFrame.Shape.NoFrame)

        main_layout.addWidget(scroll)

    def clear_tableaus(self):
        while self.scroll_layout.count():
            item = self.scroll_layout.takeAt(0)
            w = item.widget()
            if w:
                w.deleteLater()

    def add_tableau(self, title: str, table_widget: QTableWidget):
        title_label = QLabel(title)
        title_label.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        title_label.setStyleSheet("color: white; margin-top: 4px;")
        self.scroll_layout.addWidget(title_label)
        self.scroll_layout.addWidget(table_widget)

class LPSolverUI(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("⚡ Linear Programming Solver")
        
        self.setStyleSheet(f"""
            QWidget {{
                font-family: "Segoe UI", "SF Pro Display", sans-serif;
            }}
            QLabel {{
                color: {Theme.TEXT_PRIMARY};
            }}
            QRadioButton {{
                color: {Theme.TEXT_PRIMARY};
                font-size: 14px;
                spacing: 8px;
            }}
            QRadioButton::indicator {{
                width: 20px;
                height: 20px;
                border-radius: 10px;
                border: 2px solid {Theme.BORDER_DEFAULT};
                background-color: {Theme.BG_INPUT};
            }}
            QRadioButton::indicator:hover {{
                border-color: {Theme.PRIMARY};
            }}
            QRadioButton::indicator:checked {{
                background-color: {Theme.PRIMARY};
                border-color: {Theme.PRIMARY};
            }}
            QPlainTextEdit {{
                background-color: {Theme.BG_CARD};
                border: 1px solid {Theme.BORDER_DEFAULT};
                border-radius: {Theme.BORDER_RADIUS}px;
                padding: 12px;
                font-family: "JetBrains Mono", "Fira Code", "Consolas", monospace;
                font-size: 13px;
                color: {Theme.TEXT_PRIMARY};
                selection-background-color: {Theme.PRIMARY};
            }}
        """)
        
        self.main_layout = QVBoxLayout()
        self.main_layout.setSpacing(10)
        self.main_layout.setContentsMargins(12, 10, 12, 12)
        self.setLayout(self.main_layout)

        self.problem_layout = None
        self.graph_widget = None
        self.graph_container = None
        self.steps_text = None
        self.obj_inputs = []
        self.con_inputs = []
        self.sign_inputs = []
        self.rhs_inputs = []
        self.line_labels = []
        self.tableau_window = TableauWindow()

        self.setup_header()
        self.setup_horizontal_layout()
        self.build_problem_inputs()

    def setup_header(self):
        header_container = QFrame()
        header_container.setStyleSheet(f"""
            QFrame {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 {Theme.PRIMARY_DARK}, stop:1 {Theme.PRIMARY});
                border-radius: {Theme.BORDER_RADIUS}px;
                padding: 8px;
            }}
        """)
        header_layout = QHBoxLayout(header_container)
        header_layout.setContentsMargins(12, 6, 12, 6)
        header_layout.setSpacing(10)
        
        icon_label = QLabel()
        icon_label.setPixmap(qta.icon('fa5s.project-diagram', color='white').pixmap(24, 24))
        
        title = QLabel("Linear Programming Solver  •  Simplex & Graphical Method")
        title.setFont(QFont("Segoe UI", 13, QFont.Weight.Bold))
        title.setStyleSheet("color: white; background: transparent;")
        
        header_layout.addWidget(icon_label)
        header_layout.addSpacing(8)
        header_layout.addWidget(title)
        header_layout.addStretch()
        
        auther = QLabel("By: ADELMAHMOUD")
        auther.setFont(QFont("Verdana", 12, QFont.Weight.Bold))
        auther.setStyleSheet(f"color: rgba(255,255,255,0.85); background: transparent;")
        header_layout.addWidget(auther)
        
        self.main_layout.addWidget(header_container)

    def setup_horizontal_layout(self):
        h_layout = QHBoxLayout()
        h_layout.setSpacing(12)
        h_layout.setContentsMargins(0, 0, 0, 0)

        # LEFT SIDE
        left_container = QVBoxLayout()
        left_container.setSpacing(12)

        config_group = StyledGroupBox("⚙️ Configuration")
        config_layout = QHBoxLayout()
        config_layout.setSpacing(20)
        config_layout.setContentsMargins(12, 8, 12, 8)

        # Goal
        goal_container = QVBoxLayout()
        goal_container.setSpacing(6)

        goal_lbl = QLabel("Goal")
        goal_lbl.setStyleSheet(f"font-weight: bold; color: {Theme.TEXT_SECONDARY}; font-size: 11px;")

        rb_layout = QHBoxLayout()
        rb_layout.setSpacing(15)

        self.max_rb = QRadioButton(" Max")
        self.min_rb = QRadioButton(" Min")
        self.max_rb.setChecked(True)
        self.max_rb.setFont(QFont("Segoe UI", 10, QFont.Weight.Bold))
        self.min_rb.setFont(QFont("Segoe UI", 10, QFont.Weight.Bold))
        self.max_rb.setIcon(qta.icon('fa5s.arrow-up', color=Theme.ACCENT_GREEN))
        self.min_rb.setIcon(qta.icon('fa5s.arrow-down', color=Theme.ACCENT_RED))
        self.max_rb.setIconSize(QSize(14, 14))
        self.min_rb.setIconSize(QSize(14, 14))

        rb_layout.addWidget(self.max_rb)
        rb_layout.addWidget(self.min_rb)

        goal_container.addWidget(goal_lbl)
        goal_container.addLayout(rb_layout)
        config_layout.addLayout(goal_container)

        # Separator
        line = QFrame()
        line.setFrameShape(QFrame.Shape.VLine)
        line.setStyleSheet(f"background-color: {Theme.BORDER_DEFAULT}; max-width: 1px;")
        config_layout.addWidget(line)

        # Dimensions
        dims_container = QVBoxLayout()
        dims_container.setSpacing(6)

        dims_lbl = QLabel("Dimensions")
        dims_lbl.setStyleSheet(f"font-weight: bold; color: {Theme.TEXT_SECONDARY}; font-size: 11px;")
        dims_container.addWidget(dims_lbl)

        dims_inputs = QHBoxLayout()
        dims_inputs.setSpacing(12)

        self.var_count = StyledSpinBox()
        self.var_count.setRange(1, 20)
        self.var_count.setValue(2)
        self.var_count.setPrefix("Vars: ")
        self.var_count.setFont(QFont("Segoe UI", 10, QFont.Weight.Bold))
        self.var_count.setMinimumWidth(100)

        self.con_count = StyledSpinBox()
        self.con_count.setRange(1, 20)
        self.con_count.setValue(2)
        self.con_count.setPrefix("Cons: ")
        self.con_count.setFont(QFont("Segoe UI", 10, QFont.Weight.Bold))
        self.con_count.setMinimumWidth(100)

        dims_inputs.addWidget(self.var_count)
        dims_inputs.addWidget(self.con_count)
        dims_container.addLayout(dims_inputs)

        config_layout.addLayout(dims_container)

        # Separator
        line2 = QFrame()
        line2.setFrameShape(QFrame.Shape.VLine)
        line2.setStyleSheet(f"background-color: {Theme.BORDER_DEFAULT}; max-width: 1px;")
        config_layout.addWidget(line2)

        # Generate
        self.reset_btn = StyledButton(" Generate", "#6c5ce7", "#7d6ee8", "#5b4cdb")
        self.reset_btn.setIcon(qta.icon('fa5s.plus', color='white'))
        self.reset_btn.setIconSize(QSize(13, 13))
        self.reset_btn.setMinimumWidth(115)
        self.reset_btn.clicked.connect(self.build_problem_inputs)

        config_layout.addWidget(self.reset_btn)
        config_layout.addStretch()

        config_group.setLayout(config_layout)

        # Problem definition group
        self.problem_group = StyledGroupBox("📐 Problem Definition")
        problem_inner = QWidget()
        self.problem_layout = QVBoxLayout(problem_inner)
        self.problem_layout.setSpacing(16)
        self.problem_layout.setContentsMargins(10, 10, 10, 10)
        self.problem_group.setLayout(self.problem_layout)

        # Left content (config + problem) inside one scroll area
        left_content_widget = QWidget()
        left_content_layout = QVBoxLayout(left_content_widget)
        left_content_layout.setContentsMargins(0, 0, 0, 0)
        left_content_layout.setSpacing(12)
        left_content_layout.addWidget(config_group)
        left_content_layout.addWidget(self.problem_group, 1)

        left_scroll = QScrollArea()
        left_scroll.setWidgetResizable(True)
        left_scroll.setWidget(left_content_widget)
        left_scroll.setFrameShape(QFrame.Shape.NoFrame)

        left_container.addWidget(left_scroll)

        left_widget = QWidget()
        left_widget.setLayout(left_container)
        h_layout.addWidget(left_widget, 50)

        # RIGHT SIDE: Results & Visualization
        results_group = StyledGroupBox("📊 Results & Visualization")
        split_layout = QVBoxLayout()
        split_layout.setSpacing(12)
        split_layout.setContentsMargins(12, 12, 12, 12)

        # GRAPH (hidden by default)
        graph_container = QFrame()
        graph_container.setStyleSheet(f"""
            QFrame {{
                background-color: {Theme.BG_DARK};
                border: 2px solid {Theme.BORDER_DEFAULT};
                border-radius: {Theme.BORDER_RADIUS}px;
            }}
        """)
        graph_layout = QVBoxLayout(graph_container)
        graph_layout.setContentsMargins(10, 10, 10, 10)

        self.graph_widget = pg.PlotWidget(background=Theme.BG_DARK)
        self.graph_widget.getPlotItem().hideAxis('bottom')
        self.graph_widget.getPlotItem().hideAxis('left')
        self.graph_widget.showGrid(x=True, y=True, alpha=0.15)
        styles = {'color': Theme.TEXT_SECONDARY, 'font-size': '10pt'}
        self.graph_widget.setLabel('bottom', 'x₁ (Decision Variable)', **styles)
        self.graph_widget.setLabel('left', 'x₂ (Decision Variable)', **styles)

        graph_layout.addWidget(self.graph_widget)
        self.graph_container = graph_container
        self.graph_container.hide()

        # TEXT LOG + TABLEAUX
        log_container = QFrame()
        log_container.setStyleSheet(f"""
            QFrame {{
                background-color: {Theme.BG_CARD};
                border: 2px solid {Theme.BORDER_DEFAULT};
                border-radius: {Theme.BORDER_RADIUS}px;
            }}
        """)
        log_layout = QVBoxLayout(log_container)
        log_layout.setContentsMargins(0, 0, 0, 0)

        log_header = QLabel("  📋 Calculation Log")
        log_header.setStyleSheet(f"""
            background-color: {Theme.BG_INPUT};
            padding: 8px 12px;
            font-weight: bold;
            font-size: 12px;
            color: {Theme.TEXT_SECONDARY};
            border-top-left-radius: {Theme.BORDER_RADIUS}px;
            border-top-right-radius: {Theme.BORDER_RADIUS}px;
        """)
        log_layout.addWidget(log_header)

        self.steps_text = QPlainTextEdit()
        self.steps_text.setReadOnly(True)
        self.steps_text.setPlaceholderText("Calculation steps will appear here after solving...")

        output_font = QFont("Consolas")
        output_font.setPointSize(14)
        output_font.setBold(True)
        self.steps_text.setFont(output_font)
        log_layout.addWidget(self.steps_text)

        # make log+tableaux scrollable with constant visual size
        log_scroll = QScrollArea()
        log_scroll.setWidgetResizable(True)
        log_scroll.setWidget(log_container)
        log_scroll.setFrameShape(QFrame.Shape.NoFrame)

        split_layout.addWidget(self.graph_container, 40)
        split_layout.addWidget(log_scroll, 60)

        results_group.setLayout(split_layout)
        h_layout.addWidget(results_group, 50)

        self.main_layout.addLayout(h_layout, 1)

    def build_problem_inputs(self):
        self.clear_layout(self.problem_layout)

        num_vars = self.var_count.value()
        num_cons = self.con_count.value()

        # Objective
        obj_container = QFrame()
        obj_container.setStyleSheet(f"""
            QFrame {{
                background-color: {Theme.BG_INPUT};
                border: 2px solid {Theme.BORDER_DEFAULT};
                border-radius: {Theme.BORDER_RADIUS}px;
                padding: 12px;
            }}
        """)
        obj_layout = QHBoxLayout(obj_container)
        obj_layout.setContentsMargins(15, 12, 15, 12)
        obj_layout.setSpacing(12)
        
        obj_icon = QLabel()
        obj_icon.setPixmap(qta.icon('fa5s.bullseye', color=Theme.ACCENT_YELLOW).pixmap(24, 24))
        
        obj_label = QLabel("Maximize Z =" if self.max_rb.isChecked() else "Minimize Z =")
        obj_label.setFont(QFont("Segoe UI", 13, QFont.Weight.Bold))
        obj_label.setStyleSheet(f"color: {Theme.ACCENT_YELLOW};")
        obj_layout.addWidget(obj_label)
        
        self.obj_inputs = []
        for i in range(num_vars):
            if i > 0:
                plus_label = QLabel("+")
                plus_label.setStyleSheet(f"font-size: 18px; color: {Theme.TEXT_MUTED}; font-weight: bold;")
                obj_layout.addWidget(plus_label)
            
            inp = StyledLineEdit()
            obj_layout.addWidget(inp)
            
            var_label = QLabel(f"x{self._subscript(i+1)}")
            var_label.setStyleSheet(f"font-size: 14px; font-weight: 700; color: {Theme.PRIMARY_LIGHT};")
            obj_layout.addWidget(var_label)
            
            self.obj_inputs.append(inp)
        
        obj_layout.addStretch()
        self.problem_layout.addWidget(obj_container)
        
        # Constraints
        con_header = QLabel("  Subject to Constraints:")
        con_header.setStyleSheet(
            f"font-weight: bold; color: {Theme.TEXT_SECONDARY}; "
            f"font-size: 12px; margin-top: 5px; margin-bottom: 3px;")
        con_header.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        self.problem_layout.addWidget(con_header)
        
        self.con_inputs = []
        self.sign_inputs = []
        self.rhs_inputs = []

        constraints_frame = QFrame()
        constraints_frame.setStyleSheet(f"""
            QFrame {{
                background-color: rgba(41, 121, 255, 0.08);
                border: 2px solid {Theme.BORDER_DEFAULT};
                border-radius: {Theme.BORDER_RADIUS}px;
                padding: 3px;
            }}
        """)
        grid_container = QVBoxLayout(constraints_frame)
        grid_container.setSpacing(10)
        grid_container.setContentsMargins(12, 12, 12, 12)

        for i in range(num_cons):
            row_frame = QHBoxLayout()
            row_frame.setSpacing(10)
            
            badge = QLabel(f"C{i+1}")
            badge.setFixedSize(36, 36)
            badge.setAlignment(Qt.AlignmentFlag.AlignCenter)
            badge.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
            badge.setStyleSheet(f"""
                background-color: {Theme.PRIMARY};
                color: white;
                font-weight: bold;
                font-size: 12px;
                border-radius: 18px;
            """)
            row_frame.addWidget(badge)
            
            row_inputs = []
            for j in range(num_vars):
                inp = StyledLineEdit()
                row_inputs.append(inp)
                row_frame.addWidget(inp)
                
                v_lbl = QLabel(f"x{self._subscript(j+1)}")
                v_lbl.setStyleSheet(f"font-weight: 700; color: {Theme.PRIMARY_LIGHT}; font-size: 13px;")
                row_frame.addWidget(v_lbl)
                
                if j < num_vars - 1:
                    plus = QLabel("+")
                    plus.setStyleSheet(f"font-size: 16px; color: {Theme.TEXT_MUTED}; font-weight: bold;")
                    row_frame.addWidget(plus)
            
            self.con_inputs.append(row_inputs)

            sign = StyledComboBox()
            sign.addItems(["≤", "≥", "="])
            self.sign_inputs.append(sign)
            row_frame.addWidget(sign)

            rhs = StyledLineEdit()
            rhs.setStyleSheet(rhs.styleSheet().replace(
                f"color: {Theme.TEXT_PRIMARY}",
                f"color: {Theme.ACCENT_CYAN}"
            ))
            self.rhs_inputs.append(rhs)
            row_frame.addWidget(rhs)
            
            row_frame.addStretch()
            grid_container.addLayout(row_frame)

        self.problem_layout.addWidget(constraints_frame)

        # Buttons
        btn_layout = QHBoxLayout()
        btn_layout.setContentsMargins(0, 12, 0, 0)
        btn_layout.setSpacing(12)

        solve_analytical_btn = StyledButton("Analytically", "#00b894", "#00cca3", "#009d80")
        solve_analytical_btn.setIcon(qta.icon('fa5s.calculator', color='white'))
        solve_analytical_btn.setIconSize(QSize(18, 18))
        solve_analytical_btn.setMinimumWidth(160)
        solve_analytical_btn.clicked.connect(self.solve_lp_analytical)

        solve_simplex_btn = StyledButton(" Simplex", "#fdcb6e", "#ffeaa7", "#fab955")
        solve_simplex_btn.setIcon(qta.icon('fa5s.table', color='white'))
        solve_simplex_btn.setIconSize(QSize(18, 18))
        solve_simplex_btn.setMinimumWidth(160)
        solve_simplex_btn.clicked.connect(self.solve_lp_simplex_tableau)

        solve_graphical_btn = StyledButton("Graphically", "#0984e3", "#2196f3", "#0767b0")
        solve_graphical_btn.setIcon(qta.icon('fa5s.chart-area', color='white'))
        solve_graphical_btn.setIconSize(QSize(18, 18))
        solve_graphical_btn.setMinimumWidth(160)
        solve_graphical_btn.clicked.connect(self.solve_lp_graphical)
        
        clear_btn = StyledButton(" Clear All", "#636e72", "#74848a", "#525c5f")
        clear_btn.setIcon(qta.icon('fa5s.eraser', color='white'))
        clear_btn.setIconSize(QSize(18, 18))
        clear_btn.setMinimumWidth(120)
        clear_btn.clicked.connect(self.clear_all_inputs)

        btn_layout.addWidget(solve_analytical_btn)
        btn_layout.addWidget(solve_simplex_btn)
        btn_layout.addWidget(solve_graphical_btn)
        btn_layout.addWidget(clear_btn)
        btn_layout.addStretch()

        self.problem_layout.addLayout(btn_layout)

    def _subscript(self, num):
        subscripts = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")
        return str(num).translate(subscripts)
    
    def hide_graph(self):
        """Hide and clear the graph area."""
        if self.graph_widget is not None:
            self.graph_widget.clear()
        if self.graph_container is not None:
            self.graph_container.hide()

    def clear_tableau_views(self):
        if self.tableau_window is not None:
            self.tableau_window.clear_tableaus()


    def clear_all_inputs(self):
        for inp in self.obj_inputs:
            inp.clear()
        for row in self.con_inputs:
            for inp in row:
                inp.clear()
        for rhs in self.rhs_inputs:
            rhs.clear()

        self.hide_graph()
        self.clear_tableau_views()
        self.clear_tableau_views()
        self.steps_text.clear()
        self.graph_widget.clear()
        if self.graph_container is not None:
            self.graph_container.hide()
        self.clear_tableau_views()

    # --------------------- LOGIC ---------------------
    def parse_lp_input(self):
        num_vars = self.var_count.value()
        num_cons = self.con_count.value()

        c = [float(inp.text().strip() or 0.0) for inp in self.obj_inputs]
        maximize = self.max_rb.isChecked()
        c_linprog = [-v for v in c] if maximize else c

        A_ub, b_ub = [], []
        A_eq, b_eq = [], []

        for i in range(num_cons):
            coeffs = [float(cell.text().strip() or 0.0) for cell in self.con_inputs[i]]
            rhs = float(self.rhs_inputs[i].text().strip() or 0.0)
            sign = self.sign_inputs[i].currentText()

            if sign == "≤":
                A_ub.append(coeffs)
                b_ub.append(rhs)
            elif sign == "≥":
                A_ub.append([-x for x in coeffs])
                b_ub.append(-rhs)
            elif sign == "=":
                A_eq.append(coeffs)
                b_eq.append(rhs)

        bounds = [(0, None)] * num_vars
        return c_linprog, A_ub, b_ub, A_eq, b_eq, bounds, maximize, c

    def solve_lp_analytical(self):
        self.steps_text.clear()
        self.clear_tableau_views()
        self.hide_graph()
        self.clear_tableau_views()
        try:
            c_linprog, A_ub, b_ub, A_eq, b_eq, bounds, maximize, c_original = self.parse_lp_input()
            
            self.steps_text.appendPlainText("═" * 40)
            self.steps_text.appendPlainText("   ANALYTICAL SOLVER (Simplex Method - HiGHS)")
            self.steps_text.appendPlainText("═" * 40 + "\n")
            
            result = linprog(
                c_linprog, A_ub=A_ub or None, b_ub=b_ub or None,
                A_eq=A_eq or None, b_eq=b_eq or None,
                bounds=bounds, method="highs"
            )

            if result.success:
                optimal_z = -result.fun if maximize else result.fun
                self.steps_text.appendPlainText(f"✓ Status: {result.message}\n")
                self.steps_text.appendPlainText(f"★ Optimal Value (Z): {optimal_z:.4f}\n")
                self.steps_text.appendPlainText("Decision Variables:")
                self.steps_text.appendPlainText("─" * 28)
                for i, val in enumerate(result.x):
                    self.steps_text.appendPlainText(f"   x{self._subscript(i+1)} = {val:.4f}")
            else:
                self.steps_text.appendPlainText(f"✗ Optimization Failed: {result.message}")
                
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def solve_lp_graphical(self):
        self.steps_text.clear()
        self.clear_tableau_views()
        
        if self.graph_container is not None:
            self.graph_container.show()

        if self.var_count.value() != 2:
            QMessageBox.warning(self, "Error", "Graphical method only works for 2 variables.")
            return

        try:
            c_linprog, A_ub, b_ub, A_eq, b_eq, bounds, maximize, c_original = self.parse_lp_input()
            
            result = linprog(c_linprog, A_ub=A_ub or None, b_ub=b_ub or None,
                             A_eq=A_eq or None, b_eq=b_eq or None,
                             bounds=bounds, method="highs")
            
            self.plot_constraints_only(A_ub, b_ub)

            if not result.success:
                self.steps_text.appendPlainText(f"✗ Infeasible/Unbounded: {result.message}")
                return

            x_opt = result.x
            z_opt = -result.fun if maximize else result.fun

            constraints = []
            if A_ub:
                for (a, b), c_val in zip(A_ub, b_ub):
                    constraints.append((a, b, c_val))
            constraints.append((-1.0, 0.0, 0.0))
            constraints.append((0.0, -1.0, 0.0))

            vertices = self.compute_feasible_vertices(constraints)

            self.steps_text.appendPlainText("═" * 40)
            self.steps_text.appendPlainText("   GRAPHICAL METHOD (2D)")
            self.steps_text.appendPlainText("═" * 40 + "\n")
            
            self.steps_text.appendPlainText(f"Step 1: Found {len(vertices)} feasible corner points\n")
            self.steps_text.appendPlainText("Corner Point Analysis:")
            self.steps_text.appendPlainText("─" * 36)
            
            for v in vertices:
                val = sum(ci * vi for ci, vi in zip(c_original, v))
                self.steps_text.appendPlainText(f"   ({v[0]:6.2f}, {v[1]:6.2f})  →  Z = {val:8.2f}")

            self.steps_text.appendPlainText("\n" + "─" * 36)
            self.steps_text.appendPlainText("\nStep 2: Optimal Solution\n")
            self.steps_text.appendPlainText(f"   ★ x{self._subscript(1)} = {x_opt[0]:.4f}")
            self.steps_text.appendPlainText(f"   ★ x{self._subscript(2)} = {x_opt[1]:.4f}")
            self.steps_text.appendPlainText(f"   ★ Z  = {z_opt:.4f}")

            self.plot_feasible_region_and_optimum(vertices, x_opt)

        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    # --------------------- SIMPLEX TABLEAU METHOD ---------------------
    def solve_lp_simplex_tableau(self):
        """
        Solve the LP using a classical simplex tableau.
        Assumes constraints can be expressed as <= with x >= 0.
        """
        self.steps_text.clear()
        self.clear_tableau_views()
        self.hide_graph()

        try:
            c_linprog, A_ub, b_ub, A_eq, b_eq, bounds, maximize, c_original = self.parse_lp_input()

            if A_eq and len(A_eq) > 0:
                QMessageBox.warning(self, "Simplex",
                                    "Current tableau implementation does not handle equality constraints yet.")
                return

            for low, high in bounds:
                if low is None or low < 0 or (high is not None):
                    QMessageBox.warning(self, "Simplex",
                                        "Current tableau implementation assumes 0 <= x < +inf for all variables.")
                    return

            import numpy as np

            if not A_ub:
                QMessageBox.warning(self, "Simplex",
                                    "No inequality constraints specified.")
                return

            A = np.array(A_ub, dtype=float)
            b = np.array(b_ub, dtype=float)

            if maximize:
                obj_c = np.array(c_original, dtype=float)
            else:
                obj_c = -np.array(c_original, dtype=float)

            m, n = A.shape  # m constraints, n decision vars

            I = np.eye(m)
            tableau = np.zeros((m + 1, n + m + 1))

            tableau[:m, :n] = A
            tableau[:m, n:n + m] = I
            tableau[:m, -1] = b

            tableau[-1, :n] = -obj_c
            tableau[-1, -1] = 0.0

            basic_vars = list(range(n, n + m))

            # pass n, m so slack columns map correctly to S1, S2, ...
            self._log_tableau(tableau, basic_vars,
                              title="Initial Tableau",
                              pivot_pos=None, n=n, m=m)

            max_iter = 100
            iter_count = 0
            while True:
                iter_count += 1
                if iter_count > max_iter:
                    self.steps_text.appendPlainText("Maximum iterations reached. Stopping.")
                    break

                obj_row = tableau[-1, :-1]

                import numpy as np
                entering_candidates = np.where(obj_row < -1e-9)[0]
                if entering_candidates.size == 0:
                    self.steps_text.appendPlainText("\nOptimality reached.")
                    break

                entering_col = int(entering_candidates[0])

                m_rows = tableau.shape[0] - 1
                ratios = []
                for i in range(m_rows):
                    col_val = tableau[i, entering_col]
                    if col_val > 1e-9:
                        ratios.append(tableau[i, -1] / col_val)
                    else:
                        ratios.append(np.inf)

                leaving_row = int(np.argmin(ratios))
                if ratios[leaving_row] == np.inf:
                    self.steps_text.appendPlainText("Unbounded solution (no valid pivot row).")
                    return

                pivot_val = tableau[leaving_row, entering_col]
                tableau[leaving_row, :] /= pivot_val

                for i in range(m_rows + 1):
                    if i == leaving_row:
                        continue
                    factor = tableau[i, entering_col]
                    tableau[i, :] -= factor * tableau[leaving_row, :]

                basic_vars[leaving_row] = entering_col
                self._log_tableau(
                    tableau,
                    basic_vars,
                    title=f"Tableau after iteration {iter_count}",
                    pivot_pos=(leaving_row, entering_col),
                    n=n, m=m
                )

            x = [0.0] * n
            for i, bv in enumerate(basic_vars):
                if bv < n:
                    x[bv] = tableau[i, -1]

            z_opt = tableau[-1, -1]

            if maximize:
                z_user = z_opt
            else:
                z_user = -z_opt

            self.steps_text.appendPlainText("\nFinal Solution:")
            for i, val in enumerate(x):
                self.steps_text.appendPlainText(f"   x{self._subscript(i+1)} = {val:.4f}")
            self.steps_text.appendPlainText(f"   optimal value Z = {z_user:.4f} ⭐")

        except Exception as e:
            QMessageBox.critical(self, "Error (Simplex Tableau)", str(e))

    def _log_tableau(self, tableau, basic_vars, title="Tableau",
                     pivot_pos=None, n=None, m=None):
        if self.tableau_window is None:
            return

        rows, cols = tableau.shape
        if n is None or m is None:
            m = rows - 1
            n = cols - 1 - m

        num_slacks = m

        table = QTableWidget()
        table.setRowCount(rows)
        table.setColumnCount(n + num_slacks + 2)  # BV + X's + S's + RHS

        headers = ["BV"]
        headers += [f"X{j+1}" for j in range(n)]
        headers += [f"S{k+1}" for k in range(num_slacks)]
        headers.append("RHS")
        table.setHorizontalHeaderLabels(headers)

        bold = QFont("Segoe UI", 11)
        bold.setBold(True)

        pivot_row_brush = QBrush(QColor(255, 255, 0))   # yellow
        pivot_col_brush = QBrush(QColor(0, 200, 255))   # cyan
        pivot_cell_brush = QBrush(QColor(0, 255, 0))    # green

        pivot_row_idx = pivot_col_idx = None
        if pivot_pos is not None:
            pivot_row_idx = pivot_pos[0]
            pivot_col_idx = pivot_pos[1] + 1  # +1 for BV column

        for i in range(rows):
            # BV name
            if i < m:
                bv_index = basic_vars[i]
                if bv_index < n:
                    basis_name = f"X{bv_index+1}"
                elif bv_index < n + num_slacks:
                    s_idx = bv_index - n
                    basis_name = f"S{s_idx+1}"
                else:
                    basis_name = f"A{bv_index - (n + num_slacks) + 1}"
            else:
                basis_name = "Z"

            item0 = QTableWidgetItem(basis_name)
            item0.setFont(bold)
            item0.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            if pivot_row_idx is not None and i == pivot_row_idx:
                item0.setBackground(pivot_row_brush)
            table.setItem(i, 0, item0)

            # X & S columns
            for j in range(1, n + num_slacks + 1):
                if j <= n:
                    col_in_tableau = j - 1
                else:
                    s_idx = j - n - 1
                    col_in_tableau = n + s_idx

                val = tableau[i, col_in_tableau]
                it = QTableWidgetItem(f"{val:.2f}")
                it.setTextAlignment(Qt.AlignmentFlag.AlignCenter)

                if (pivot_row_idx is not None and pivot_col_idx is not None
                        and i == pivot_row_idx and j == pivot_col_idx):
                    it.setBackground(pivot_cell_brush)
                elif pivot_row_idx is not None and i == pivot_row_idx:
                    it.setBackground(pivot_row_brush)
                elif pivot_col_idx is not None and j == pivot_col_idx:
                    it.setBackground(pivot_col_brush)

                table.setItem(i, j, it)

            # RHS column
            rhs_val = tableau[i, n + num_slacks]
            rhs_item = QTableWidgetItem(f"{rhs_val:.2f}")
            rhs_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            if pivot_row_idx is not None and i == pivot_row_idx:
                rhs_item.setBackground(pivot_row_brush)
            table.setItem(i, n + num_slacks + 1, rhs_item)

        table.verticalHeader().setVisible(False)
        table.horizontalHeader().setStretchLastSection(True)
        table.setStyleSheet("""
            QTableWidget {
                background-color: #1e1e1e;
                gridline-color: #555555;
                color: #ffffff;
                font-size: 12pt;
            }
            QHeaderView::section {
                background-color: #2a2a2a;
                color: #ffffff;
                font-weight: bold;
                border: 1px solid #555555;
            }
        """)

        self.tableau_window.add_tableau(title, table)
        self.tableau_window.show()
        self.tableau_window.raise_()
        self.tableau_window.activateWindow()


    # --------------------- GEOMETRY & PLOTTING ---------------------
    def compute_feasible_vertices(self, constraints):
        vertices = []
        n = len(constraints)
        for i in range(n):
            a1, b1, c1 = constraints[i]
            for j in range(i + 1, n):
                a2, b2, c2 = constraints[j]
                det = a1 * b2 - a2 * b1
                if abs(det) < 1e-9:
                    continue
                x = (c1 * b2 - c2 * b1) / det
                y = (a1 * c2 - a2 * c1) / det
                
                if self.is_feasible_point(x, y, constraints):
                    vertices.append((x, y))
        
        unique = []
        for v in vertices:
            if not any(math.hypot(v[0]-u[0], v[1]-u[1]) < 1e-5 for u in unique):
                unique.append(v)
        
        if not unique:
            return []
        
        cx = sum(v[0] for v in unique) / len(unique)
        cy = sum(v[1] for v in unique) / len(unique)
        unique.sort(key=lambda p: math.atan2(p[1] - cy, p[0] - cx))
        return unique

    def is_feasible_point(self, x, y, constraints, tol=1e-7):
        for a, b, c in constraints:
            if a * x + b * y - c > tol:
                return False
        return True

    def plot_constraints_only(self, A_ub, b_ub):
        self.graph_widget.clear()
        self.line_labels = []
        if not A_ub:
            return

        xs = [0, 20]
        for idx, ((a, b), c_val) in enumerate(zip(A_ub, b_ub), start=1):
            if abs(b) > 1e-9:
                ys = [(c_val - a * x) / b for x in xs]
                pen = pg.mkPen(color='#555', width=1, style=Qt.PenStyle.DashLine)
                self.graph_widget.plot(xs, ys, pen=pen)

                # place label near middle of segment
                xm = (xs[0] + xs[1]) / 2.0
                ym = (ys[0] + ys[1]) / 2.0
                label = TextItem(f"C{idx}", color=Theme.ACCENT_YELLOW, anchor=(0.5, 0.5))
                label.setPos(xm, ym)
                self.graph_widget.addItem(label)
                self.line_labels.append(label)

    def plot_feasible_region_and_optimum(self, vertices, x_opt):
        self.graph_widget.clear()
        
        if vertices:
            xs = [v[0] for v in vertices] + [vertices[0][0]]
            ys = [v[1] for v in vertices] + [vertices[0][1]]
            
            fill = pg.PlotCurveItem(xs, ys, pen=pg.mkPen(color=Theme.ACCENT_CYAN, width=3))
            fill.setBrush(pg.mkBrush(0, 229, 255, 50))
            self.graph_widget.addItem(fill)

        self.graph_widget.plot([x_opt[0]], [x_opt[1]], 
                               pen=None, symbol='star', symbolSize=18, 
                               symbolBrush=Theme.ACCENT_YELLOW, symbolPen='w')
        
        self.graph_widget.enableAutoRange()

    def clear_layout(self, layout):
        while layout.count():
            item = layout.takeAt(0)
            widget = item.widget()
            if widget:
                widget.deleteLater()
            elif item.layout():
                self.clear_layout(item.layout())


if __name__ == "__main__":
    app = QApplication(sys.argv)

    try:
        qdarktheme.setup_theme("dark")
    except AttributeError:
        app.setStyleSheet(qdarktheme.load_stylesheet())

    window = LPSolverUI()
    window.showMaximized()

    sys.exit(app.exec())
