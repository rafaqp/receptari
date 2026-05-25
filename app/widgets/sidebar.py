from PySide6.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLabel, QFrame
from PySide6.QtCore import Signal, Qt

class Sidebar(QWidget):
    nav_clicked = Signal(str)

    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 20, 10, 20)
        layout.setSpacing(10)

        # Title
        self.title = QLabel("Recetario")
        self.title.setStyleSheet("font-size: 24px; font-weight: bold; margin-bottom: 20px;")
        self.title.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.title)

        # Buttons
        self.btn_recetas = self.create_nav_button("Recetas", "recetas")
        self.btn_calendario = self.create_nav_button("Calendario", "calendario")
        self.btn_estadisticas = self.create_nav_button("Sugerencias", "sugerencias")

        layout.addWidget(self.btn_recetas)
        layout.addWidget(self.btn_calendario)
        layout.addWidget(self.btn_estadisticas)

        layout.addStretch()

        self.setStyleSheet("""
            QWidget {
                background-color: #2b2b2b;
                color: #ffffff;
            }
            QPushButton {
                background-color: transparent;
                border: none;
                text-align: left;
                padding: 10px;
                font-size: 16px;
            }
            QPushButton:hover {
                background-color: #3b3b3b;
                border-radius: 5px;
            }
            QPushButton:checked {
                background-color: #4a90e2;
                border-radius: 5px;
                font-weight: bold;
            }
        """)

        self.btn_recetas.setChecked(True)
        self.setFixedWidth(200)

    def create_nav_button(self, text, nav_id):
        btn = QPushButton(text)
        btn.setCheckable(True)
        btn.setAutoExclusive(True)
        btn.clicked.connect(lambda: self.nav_clicked.emit(nav_id))
        return btn
