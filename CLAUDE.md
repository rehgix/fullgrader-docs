# CLAUDE.md · fullgrader-docs (web fullgrader.app)

## Acceso a GitHub
- No hace falta ningún token ni que Sergi pegue ninguna clave: la conexión se hace con la integración de GitHub de Claude.
- Si falta algún permiso, decirle exactamente dónde concederlo.
- Usuario de GitHub: `rehgix`.
- Los cambios los sube Claude (commit + push a `main`); desde claude.ai, nunca usar el ordenador de Sergi para subir.

## Sobre Sergi
- No sabe programar: explicarle todo en lenguaje llano y hacer el trabajo técnico.
- Commits: solo título, menos de 50 caracteres.

## La web
- GitHub Pages con dominio `fullgrader.app` (no tocar `CNAME`). 17 idiomas: es, ca, gl, eu, en, de, fr, it, pt, nl, pl, sv, da, nb, ja, ko, zh.
- Web PÚBLICA: todo lo que haya en este repositorio lo puede leer cualquiera. Nada privado (notas de negocio, tokens, datos de alumnos).
- Estilos y scripts comunes: `topbar.css/js`, `ds.css` (resto del diseño antiguo, aún en uso), `fg2026.css` (diseño base claro y lila), `ui.css`, `apple.css` (cristal, muelles y tipografía; se carga después de `ui.css`), `ui.js`. Al cambiarlos, subir el `?v=AAAAMMDDx` en todas las páginas que los cargan y avisar a Sergi de que recargue.
- Al diseñar o cambiar algo, seguir la skill `apple-design`.
- Precios de Premium: en `price.js`, copiados a mano de Play Console el 23/10/2026. Si cambian allí, actualizarlo.
- La política de seguridad (CSP) de cada página solo permite scripts propios y el de Cloudflare Insights. Si hace falta otro dominio externo, hay que añadirlo.
- Si se cambia `index.html`, regenerar las copias `ig/`, `x/` y `play/` (index.html + 4 líneas tras `<head>`: comentario, `<base href="/">`, canonical a `/` y `noindex`; sin la línea canonical original).
- Imagen para compartir en redes: `share-hd.jpg` (2400×1260, español) y `share-hd-XX.jpg` en cada idioma. Las 16 portadas por idioma (`/ca/`, `/gl/`, `/eu/`, `/en/`, `/de/`, `/fr/`, `/it/`, `/pt/`, `/nl/`, `/pl/`, `/sv/`, `/da/`, `/nb/`, `/ja/`, `/ko/`, `/zh/`) son copias de `index.html` con su imagen y su idioma fijado (noindex). Si se cambia `index.html`, regenerarlas con `python3 tools/regenerar-idiomas.py`. Enlace a compartir según el idioma del post: `https://fullgrader.app/ca/`, etc.
- No quitar el texto de Google Classroom de la portada (lo exige la verificación de Google).
- Comprobar una vez lo cambiado, en móvil y en ordenador; no repetir pruebas que ya han salido bien.
- Más detalle en el documento del proyecto «web-fullgrader-app.md».
