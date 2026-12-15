#!/bin/bash
# calage d'une mission, cliche par cliche : cal.sh mission pixel_sol "refs du premier calage" spec_st3...
export M=$1 GSD=$2; r=$3; shift 3
python3 appuis_bande.py $r 2>&1 | grep "mediane" | awk '{print $2,$3,$5,$6,$8,$9}' | tr '\n' ';'; echo
python3 st2b.py $r 2>&1 | grep "appuis gardes\|bande\|ecart"
python3 st3.py ba1.pkl ba2.pkl "$@" 2>&1 | grep "tour\|ecart"
python3 -c "
import pickle,os;B=pickle.load(open(os.environ['TRAVAIL']+'/$M/ba2.pkl','rb'));print('appuis par cliche',B['cnt'].tolist())"
python3 radio.py ba2.pkl 2>&1 | tail -1
MINGCP=0 NZ=4 python3 render.py ba2.pkl 2>&1 | tail -1
python3 mkref.py a $TRAVAIL/$M/tiles 4 p${M:1} && python3 mkref.py c p${M:1} onow
