#! /usr/bin/env python3
from app.database.connection import init_db
from app.models.models import *

print("Inicializando base de datos...")
init_db()
print("Base de datos inicializada correctamente.")