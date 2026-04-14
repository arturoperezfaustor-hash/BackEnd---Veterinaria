from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
from datetime import datetime
import sqlite3

app = FastAPI()

# Database setup
def get_db_connection():
    conn = sqlite3.connect('veterinaria.db')
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS servicios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        costo REAL NOT NULL
    )''')
    cursor.execute('''CREATE TABLE IF NOT EXISTS atenciones (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre_dueno TEXT NOT NULL,
        mascota TEXT NOT NULL,
        servicio TEXT NOT NULL,
        fecha TEXT NOT NULL
    )''')
    conn.commit()
    conn.close()

init_db()

# Pydantic models
class ServicioIn(BaseModel):
    nombre: str
    costo: float

class ServicioOut(BaseModel):
    id: int
    nombre: str
    costo: float

class AtencionIn(BaseModel):
    nombre_dueno: str
    mascota: str
    servicio: str

class AtencionOut(BaseModel):
    id: int
    nombre_dueno: str
    mascota: str
    servicio: str
    fecha: str

# Endpoints
@app.post('/servicios', response_model=ServicioOut)
def agregar_servicio(servicio: ServicioIn):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('INSERT INTO servicios (nombre, costo) VALUES (?, ?)', (servicio.nombre, servicio.costo))
    conn.commit()
    servicio_id = cursor.lastrowid
    conn.close()
    return {"id": servicio_id, **servicio.dict()}

@app.get('/servicios', response_model=List[ServicioOut])
def listar_servicios():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM servicios')
    servicios = cursor.fetchall()
    conn.close()
    return [dict(s) for s in servicios]

@app.post('/atenciones', response_model=AtencionOut)
def agregar_atencion(atencion: AtencionIn):
    fecha_actual = datetime.now().isoformat()
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('INSERT INTO atenciones (nombre_dueno, mascota, servicio, fecha) VALUES (?, ?, ?, ?)',
                   (atencion.nombre_dueno, atencion.mascota, atencion.servicio, fecha_actual))
    conn.commit()
    atencion_id = cursor.lastrowid
    conn.close()
    return {"id": atencion_id, **atencion.dict(), "fecha": fecha_actual}

# Endpoint para listar servicios de mascotas por dueño y su costo total
from fastapi import Query
from collections import defaultdict

@app.get('/servicios-por-dueno')
def listar_servicios_por_dueno(nombre_dueno: str = Query(..., description="Nombre del dueño")):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT a.mascota, a.servicio, s.costo
        FROM atenciones a
        JOIN servicios s ON a.servicio = s.nombre
        WHERE a.nombre_dueno = ?
    ''', (nombre_dueno,))
    rows = cursor.fetchall()
    conn.close()
    servicios_por_mascota = defaultdict(list)
    costo_total = 0.0
    for row in rows:
        servicios_por_mascota[row['mascota']].append({
            'servicio': row['servicio'],
            'costo': row['costo']
        })
        costo_total += row['costo']
    return {
        'nombre_dueno': nombre_dueno,
        'servicios_por_mascota': servicios_por_mascota,
        'costo_total': costo_total
    }
