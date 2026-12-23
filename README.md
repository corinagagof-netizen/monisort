# Monisort

Juego de ordenar monedas, sin anuncios. Junta 10 iguales en una bandeja y se funden en 2 del número siguiente.

- `index.html`: el juego completo. Las reglas están en `<script id="core">`, separadas del dibujo.
- `sw.js` y `manifest.webmanifest`: para instalarlo y jugar sin conexión. Hay que servirlo por HTTPS.
- Para probarlo en local: `python3 -m http.server`
