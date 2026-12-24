#!/bin/bash
# Genera los dibujos del casino desde cero (unas dos horas en 4 núcleos): bash todo.sh
# Necesita: pip install bpy scikit-image scipy pillow. El resultado queda en ./arte/ y se copia a historia/
cd "$(dirname "$0")" && mkdir -p capas arte
for n in chica rival abuelo;do python3 chica.py $n;done                      # Corina, Natalia y Mayoral
for n in feliz preocupada;do python3 chica.py $n;python3 ojos.py $n;done      # gestos de Corina
for n in enfado natalia-enfado mayoral-feliz;do python3 gestos.py $n;done
python3 luka.py canela;python3 gato.py;python3 persona.py                      # Luka, Duque y Corina de cuerpo entero
for g in c n r l;do python3 hornea.py $g 22;python3 junta.py;done             # capas de la sala con cada luz
python3 fachada2.py nada fach-0 28;python3 fachada2.py entrada fach-1 28;python3 ficha.py;python3 minis.py
for q in "cuenco 960 40" "eje 960 40" "disco 760 26" "todo 300 40";do python3 ruleta.py $q;done;python3 exporta_ruleta.py  # la ruleta
python3 retratos.py;python3 varios.py                                          # recorta y guarda en WebP
