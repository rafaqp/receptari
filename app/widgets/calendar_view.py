from PySide6.QtWidgets import QWidget, QVBoxLayout, QCalendarWidget, QLabel, QListWidget, QListWidgetItem, QHBoxLayout, QPushButton, QMessageBox, QDialog, QComboBox, QTextEdit
from PySide6.QtCore import Qt, QDate
import datetime
from app.services.stats_service import StatsService
from app.services.recipe_service import RecipeService

class EventDialog(QDialog):
    def __init__(self, date, parent=None):
        super().__init__(parent)
        self.date = date
        self.setWindowTitle(f"Añadir a {date.toString('dd/MM/yyyy')}")
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)

        layout.addWidget(QLabel("Receta:"))
        self.cb_recetas = QComboBox()
        recetas = RecipeService.get_all_recipes()
        for r in recetas:
            self.cb_recetas.addItem(r.nombre, r.id)
        layout.addWidget(self.cb_recetas)

        layout.addWidget(QLabel("Tipo:"))
        self.cb_tipo = QComboBox()
        self.cb_tipo.addItems(["Comida", "Cena"])
        layout.addWidget(self.cb_tipo)

        layout.addWidget(QLabel("Notas:"))
        self.te_notas = QTextEdit()
        layout.addWidget(self.te_notas)

        btn_box = QHBoxLayout()
        btn_save = QPushButton("Guardar")
        btn_save.clicked.connect(self.accept)
        btn_cancel = QPushButton("Cancelar")
        btn_cancel.clicked.connect(self.reject)

        btn_box.addWidget(btn_save)
        btn_box.addWidget(btn_cancel)
        layout.addLayout(btn_box)

    def get_data(self):
        return {
            "recipe_id": self.cb_recetas.currentData(),
            "tipo_comida": self.cb_tipo.currentText(),
            "notas": self.te_notas.toPlainText()
        }

class CalendarView(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()
        self.load_history()

    def init_ui(self):
        layout = QVBoxLayout(self)

        # Calendar
        self.calendar = QCalendarWidget()
        self.calendar.setGridVisible(True)
        self.calendar.setStyleSheet("""
            QCalendarWidget QWidget { alternate-background-color: #3b3b3b; color: #fff; }
            QCalendarWidget QToolButton { color: white; background-color: #2b2b2b; }
            QCalendarWidget QMenu { color: white; background-color: #2b2b2b; }
            QCalendarWidget QSpinBox { color: white; background-color: #2b2b2b; }
        """)
        self.calendar.selectionChanged.connect(self.on_date_selected)
        self.calendar.currentPageChanged.connect(self.load_history)
        layout.addWidget(self.calendar)

        # Events for selected date
        self.lbl_selected = QLabel("Eventos")
        self.lbl_selected.setStyleSheet("font-size: 18px; font-weight: bold; margin-top: 10px;")
        layout.addWidget(self.lbl_selected)

        self.event_list = QListWidget()
        self.event_list.setStyleSheet("background-color: #2b2b2b; color: white; border: 1px solid #444;")
        layout.addWidget(self.event_list)

        btn_layout = QHBoxLayout()
        btn_add = QPushButton("Añadir Comida")
        btn_add.clicked.connect(self.add_event)
        btn_del = QPushButton("Eliminar Seleccionado")
        btn_del.clicked.connect(self.del_event)

        btn_layout.addWidget(btn_add)
        btn_layout.addWidget(btn_del)
        layout.addLayout(btn_layout)

        self.history_data = []

    def load_history(self, year=None, month=None):
        if not year or not month:
            year = self.calendar.yearShown()
            month = self.calendar.monthShown()

        self.history_data = StatsService.get_history(year, month)
        self.on_date_selected() # Refresh list for current date

    def on_date_selected(self):
        self.event_list.clear()
        selected = self.calendar.selectedDate()
        self.lbl_selected.setText(f"Comidas para {selected.toString('dd/MM/yyyy')}")

        for event in self.history_data:
            event_date = QDate(event.fecha.year, event.fecha.month, event.fecha.day)
            if event_date == selected:
                item_text = f"[{event.tipo_comida}] {event.receta.nombre}"
                if event.notas:
                    item_text += f" - {event.notas}"
                item = QListWidgetItem(item_text)
                item.setData(Qt.UserRole, event.id)
                self.event_list.addItem(item)

    def add_event(self):
        selected = self.calendar.selectedDate()
        dialog = EventDialog(selected, self)
        if dialog.exec_() == QDialog.Accepted:
            data = dialog.get_data()
            if data["recipe_id"]:
                py_date = datetime.datetime(selected.year(), selected.month(), selected.day())
                StatsService.add_to_history(data["recipe_id"], py_date, data["tipo_comida"], data["notas"])
                self.load_history()

    def del_event(self):
        item = self.event_list.currentItem()
        if item:
            event_id = item.data(Qt.UserRole)
            reply = QMessageBox.question(self, 'Confirmar', '¿Eliminar este evento?', QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
            if reply == QMessageBox.Yes:
                StatsService.delete_history_event(event_id)
                self.load_history()
