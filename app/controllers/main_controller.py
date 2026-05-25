from PySide6.QtWidgets import QApplication
import sys
from app.views.main_window import MainWindow
from app.services.recipe_service import RecipeService
from app.database.connection import init_db

class MainController:
    def __init__(self):
        from app.services.backup_service import BackupService
        # Initialize database and default data
        init_db()
        RecipeService.initialize_categories_if_empty()

        # Load sample recipes if empty
        if len(RecipeService.get_all_recipes()) == 0:
            self.load_sample_data()

        # Perform an automatic backup on startup
        BackupService.create_backup()

        self.app = QApplication(sys.argv)
        self.main_window = MainWindow()

    def load_sample_data(self):
        categorias = RecipeService.get_all_categories()
        pasta_id = next((c.id for c in categorias if c.nombre == "Pasta"), None)
        carne_id = next((c.id for c in categorias if c.nombre == "Carne"), None)

        if pasta_id:
            RecipeService.create_recipe(
                nombre="Macarrones con Tomate",
                categoria_id=pasta_id,
                ingredientes="Macarrones, Tomate frito, Cebolla, Queso rallado",
                elaboracion="1. Cocer la pasta.\n2. Sofreír la cebolla.\n3. Añadir el tomate.\n4. Mezclar y gratinar con queso.",
                tiempo_preparacion=20,
                raciones=2,
                dificultad="Baja",
                favorita=True,
                etiquetas_nombres=["Rápido", "Económico"]
            )

        if carne_id:
            RecipeService.create_recipe(
                nombre="Pollo al Horno con Patatas",
                categoria_id=carne_id,
                ingredientes="Pollo entero, Patatas, Ajo, Vino blanco, Romero, Aceite, Sal",
                elaboracion="1. Precalentar el horno a 200ºC.\n2. Cortar las patatas en rodajas y ponerlas en la bandeja.\n3. Colocar el pollo encima, salpimentar y añadir ajo y romero.\n4. Regar con vino blanco y aceite.\n5. Hornear durante 45-60 min hasta que esté dorado.",
                tiempo_preparacion=60,
                raciones=4,
                dificultad="Media",
                favorita=False,
                etiquetas_nombres=["Horno", "Familiar"]
            )

    def run(self):
        self.main_window.show()
        return self.app.exec()
