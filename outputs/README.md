# Madrid en vivo

Sitio estático responsive.

## Publicación en GitHub Pages

La web se publica mediante el workflow `.github/workflows/pages.yml`, que carga la carpeta `outputs/` como artefacto de Pages.

1. En GitHub, abre **Settings → Pages** y elige **GitHub Actions** como *Build and deployment source*. No selecciones `/outputs` como carpeta de rama.
2. En **Actions**, ejecuta **Publicar web** desde la rama `main` (o espera al siguiente cambio en `outputs/`).
3. La URL del sitio será `https://flk9273.github.io/Conciertos-Madrid/`.

## Actualización de datos

`outputs/events.json` es la fuente de datos. El script `scripts/refresh.py` filtra los conciertos a 120 días, deduplica por artista, fecha y sala y genera `outputs/calendar.ics`. La búsqueda automatizada de nuevos conciertos en las webs y redes no está integrada: cada semana hace falta verificar y añadir las nuevas fechas a `events.json`.
