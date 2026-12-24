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
# segundo acto: clientes, muebles nuevos y formas distintas en neón y lujo (elena-oleo.png es el cuadro de la abuela, ya retocado)
mkdir -p capas3;for n in g1 g2 g3 g4 g5 g6;do python3 clientes.py $n;done;python3 retratos3.py elena 40
for g in c n;do python3 hornea3.py $g 22;done;python3 junta3.py;python3 minis3.py;python3 fachada3.py 26
python3 retratos3.py hora 40;python3 retratos3.py dama 40  # dama.webp se guarda como remedios.webp; las capas y miniaturas neón y lujo de mostrador, plantas, sofa, lampara y cartel llevan un 2: p-sofa-neon2-c
for q in "cuenco 960 40" "eje 960 40" "disco 760 26" "todo 300 40";do python3 ruleta.py $q;done;python3 exporta_ruleta.py  # la ruleta
python3 retratos.py;python3 varios.py                                          # recorta y guarda en WebP
