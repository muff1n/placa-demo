from fastapi import FastAPI
import sqlite3

app = FastAPI(title="API Validación Demo")

DB_NAME = "datos.db"

@app.get("/validar/{placa}")
def validar_placa(placa: str):
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("""
        SELECT 
            "EMPRESA O ASOCIACION",
            CODIGO,
            NOMBRES_PROPIETARIO,
            APELLIDOS_PROPIETARIO,
            NOMBRES_CONDUCTOR,
            APELLIDOS_CONDUCTOR,
            COLOR,
            ESTADO
        FROM registros
        WHERE PLACA = ?
    """, (placa.upper(),))

    row = cursor.fetchone()
    conn.close()

    if row:
        return {
            "existe": True,
            "empresa_o_asociacion": row["EMPRESA O ASOCIACION"],
            "codigo": row["CODIGO"],
            "nombres_propietario": row["NOMBRES_PROPIETARIO"],
            "apellidos_propietario": row["APELLIDOS_PROPIETARIO"],
            "nombres_conductor": row["NOMBRES_CONDUCTOR"],
            "apellidos_conductor": row["APELLIDOS_CONDUCTOR"],
            "color": row["COLOR"],
            "estado": row["ESTADO"],
        }
    else:
        return {
            "existe": False
        }