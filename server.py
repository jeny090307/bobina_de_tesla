#!/usr/bin/env python3
"""Servidor web + API de la Bobina de Tesla.

Sin dependencias externas: solo la biblioteca estándar de Python 3.
Sirve la página (index.html, css, js, assets) y una API REST con SQLite.

Uso:
    python backend/server.py            # http://localhost:8000
    python backend/server.py 8080       # otro puerto

API:
    GET  /api/pruebas        -> lista de pruebas (JSON)
    POST /api/pruebas        -> guarda una prueba {np, voltaje, distancia_cm, resultado, observacion}
    GET  /api/leyes         -> leyes de la base de datos
    GET  /api/materiales    -> materiales de la base de datos
"""
import json
import sqlite3
import sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "database" / "tesla.db"
SCHEMA = ROOT / "database" / "schema.sql"


def get_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    DB.parent.mkdir(parents=True, exist_ok=True)
    if DB.exists():
        return
    conn = get_db()
    conn.executescript(SCHEMA.read_text(encoding="utf-8"))
    conn.commit()
    conn.close()
    print(f"Base de datos creada: {DB}")


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def _json(self, data, status=200):
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = urlparse(self.path).path
        if path == "/api/pruebas":
            with get_db() as conn:
                rows = conn.execute(
                    "SELECT * FROM pruebas ORDER BY id DESC"
                ).fetchall()
            return self._json([dict(r) for r in rows])
        if path in ("/api/leyes", "/api/materiales"):
            tabla = path.split("/")[-1]
            with get_db() as conn:
                rows = conn.execute(f"SELECT * FROM {tabla}").fetchall()
            return self._json([dict(r) for r in rows])
        return super().do_GET()

    def do_POST(self):
        path = urlparse(self.path).path
        if path != "/api/pruebas":
            return self._json({"error": "ruta no encontrada"}, status=404)
        try:
            data = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            np_ = int(data["np"])
            voltaje = float(data["voltaje"])
            if np_ < 1 or np_ > 5:
                raise ValueError("Np debe ser de 1 a 5")
        except (KeyError, TypeError, ValueError) as exc:
            return self._json({"error": f"datos inválidos: {exc}"}, status=400)
        with get_db() as conn:
            cur = conn.execute(
                "INSERT INTO pruebas (np, voltaje, distancia_cm, resultado, observacion)"
                " VALUES (?, ?, ?, ?, ?)",
                (np_, voltaje, data.get("distancia_cm"),
                 data.get("resultado", ""), data.get("observacion", "")),
            )
            conn.commit()
            row = conn.execute(
                "SELECT * FROM pruebas WHERE id = ?", (cur.lastrowid,)
            ).fetchone()
        return self._json(dict(row), status=201)


if __name__ == "__main__":
    init_db()
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print(f"Bobina de Tesla en http://localhost:{port}")
    print("Ctrl+C para detener el servidor.")
    server.serve_forever()
