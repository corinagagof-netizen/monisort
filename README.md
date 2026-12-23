# Monisort

Juego de ordenar monedas, sin anuncios ni compras. Junta 10 iguales en una bandeja y se funden en 2 del número siguiente.

- 300 niveles en 10 mundos (después sigue con variantes), reto diario y modo infinito.
- Clientes que piden colores, monedas arcoíris (3 fusiones sin repartir regalan una), monedas tapadas, bandejas cerradas y heladas.
- Cada nivel lo ha ganado un solucionador sin usar ayudas, y dentro de los repartos que piden las 3 estrellas.

## Archivos

- `index.html`: el juego completo, en un solo archivo.
- `sw.js` y `manifest.webmanifest`: para instalarlo y jugar sin conexión. Hay que servirlo por HTTPS.
- `tools/core.js`: las reglas. Tras cambiarlas, `node tools/construir.js` las mete en `index.html`.
- `tools/generar.sh`: vuelve a crear los niveles y los verifica (unos 15 segundos).
- `tools/probar.js`: comprueba que todos los niveles de `index.html` se pueden ganar.

Para probarlo en local: `python3 -m http.server`
