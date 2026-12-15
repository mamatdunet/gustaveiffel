#!/bin/bash
# rendus definitifs : mission annee calage niveau [couleur]
: "${TRAVAIL:?dossier de travail}"
R="$(cd "$(dirname "$0")/.." && pwd)/tiles"
one(){ export M=$1; python3 radio.py $3 >/dev/null 2>&1; COL=$5 MINGCP=0 NZ=$4 NT=2 OUT=$R/$2 python3 render.py $3 2>&1 | tail -1; }
one m53 1953 ba1.pkl 6 ""
one m69 1969 ba1.pkl 6 ""
one m80 1980 ba1.pkl 5 ""
one m85 1985 ba1.pkl 6 ""
one m87 1987 ba1.pkl 5 1
one m94 1994 ba1.pkl 5 1
one m99 1999 ba1.pkl 5 1
echo FIN
