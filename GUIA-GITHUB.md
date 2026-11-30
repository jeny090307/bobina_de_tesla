# Guía para subir el proyecto a GitHub

## 1. Crear el repositorio en GitHub

1. Entra a https://github.com y haz clic en **New repository** (o el botón `+`).
2. **Repository name:** `bobina-tesla-web`
3. Déjalo en **Public** (o Private, como prefieras).
4. **No** marques “Add a README file”, “Add .gitignore” ni “Choose a license”,
   porque este proyecto ya trae sus archivos.
5. Haz clic en **Create repository**.

## 2. Subir el código desde tu computadora

En la carpeta del proyecto (donde está este `README.md`):

```bash
git init
git add .
git commit -m "Proyecto Bobina de Tesla: web, base de datos y APK"
git branch -M main
git remote add origin https://github.com/TU_USUARIO/bobina-tesla-web.git
git push -u origin main
```

Cambia `TU_USUARIO` por tu nombre de usuario de GitHub.

## 3. Si GitHub te pide contraseña y no la acepta

GitHub ya no acepta la contraseña de la cuenta para subir por git.
Necesitas un **Personal Access Token (classic)**:

1. GitHub → tu foto → **Settings → Developer settings →
   Personal access tokens → Tokens (classic) → Generate new token**.
2. Marca el permiso **`repo`**.
3. Copia el token (solo se muestra una vez) y úsalo como contraseña
   cuando `git push` te la pida.

## 4. Subir desde la página web (sin git)

Si no quieres usar comandos:

1. En la página del repositorio vacío, haz clic en
   **“uploading an existing file”** (está en el centro, bajo “Quick setup”).
2. Arrastra **el contenido** de la carpeta del proyecto (no la carpeta
   misma) y haz clic en **Commit changes**.

## 5. Publicar la página (GitHub Pages)

1. En el repositorio: **Settings → Pages**.
2. En **Build and deployment → Source**, elige **GitHub Actions**.
3. Haz un `push` a la rama `main` (o sube un cambio desde la web).
4. Espera un minuto en la pestaña **Actions** y tu página estará en:
   `https://TU_USUARIO.github.io/bobina-tesla-web/`

## 6. Para actualizar el proyecto después

```bash
git add .
git commit -m "Describe aquí lo que cambiaste"
git push
```

Cada `push` a `main` vuelve a publicar la página automáticamente.
