# Madrid en vivo

Sitio estático responsive. Publicable mediante GitHub Pages seleccionando `/outputs` no es una ruta válida en Pages; mueve o configura un build que publique esta carpeta, o usa Netlify apuntando `outputs` como directorio de publicación.

## Publicación
1. Crear un repositorio público en GitHub y subir este proyecto.
2. Configurar Pages/Netlify para publicar `outputs/` (si es GitHub Pages, usar workflow de Pages o mover los archivos del sitio al directorio raíz).
3. Activar Actions. El refresco ejecuta lunes a las 09:00 hora de Madrid en horario estándar. GitHub cron opera en UTC y no aplica cambios de hora estacional automáticamente; cambiar a 07:00 UTC durante verano o usar un scheduler con zona `Europe/Madrid`.

## Actualización de datos
`events.json` es la fuente de datos. El script filtra a 120 días, deduplica por artista, fecha y sala y genera `calendar.ics`. La búsqueda automatizada no está integrada: cada semana hace falta añadir/verificar nuevos eventos en `events.json` consultando salas, promotores y agendas, y añadir foto del artista con permiso de uso. No se debe etiquetar un artista como novedad personal antes de importar playlists Spotify.
