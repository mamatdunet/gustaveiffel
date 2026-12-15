#!/bin/bash
# une mosaique calee devient reference (0,5 m, emprise elargie a 500 m autour de la zone) : mref.sh mission calage nom
export M=$1
python3 radio.py $2 >/dev/null 2>&1
BUF=500 MINGCP=0 NZ=4 OUT=$TRAVAIL/$M/r_${2%.pkl} python3 render.py $2 >/dev/null 2>&1
python3 mkref.py a $TRAVAIL/$M/r_${2%.pkl} 4 $3 && echo "reference $3 faite"
