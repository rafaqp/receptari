from PySide6.QtWidgets import (QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, QStackedWidget,
                                 QLineEdit, QPushButton, QComboBox, QScrollArea, QGridLayout,
                                 QLabel, QFormLayout, QTextEdit, QSpinBox, QCheckBox, QMessageBox)
from PySide6.QtCore import Qt
from app.widgets.sidebar import Sidebar
from app.widgets.recipe_card import RecipeCard
from app.widgets.calendar_view import CalendarView
from app.services.recipe_service import RecipeService
from app.services.stats_service import StatsService

class FormRecipe(QWidget):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        self.recipe_id = None
        self.init_ui()

    def init_ui(self):
        layout = QFormLayout(self)

        self.le_nombre = QLineEdit()
        self.cb_categoria = QComboBox()
        self.te_ingredientes = QTextEdit()
        self.te_elaboracion = QTextEdit()
        self.sb_tiempo = QSpinBox()
        self.sb_tiempo.setMaximum(1000)
        self.sb_raciones = QSpinBox()
        self.sb_raciones.setMinimum(1)
        self.cb_dificultad = QComboBox()
        self.cb_dificultad.addItems(["Baja", "Media", "Alta"])
        self.chk_favorita = QCheckBox("Favorita")
        self.le_etiquetas = QLineEdit()
        self.le_etiquetas.setPlaceholderText("Separadas por comas")

        layout.addRow("Nombre:", self.le_nombre)
        layout.addRow("Categoría:", self.cb_categoria)
        layout.addRow("Ingredientes:", self.te_ingredientes)
        layout.addRow("Elaboración:", self.te_elaboracion)
        layout.addRow("Tiempo (min):", self.sb_tiempo)
        layout.addRow("Raciones:", self.sb_raciones)
        layout.addRow("Dificultad:", self.cb_dificultad)
        layout.addRow("Etiquetas:", self.le_etiquetas)
        layout.addRow("", self.chk_favorita)

        btn_layout = QHBoxLayout()
        self.btn_save = QPushButton("Guardar")
        self.btn_save.clicked.connect(self.save)
        self.btn_cancel = QPushButton("Cancelar")
        self.btn_cancel.clicked.connect(self.cancel)
        btn_layout.addWidget(self.btn_save)
        btn_layout.addWidget(self.btn_cancel)

        layout.addRow("", btn_layout)

    def load_categories(self):
        self.cb_categoria.clear()
        categorias = RecipeService.get_all_categories()
        for c in categorias:
            self.cb_categoria.addItem(c.nombre, c.id)

    def set_recipe(self, recipe_id=None):
        self.load_categories()
        self.recipe_id = recipe_id
        if recipe_id:
            recipe = RecipeService.get_recipe_by_id(recipe_id)
            self.le_nombre.setText(recipe.nombre)
            idx = self.cb_categoria.findData(recipe.categoria_id)
            if idx >= 0: self.cb_categoria.setCurrentIndex(idx)
            self.te_ingredientes.setText(recipe.ingredientes)
            self.te_elaboracion.setText(recipe.elaboracion)
            self.sb_tiempo.setValue(recipe.tiempo_preparacion)
            self.sb_raciones.setValue(recipe.raciones)
            self.cb_dificultad.setCurrentText(recipe.dificultad)
            self.chk_favorita.setChecked(recipe.favorita)
            self.le_etiquetas.setText(", ".join([e.nombre for e in recipe.etiquetas]))
        else:
            self.le_nombre.clear()
            self.te_ingredientes.clear()
            self.te_elaboracion.clear()
            self.sb_tiempo.setValue(0)
            self.sb_raciones.setValue(1)
            self.cb_dificultad.setCurrentIndex(1)
            self.chk_favorita.setChecked(False)
            self.le_etiquetas.clear()

    def save(self):
        nombre = self.le_nombre.text().strip()
        if not nombre:
            QMessageBox.warning(self, "Error", "El nombre es obligatorio")
            return

        categoria_id = self.cb_categoria.currentData()
        ingredientes = self.te_ingredientes.toPlainText()
        elaboracion = self.te_elaboracion.toPlainText()
        tiempo = self.sb_tiempo.value()
        raciones = self.sb_raciones.value()
        dificultad = self.cb_dificultad.currentText()
        favorita = self.chk_favorita.isChecked()
        etiquetas = [e.strip() for e in self.le_etiquetas.text().split(",") if e.strip()]

        if self.recipe_id:
            RecipeService.update_recipe(self.recipe_id, nombre=nombre, categoria_id=categoria_id,
                                        ingredientes=ingredientes, elaboracion=elaboracion,
                                        tiempo_preparacion=tiempo, raciones=raciones,
                                        dificultad=dificultad, favorita=favorita, etiquetas_nombres=etiquetas)
        else:
            RecipeService.create_recipe(nombre, categoria_id, ingredientes, elaboracion,
                                        tiempo_preparacion=tiempo, raciones=raciones,
                                        dificultad=dificultad, favorita=favorita, etiquetas_nombres=etiquetas)

        self.main_window.refresh_recipes()
        self.main_window.stacked_widget.setCurrentIndex(0)

    def cancel(self):
        self.main_window.stacked_widget.setCurrentIndex(0)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Recetario Personal")
        self.resize(1024, 768)
        self.init_ui()
        self.refresh_recipes()

    def init_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Sidebar
        self.sidebar = Sidebar()
        self.sidebar.nav_clicked.connect(self.navigate)
        main_layout.addWidget(self.sidebar)

        # Main content area
        self.stacked_widget = QStackedWidget()
        main_layout.addWidget(self.stacked_widget)

        # 0: Recipe List View
        self.view_recipes = QWidget()
        self.setup_recipes_view()
        self.stacked_widget.addWidget(self.view_recipes)

        # 1: Calendar View
        self.view_calendar = CalendarView()
        self.stacked_widget.addWidget(self.view_calendar)

        # 2: Suggestions View
        self.view_suggestions = QWidget()
        self.setup_suggestions_view()
        self.stacked_widget.addWidget(self.view_suggestions)

        # 3: Form View
        self.view_form = FormRecipe(self)
        self.stacked_widget.addWidget(self.view_form)

        # Dark mode styling
        self.setStyleSheet("""
            QMainWindow { background-color: #1e1e1e; color: #ffffff; }
            QWidget { background-color: #1e1e1e; color: #ffffff; font-family: 'Segoe UI', Arial, sans-serif; }
            QLineEdit, QTextEdit, QComboBox, QSpinBox {
                background-color: #2b2b2b; color: white; border: 1px solid #444; padding: 5px; border-radius: 4px;
            }
            QPushButton {
                background-color: #4a90e2; color: white; border: none; padding: 8px 15px; border-radius: 4px; font-weight: bold;
            }
            QPushButton:hover { background-color: #357abd; }
            QScrollArea { border: none; }
        """)

    def setup_recipes_view(self):
        layout = QVBoxLayout(self.view_recipes)

        # Toolbar
        toolbar = QHBoxLayout()
        self.search_bar = QLineEdit()
        self.search_bar.setPlaceholderText("Buscar recetas o ingredientes...")
        self.search_bar.textChanged.connect(self.refresh_recipes)

        self.cat_filter = QComboBox()
        self.cat_filter.addItem("Todas las categorías", None)
        categorias = RecipeService.get_all_categories()
        for c in categorias:
            self.cat_filter.addItem(c.nombre, c.id)
        self.cat_filter.currentIndexChanged.connect(self.refresh_recipes)

        btn_add = QPushButton("+ Nueva Receta")
        btn_add.clicked.connect(self.new_recipe)

        toolbar.addWidget(self.search_bar)
        toolbar.addWidget(self.cat_filter)
        toolbar.addWidget(btn_add)
        layout.addLayout(toolbar)

        # Scroll area for cards
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.cards_container = QWidget()
        self.cards_layout = QGridLayout(self.cards_container)
        self.cards_layout.setAlignment(Qt.AlignTop)
        self.scroll_area.setWidget(self.cards_container)
        layout.addWidget(self.scroll_area)

    def setup_suggestions_view(self):
        layout = QVBoxLayout(self.view_suggestions)
        layout.addWidget(QLabel("<h2>Sugerencias (Hace tiempo que no las preparas)</h2>"))

        self.sugg_scroll = QScrollArea()
        self.sugg_scroll.setWidgetResizable(True)
        self.sugg_container = QWidget()
        self.sugg_layout = QGridLayout(self.sugg_container)
        self.sugg_layout.setAlignment(Qt.AlignTop)
        self.sugg_scroll.setWidget(self.sugg_container)
        layout.addWidget(self.sugg_scroll)

    def navigate(self, nav_id):
        if nav_id == "recetas":
            self.refresh_recipes()
            self.stacked_widget.setCurrentIndex(0)
        elif nav_id == "calendario":
            self.view_calendar.load_history()
            self.stacked_widget.setCurrentIndex(1)
        elif nav_id == "sugerencias":
            self.refresh_suggestions()
            self.stacked_widget.setCurrentIndex(2)

    def clear_layout(self, layout):
        while layout.count():
            item = layout.takeAt(0)
            widget = item.widget()
            if widget:
                widget.deleteLater()

    def refresh_recipes(self):
        self.clear_layout(self.cards_layout)
        search_q = self.search_bar.text()
        cat_id = self.cat_filter.currentData()

        recipes = RecipeService.get_all_recipes(search_query=search_q, categoria_id=cat_id)

        col = 0
        row = 0
        for recipe in recipes:
            card = RecipeCard(recipe)
            card.edit_clicked.connect(self.edit_recipe)
            card.delete_clicked.connect(self.delete_recipe)
            card.duplicate_clicked.connect(self.duplicate_recipe)
            self.cards_layout.addWidget(card, row, col)
            col += 1
            if col > 2:
                col = 0
                row += 1

    def refresh_suggestions(self):
        self.clear_layout(self.sugg_layout)
        recipes = StatsService.get_suggested_recipes()
        col = 0
        row = 0
        for recipe in recipes:
            card = RecipeCard(recipe)
            card.edit_clicked.connect(self.edit_recipe)
            card.delete_clicked.connect(self.delete_recipe)
            card.duplicate_clicked.connect(self.duplicate_recipe)
            self.sugg_layout.addWidget(card, row, col)
            col += 1
            if col > 2:
                col = 0
                row += 1

    def new_recipe(self):
        self.view_form.set_recipe(None)
        self.stacked_widget.setCurrentIndex(3)

    def edit_recipe(self, recipe_id):
        self.view_form.set_recipe(recipe_id)
        self.stacked_widget.setCurrentIndex(3)

    def delete_recipe(self, recipe_id):
        reply = QMessageBox.question(self, 'Confirmar', '¿Seguro que quieres eliminar esta receta?', QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
        if reply == QMessageBox.Yes:
            RecipeService.delete_recipe(recipe_id)
            self.refresh_recipes()
            self.refresh_suggestions()

    def duplicate_recipe(self, recipe_id):
        RecipeService.duplicate_recipe(recipe_id)
        self.refresh_recipes()
