#!/bin/bash
# evalue un calage : ev2.sh mission fichier refs...  (rendu rapide a 50 cm, puis decalage par blocs de 200 m avec chaque reference)
export M=$1; b=$2; shift 2
python3 radio.py $b >/dev/null 2>&1
MINGCP=0 NZ=4 OUT=$TRAVAIL/$M/t_${b%.pkl} python3 render.py $b >/dev/null 2>&1
python3 mkref.py a $TRAVAIL/$M/t_${b%.pkl} 4 e_${M}_${b%.pkl} >/dev/null
for r in "$@"; do echo "$M $b : $(python3 mkref.py c e_${M}_${b%.pkl} $r 2>&1 | grep -v -i warn)"; done
