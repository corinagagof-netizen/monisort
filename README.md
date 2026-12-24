# Monisort

Juego de ordenar fichas, sin anuncios ni compras. Junta 10 iguales en una bandeja y se funden en 2 del número siguiente.

- **Partida continua**: al superar un nivel el tablero sigue igual y cambian las metas. Se empieza con 5 bandejas y se van abriendo por nivel (hasta 10). En cada nivel entra un número más alto y se va el más bajo: del 1 al 10, del 2 al 11... Con las fichas ganadas se puede abrir una bandeja extra, que dura hasta acabar el nivel. Si te quedas sin hueco, vuelves al principio de ese nivel, nunca a cero.
- Fichas especiales que se van estrenando: de oro (nivel 2), helada (3), arcoíris (4), tapada (6) y encadenadas (10). Cada 5 niveles hay uno difícil con premio triple.
- Tres ayudas: deshacer, ordenar y martillo (vacía una bandeja). Se ganan subiendo de nivel.
- Al perder se ve cuánto faltaba y se elige cómo seguir: usar o comprar una ayuda (cada una dice cuánto sitio libera), repetir el nivel o llamar a Luka, que hace hueco gratis una vez al día.
- Tienda: ayudas, cuatro juegos de fichas (Caramelo, Mármol, Neón e Imperial) y tres mesas (Tokio, Alaska y Dubái). Se paga solo con fichas ganadas jugando.
- **Casino (modo historia)**: Corina hereda el casino de su abuela Elena y lo levanta con su perro Luka. Cada mueble pide tres cosas: fama (se gana fundiendo montones en la partida), un encargo de Mayoral, el crupier (un puzle con los repartos contados), y fichas para pagarlo. Cada uno tiene tres estilos con formas distintas. La primera sala, «La entrada», tiene 12 muebles, 15 pasos y tres duelos contra Natalia, cada vez más difíciles: en el segundo su gato Duque se sienta en tus bandejas y en el tercero, además, te hiela fichas. Según avanza se llena de clientes.
- Menú de inicio, ruleta con bolas (un giro gratis al día y otro cada 3 niveles; si se acumulan, hasta 5 bolas de una vez) y tres misiones que cambian cada día.
- Mesa nueva cada 15 niveles: el tablero se vacía y se sigue con fichas más altas.
- Música de salón suave de fondo (se quita en Ajustes).
- Mesa y fichas en 3D con WebGL, sin librerías (sin 3D en el móvil, se dibuja en plano). Las fichas quietas se guardan en una imagen y solo se redibuja lo que se mueve; si aun así va justo, baja la resolución sola.
- Seis salones de casino que cambian cada 5 niveles y tres sonidos de ficha, generados en el propio juego.
- Con cada fusión se ganan fichas para comprar ayudas cuando se acaban. No hay compras con dinero.
- Aparte, 300 puzles con estrellas y un reto diario. Un solucionador ha ganado cada puzle sin usar ayudas.

## Archivos

- `index.html`: el juego completo, en un solo archivo (los dibujos del casino van aparte).
- `historia/`: los dibujos del casino. La sala se compone por capas; su posición está en `CAPAS`, dentro de `index.html`. Si se cambia un dibujo, hay que subir el número de `ARTE` en `sw.js`.
- `tools/arte/`: los modelos 3D de los personajes y la sala, hechos con código (Blender como módulo de Python). `todo.sh` los genera todos.
- `tools/encargos.js`: busca encargos con la dificultad que se pida; `node tools/encargos.js probar` comprueba que los que lleva el juego se ganan sin ayudas.
- `sw.js` y `manifest.webmanifest`: para instalarlo y jugar sin conexión. Hay que servirlo por HTTPS.
- `tools/core.js`: las reglas. Tras cambiarlas, `node tools/construir.js` las mete en `index.html`.
- `tools/generar.sh`: vuelve a crear los niveles y los verifica (unos 15 segundos).
- `tools/partida.js`: simula la partida continua para medir su dificultad.
- `tools/probar.js`: comprueba que todos los niveles de `index.html` se pueden ganar.

Para probarlo en local: `python3 -m http.server`

## Créditos

- Iconos: [Fluent Emoji](https://github.com/microsoft/fluentui-emoji), © Microsoft Corporation, licencia MIT (texto en `LICENCIA-ICONOS.txt`). La ruleta y la flecha son propias.
- Letras: Alfa Slab One (nombre del juego), Passion One y Barlow Condensed, de Google Fonts, licencia OFL.
