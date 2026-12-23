# Portfolio · Marcos Pascual Soler

Portfolio independiente en Streamlit. No modifica tus aplicaciones existentes: las enlaza desde una página común.

Puedes abrir `vista_previa.html` con un navegador para visualizar el diseño inicial sin instalar Python. Es una copia estática: al cambiar el JSON, los cambios se reflejan en la app Streamlit, no en la vista previa.

## 1. Personaliza el contenido
Abre `portfolio.json` con un editor de texto (VS Code, por ejemplo).

- Sustituye `REEMPLAZAR_URL_URBANMARKET`, `REEMPLAZAR_URL_STEVENS` y `REEMPLAZAR_URL_MONTY_HALL` por las URL HTTPS reales de tus apps.
- Sustituye `REEMPLAZAR_URL_GITHUB` y `REEMPLAZAR_URL_LINKEDIN` por tus perfiles reales, o conserva esos marcadores si no deseas mostrar enlaces sociales.
- Revisa y adapta las descripciones y etiquetas de los proyectos; se redactaron como propuestas, no como una auditoría de las aplicaciones.
- Tu logotipo original ya está incluido en `assets/Logo_M.webp` y configurado en `portfolio.json`: aparece en la cabecera, la portada, Sobre mí y la pestaña del navegador. Si cambias de logo, actualiza ese campo.
- Para añadir capturas reales, guárdalas en `assets/` y cambia sus marcadores, por ejemplo `assets/urbanmarket.png`. Si no añades capturas, verás ilustraciones CSS originales.
- No cambies las comillas ni las comas de JSON.

Los botones de proyecto aparecerán automáticamente al añadir una URL HTTPS válida. Los enlaces a redes solo se muestran si están configurados. Los visuales de ejemplo son conceptuales, no gráficos con datos reales.

## 2. Ejecuta en tu ordenador (opcional)
Abre una terminal en la carpeta que contiene `app.py`. Se recomienda Python 3.12.

```bash
python -m venv .venv
```

Activa el entorno:
- Windows PowerShell: ` .venv\Scripts\Activate.ps1 `
- macOS/Linux: `source .venv/bin/activate`

Después:
```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Se abrirá la app en el navegador (normalmente http://localhost:8501).

## 3. Sube el proyecto a GitHub
1. Descomprime el ZIP en una carpeta.
2. En https://github.com/new, crea un repositorio nuevo, por ejemplo `portfolio-marcos`. Un repositorio público facilita el despliegue; no incluyas datos privados ni secretos.
3. En el repositorio, selecciona **Add file → Upload files** (o el enlace de subida si acabas de crearlo).
4. Sube el contenido de la carpeta descomprimida, de modo que `app.py`, `requirements.txt`, `portfolio.json`, `assets/` y `.streamlit/` estén en la raíz.
5. Comprueba especialmente que se ha subido `.streamlit/config.toml`: la carpeta comienza con un punto y algunos sistemas la ocultan. Si falta, crea el archivo desde GitHub con **Add file → Create new file** e indica el nombre completo `.streamlit/config.toml`; copia su contenido desde el ZIP.
6. Guarda los cambios con **Commit changes**.

Estructura esperada:
```
portfolio-marcos/
├── app.py
├── portfolio.json
├── requirements.txt
├── README.md
├── vista_previa.html
├── .gitignore
├── .streamlit/
│   └── config.toml
└── assets/
    ├── Logo_M.webp
    ├── styles.css
    └── LEEME.txt
```

## 4. Publica en Streamlit Community Cloud
1. Abre https://share.streamlit.io/ e inicia sesión con una cuenta conectada a GitHub.
2. Selecciona **Create app**, y elige la opción para desplegar una aplicación que ya tienes.
3. Rellena:
   - **Repository:** TU_USUARIO_GITHUB/portfolio-marcos
   - **Branch:** main (o la rama real de tu repositorio).
   - **Main file path:** app.py
   - **App URL:** por ejemplo `marcos-pascual-portfolio`, si está disponible.
4. Si necesitas seleccionar la versión de Python en las opciones avanzadas, utiliza Python 3.12.
5. Pulsa **Deploy** y espera a que se instalen las dependencias.
6. Abre la URL asignada y comprueba los enlaces de cada tarjeta.

Después podrás editar los archivos directamente en GitHub. Streamlit Community Cloud sincroniza las actualizaciones del repositorio. Revisa los logs si el despliegue falla.

Documentación oficial:
- https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy
- https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/file-organization
- https://docs.streamlit.io/develop/api-reference/text/st.html

## 5. Cambia la estética
- Colores base de Streamlit: `.streamlit/config.toml`.
- Colores, tipografía, espaciado, tarjetas, ilustraciones y animaciones: `assets/styles.css`.
- Textos, proyectos, imágenes y enlaces: `portfolio.json`.

El diseño se adapta a móviles, tablets y escritorio; respeta la preferencia del usuario de reducir movimiento y no depende de JavaScript. No requiere claves de API ni servicios de terceros.

Puedes añadir proyectos copiando uno de los objetos de la lista `proyectos` en el JSON y asignándole un identificador nuevo. Si no añades una imagen, se mostrará una ilustración genérica para ese proyecto.

Nota: Streamlit puede mostrar elementos propios de su interfaz o del alojamiento. Las reglas CSS aplicadas a sus contenedores podrían requerir ajustes si cambian esos elementos en futuras versiones.
