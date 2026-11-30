#!/usr/bin/env python3
"""Crea (o recrea) la base de datos SQLite desde database/schema.sql.

Uso:
    python backend/init_db.py
"""
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "database" / "tesla.db"
SCHEMA = ROOT / "database" / "schema.sql"

if DB.exists():
    DB.unlink()
conn = sqlite3.connect(DB)
conn.executescript(SCHEMA.read_text(encoding="utf-8"))
conn.commit()
print("Leyes:", conn.execute("SELECT COUNT(*) FROM leyes").fetchone()[0])
print("Materiales:", conn.execute("SELECT COUNT(*) FROM materiales").fetchone()[0])
print("Pruebas:", conn.execute("SELECT COUNT(*) FROM pruebas").fetchone()[0])
print(f"Base de datos creada en {DB}")
conn.close()
