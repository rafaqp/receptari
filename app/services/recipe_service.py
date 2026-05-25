from app.database.connection import get_session
from app.models.models import Receta, Categoria, Etiqueta, HistorialPreparacion
from sqlalchemy.orm import joinedload
from sqlalchemy import or_

class RecipeService:
    @staticmethod
    def initialize_categories_if_empty():
        with get_session() as session:
            count = session.query(Categoria).count()
            if count == 0:
                categorias = [
                    Categoria(nombre="Pasta", orden=1),
                    Categoria(nombre="Carne", orden=2),
                    Categoria(nombre="Pescado", orden=3),
                    Categoria(nombre="Arroces", orden=4),
                    Categoria(nombre="Verduras", orden=5),
                    Categoria(nombre="Postres", orden=6),
                    Categoria(nombre="Sopas", orden=7)
                ]
                session.add_all(categorias)
                session.commit()

    @staticmethod
    def get_all_categories():
        with get_session() as session:
            return session.query(Categoria).order_by(Categoria.orden).all()

    @staticmethod
    def create_category(nombre, orden=0):
        with get_session() as session:
            categoria = Categoria(nombre=nombre, orden=orden)
            session.add(categoria)
            session.commit()
            return categoria

    @staticmethod
    def delete_category(categoria_id):
        with get_session() as session:
            cat = session.query(Categoria).filter(Categoria.id == categoria_id).first()
            if cat:
                session.delete(cat)
                session.commit()
                return True
            return False

    @staticmethod
    def get_all_recipes(search_query=None, categoria_id=None):
        with get_session() as session:
            query = session.query(Receta).options(joinedload(Receta.categoria), joinedload(Receta.etiquetas))

            if search_query:
                query = query.filter(
                    or_(
                        Receta.nombre.ilike(f"%{search_query}%"),
                        Receta.ingredientes.ilike(f"%{search_query}%")
                    )
                )

            if categoria_id:
                query = query.filter(Receta.categoria_id == categoria_id)

            return query.all()

    @staticmethod
    def get_recipe_by_id(recipe_id):
         with get_session() as session:
            return session.query(Receta).options(joinedload(Receta.categoria), joinedload(Receta.etiquetas)).filter(Receta.id == recipe_id).first()

    @staticmethod
    def create_recipe(nombre, categoria_id, ingredientes, elaboracion, imagen=None, tiempo_preparacion=0, raciones=1, dificultad="Media", favorita=False, etiquetas_nombres=None):
        with get_session() as session:
            receta = Receta(
                nombre=nombre,
                categoria_id=categoria_id,
                ingredientes=ingredientes,
                elaboracion=elaboracion,
                imagen=imagen,
                tiempo_preparacion=tiempo_preparacion,
                raciones=raciones,
                dificultad=dificultad,
                favorita=favorita
            )

            if etiquetas_nombres:
                for nombre_etiqueta in etiquetas_nombres:
                    etiqueta = session.query(Etiqueta).filter(Etiqueta.nombre == nombre_etiqueta).first()
                    if not etiqueta:
                        etiqueta = Etiqueta(nombre=nombre_etiqueta)
                    receta.etiquetas.append(etiqueta)

            session.add(receta)
            session.commit()
            session.refresh(receta)
            return receta

    @staticmethod
    def update_recipe(recipe_id, **kwargs):
        with get_session() as session:
            receta = session.query(Receta).filter(Receta.id == recipe_id).first()
            if not receta:
                return None

            etiquetas_nombres = kwargs.pop('etiquetas_nombres', None)

            for key, value in kwargs.items():
                if hasattr(receta, key):
                    setattr(receta, key, value)

            if etiquetas_nombres is not None:
                receta.etiquetas = []
                for nombre_etiqueta in etiquetas_nombres:
                    etiqueta = session.query(Etiqueta).filter(Etiqueta.nombre == nombre_etiqueta).first()
                    if not etiqueta:
                        etiqueta = Etiqueta(nombre=nombre_etiqueta)
                    receta.etiquetas.append(etiqueta)

            session.commit()
            return receta

    @staticmethod
    def delete_recipe(recipe_id):
        with get_session() as session:
            receta = session.query(Receta).filter(Receta.id == recipe_id).first()
            if receta:
                session.delete(receta)
                session.commit()
                return True
            return False

    @staticmethod
    def duplicate_recipe(recipe_id):
        with get_session() as session:
            original = session.query(Receta).options(joinedload(Receta.etiquetas)).filter(Receta.id == recipe_id).first()
            if not original:
                return None

            nueva = Receta(
                nombre=f"{original.nombre} (Copia)",
                categoria_id=original.categoria_id,
                ingredientes=original.ingredientes,
                elaboracion=original.elaboracion,
                imagen=original.imagen,
                tiempo_preparacion=original.tiempo_preparacion,
                raciones=original.raciones,
                dificultad=original.dificultad,
                favorita=False
            )

            for etiqueta in original.etiquetas:
                nueva.etiquetas.append(etiqueta)

            session.add(nueva)
            session.commit()
            session.refresh(nueva)
            return nueva
