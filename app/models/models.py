from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, ForeignKey, Table
from sqlalchemy.orm import relationship
import datetime
from app.database.connection import Base

# Tabla de asociación (many-to-many) entre Receta y Etiqueta
receta_etiquetas = Table(
    'receta_etiquetas', Base.metadata,
    Column('receta_id', Integer, ForeignKey('recetas.id'), primary_key=True),
    Column('etiqueta_id', Integer, ForeignKey('etiquetas.id'), primary_key=True)
)

class Categoria(Base):
    __tablename__ = 'categorias'

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(50), nullable=False, unique=True)
    orden = Column(Integer, default=0)

    recetas = relationship('Receta', back_populates='categoria')

class Etiqueta(Base):
    __tablename__ = 'etiquetas'

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(50), nullable=False, unique=True)

    recetas = relationship('Receta', secondary=receta_etiquetas, back_populates='etiquetas')

class Receta(Base):
    __tablename__ = 'recetas'

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(150), nullable=False)
    categoria_id = Column(Integer, ForeignKey('categorias.id'), nullable=True)
    ingredientes = Column(Text, nullable=False)
    elaboracion = Column(Text, nullable=False)
    imagen = Column(String(255), nullable=True)
    tiempo_preparacion = Column(Integer, default=0) # en minutos
    raciones = Column(Integer, default=1)
    dificultad = Column(String(20), default="Media") # Baja, Media, Alta
    favorita = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)

    categoria = relationship('Categoria', back_populates='recetas')
    etiquetas = relationship('Etiqueta', secondary=receta_etiquetas, back_populates='recetas')
    historial = relationship('HistorialPreparacion', back_populates='receta', cascade="all, delete-orphan")

class HistorialPreparacion(Base):
    __tablename__ = 'historial_preparacion'

    id = Column(Integer, primary_key=True, index=True)
    receta_id = Column(Integer, ForeignKey('recetas.id'), nullable=False)
    fecha = Column(DateTime, nullable=False)
    tipo_comida = Column(String(20), default="Comida") # Comida, Cena
    notas = Column(Text, nullable=True)

    receta = relationship('Receta', back_populates='historial')
