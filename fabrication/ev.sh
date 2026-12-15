#!/bin/bash
# compare les calages ba1 (appuis seuls) et ba2 (apres affinage) d'une mission : ev.sh mission pixel_sol
export M=$1 GSD=$2
for b in ba1 ba2; do
python3 radio.py $b.pkl >/dev/null 2>&1
MINGCP=0 NZ=4 OUT=$TRAVAIL/$M/t_$b python3 render.py $b.pkl >/dev/null 2>&1
python3 mkref.py a $TRAVAIL/$M/t_$b 4 e_$b >/dev/null && echo $M $b $(python3 mkref.py c e_$b onow)
done
