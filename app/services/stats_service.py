import datetime
from app.database.connection import get_session
from app.models.models import Receta, HistorialPreparacion
from sqlalchemy import func
from sqlalchemy.orm import joinedload

class StatsService:
    @staticmethod
    def get_days_since_last_prepared(recipe_id):
        with get_session() as session:
            last_prep = session.query(HistorialPreparacion).filter(
                HistorialPreparacion.receta_id == recipe_id
            ).order_by(HistorialPreparacion.fecha.desc()).first()

            if not last_prep:
                return None

            today = datetime.datetime.now().date()
            prep_date = last_prep.fecha.date()
            delta = today - prep_date
            return delta.days

    @staticmethod
    def check_recent_usage(recipe_id, threshold_days=7):
        days = StatsService.get_days_since_last_prepared(recipe_id)
        if days is not None and days < threshold_days:
            return True, days
        return False, days

    @staticmethod
    def get_suggested_recipes(limit=5):
        with get_session() as session:
            # Obtener recetas que no están en el historial reciente
            threshold_date = datetime.datetime.now() - datetime.timedelta(days=14)

            # Recetas que nunca se han preparado o hace mucho tiempo
            subquery = session.query(HistorialPreparacion.receta_id).filter(
                HistorialPreparacion.fecha >= threshold_date
            ).subquery()

            suggested = session.query(Receta).options(
                joinedload(Receta.categoria)
            ).filter(
                Receta.id.notin_(subquery)
            ).order_by(func.random()).limit(limit).all()

            return suggested

    @staticmethod
    def add_to_history(recipe_id, date, tipo_comida="Comida", notas=None):
        with get_session() as session:
            historial = HistorialPreparacion(
                receta_id=recipe_id,
                fecha=date,
                tipo_comida=tipo_comida,
                notas=notas
            )
            session.add(historial)
            session.commit()
            session.refresh(historial)
            return historial

    @staticmethod
    def get_history(year, month):
        with get_session() as session:
            start_date = datetime.datetime(year, month, 1)
            if month == 12:
                end_date = datetime.datetime(year + 1, 1, 1)
            else:
                end_date = datetime.datetime(year, month + 1, 1)

            history = session.query(HistorialPreparacion).options(
                joinedload(HistorialPreparacion.receta)
            ).filter(
                HistorialPreparacion.fecha >= start_date,
                HistorialPreparacion.fecha < end_date
            ).all()
            return history

    @staticmethod
    def delete_history_event(event_id):
        with get_session() as session:
            event = session.query(HistorialPreparacion).filter(HistorialPreparacion.id == event_id).first()
            if event:
                session.delete(event)
                session.commit()
                return True
            return False
