# Bobina de Tesla — Web + GitHub + HTML + CSS + Base de Datos + APK

Proyecto estudiantil de la **Universidad Politécnica de Atlautla**:
mini bobina de Tesla de baja potencia, con su documento completo convertido
en página web, base de datos de pruebas y app Android.

Alumnas: Martínez Vera Jennifer Yatziri · Silva González Dafne Lucero
Profesor: García Lara Javier · Atlautla de Victoria, Edo. Mex., 2026

## Qué contiene

| Parte | Archivos |
|---|---|
| **Web (HTML + CSS + JS)** | `index.html`, `css/style.css`, `js/app.js` |
| **Base de datos (BD, SQLite)** | `database/schema.sql`, `backend/init_db.py` |
| **Servidor + API** | `backend/server.py` (Python, sin dependencias) |
| **APK (Android)** | `android/` + `capacitor.config.json`, ver `docs/APK.md` |
| **Documento original** | `docs/bobina-tesla-proyecto-corregido.docx` |
| **Diagramas** | `assets/img/diagrama-circuito.png`, `assets/img/esquema-bd139.png` |

La página incluye todo el contenido del documento: qué es, inventor,
historia, funcionamiento, leyes (Ohm, Kirchhoff, Faraday, Lenz, Maxwell,
Ampère/Biot-Savart, Coulomb y conservación de la energía), aplicaciones,
ventajas y desventajas, metodología, circuito, observaciones y conclusiones.
Además tiene una **calculadora** de voltaje teórico (Vs/Vp = Ns/Np), un
**buscador** y un **registro de pruebas**.

## Ver la página sin instalar nada

Solo abre el archivo `index.html` con doble clic. La calculadora, el
buscador y el registro de pruebas funcionan guardando en tu navegador.

## Con servidor y base de datos (recomendado)

```bash
# 1. Crear la base de datos SQLite
python backend/init_db.py

# 2. Iniciar el servidor
python backend/server.py
```

Abre http://localhost:8000 — las pruebas que registres se guardan en
`database/tesla.db` (tablas `pruebas`, `leyes` y `materiales`).

API disponible:

- `GET /api/pruebas` — lista de pruebas
- `POST /api/pruebas` — guarda una prueba
- `GET /api/leyes` — leyes de la base de datos
- `GET /api/materiales` — materiales de la base de datos

## Subirlo a GitHub

Guía paso a paso en [`docs/GUIA-GITHUB.md`](docs/GUIA-GITHUB.md).
Resumen:

```bash
git init
git add .
git commit -m "Proyecto Bobina de Tesla: web, base de datos y APK"
git branch -M main
git remote add origin https://github.com/TU_USUARIO/bobina-tesla-web.git
git push -u origin main
```

GitHub no acepta la contraseña de tu cuenta para subir por git:
necesitas un **Personal Access Token** (ver la guía).

## Publicar la página gratis (GitHub Pages)

1. En el repositorio de GitHub ve a **Settings → Pages**.
2. En **Build and deployment → Source** elige **GitHub Actions**.
3. Al hacer `push` a `main`, el workflow `.github/workflows/deploy-pages.yml`
   publica la página automáticamente. La dirección queda como:
   `https://TU_USUARIO.github.io/bobina-tesla-web/`

## Generar el APK

El `.apk` no se genera aquí: se construye con Android Studio y Capacitor.
Pasos completos en [`docs/APK.md`](docs/APK.md):

```bash
npm install
npm run android:add     # solo la primera vez
npm run android:sync
npm run android:open    # luego: Build → Build APK(s)
```

## Seguridad

Solo la versión mini de 9 a 24 V de corriente directa. Prohibido usar
transformadores de microondas, de letreros de neón o conectar directo
a 127 V. No tocar la terminal superior mientras funciona. Pruebas de
3 a 5 segundos, con supervisión del profesor.
