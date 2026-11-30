# APK (Android) — cómo generar el archivo .apk

La página web de este proyecto se convierte en app Android con **Capacitor**:
la misma página (HTML + CSS + JS) se empaqueta dentro de una app nativa.

> El archivo `.apk` **no viene incluido** en el repositorio: se genera en tu
> computadora con Android Studio, porque necesita el SDK de Android.
> Aquí están los pasos, son los mismos que se usan para cualquier app Capacitor.

## Requisitos

- Node.js 18 o superior (`node --version`)
- Android Studio con el SDK de Android instalado
- Java 17 (lo instala Android Studio)

## Pasos

```bash
# 1. Instalar dependencias
npm install

# 2. Crear el proyecto Android (solo la primera vez)
npm run android:add

# 3. Copiar la web dentro del proyecto Android
npm run android:sync

# 4. Abrir en Android Studio
npm run android:open
```

## En Android Studio

1. Espera a que termine la sincronización de Gradle (barra inferior).
2. Menú **Build → Build App Bundle(s) / APK(s) → Build APK(s)**.
3. Cuando termine, haz clic en **locate** en la notificación.
4. El archivo queda en:
   `android/app/build/outputs/apk/debug/app-debug.apk`

Ese `app-debug.apk` es el que se instala en el celular (activa
“instalar apps de orígenes desconocidos” para ese archivo).

## Notas

- El `appId` es `mx.edu.upatlautla.bobinatesla` y el nombre de la app es
  “Bobina de Tesla” (ver `capacitor.config.json`).
- Si cambias la página web (`index.html`, `css/`, `js/`), repite el paso 3
  (`npm run android:sync`) antes de generar el APK de nuevo.
- El registro de pruebas guardado en el navegador (localStorage) funciona
  dentro de la app; la base de datos SQLite del servidor solo se usa cuando
  corre `backend/server.py` en una computadora.
