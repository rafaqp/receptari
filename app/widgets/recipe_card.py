from PySide6.QtWidgets import QFrame, QVBoxLayout, QLabel, QHBoxLayout, QPushButton
from PySide6.QtCore import Signal, Qt
from PySide6.QtGui import QCursor

class RecipeCard(QFrame):
    clicked = Signal(int)
    edit_clicked = Signal(int)
    delete_clicked = Signal(int)
    duplicate_clicked = Signal(int)

    def __init__(self, recipe):
        super().__init__()
        self.recipe_id = recipe.id
        self.init_ui(recipe)

    def init_ui(self, recipe):
        self.setFrameShape(QFrame.StyledPanel)
        self.setObjectName("RecipeCard")
        self.setCursor(QCursor(Qt.PointingHandCursor))

        layout = QVBoxLayout(self)
        layout.setContentsMargins(15, 15, 15, 15)

        # Title
        title = QLabel(recipe.nombre)
        title.setStyleSheet("font-size: 18px; font-weight: bold; color: #ffffff;")
        title.setWordWrap(True)
        layout.addWidget(title)

        # Info row
        info_layout = QHBoxLayout()
        cat_name = recipe.categoria.nombre if recipe.categoria else "Sin categoría"
        info_label = QLabel(f"🍲 {cat_name} | ⏱️ {recipe.tiempo_preparacion} min | 👥 {recipe.raciones}")
        info_label.setStyleSheet("color: #aaaaaa; font-size: 12px;")
        info_layout.addWidget(info_label)

        if recipe.favorita:
            fav_label = QLabel("⭐")
            info_layout.addWidget(fav_label)

        info_layout.addStretch()
        layout.addLayout(info_layout)

        # Actions row
        actions_layout = QHBoxLayout()
        actions_layout.addStretch()

        btn_edit = QPushButton("✏️")
        btn_edit.setToolTip("Editar")
        btn_edit.clicked.connect(self.on_edit)
        btn_edit.setStyleSheet("background: transparent; border: none; font-size: 16px;")

        btn_dup = QPushButton("📋")
        btn_dup.setToolTip("Duplicar")
        btn_dup.clicked.connect(self.on_duplicate)
        btn_dup.setStyleSheet("background: transparent; border: none; font-size: 16px;")

        btn_del = QPushButton("🗑️")
        btn_del.setToolTip("Eliminar")
        btn_del.clicked.connect(self.on_delete)
        btn_del.setStyleSheet("background: transparent; border: none; font-size: 16px;")

        actions_layout.addWidget(btn_edit)
        actions_layout.addWidget(btn_dup)
        actions_layout.addWidget(btn_del)

        layout.addLayout(actions_layout)

        self.setStyleSheet("""
            #RecipeCard {
                background-color: #3b3b3b;
                border-radius: 8px;
                border: 1px solid #4a4a4a;
            }
            #RecipeCard:hover {
                background-color: #454545;
                border: 1px solid #5a5a5a;
            }
        """)

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.clicked.emit(self.recipe_id)
        super().mousePressEvent(event)

    def on_edit(self, event):
        self.edit_clicked.emit(self.recipe_id)

    def on_delete(self, event):
        self.delete_clicked.emit(self.recipe_id)

    def on_duplicate(self, event):
        self.duplicate_clicked.emit(self.recipe_id)
