#!/bin/bash
# chaine de calage d'une mission de campagne : chaine.sh mission pixel_sol reference_grossier reference_fine
# bloc -> recalage grossier -> correlation locale (intensites) -> compensation avec appuis (st2) -> reference p<annee>
export M=$1 GSD=$2
python3 ties.py 2>&1 | grep "paires gardees"
python3 blk.py 2>&1 | grep "ecart aux\|etape 3"
rm -f $TRAVAIL/$M/ba0_ign.pkl
[ "$3" != "-" ] && python3 grossier.py $3 2>&1 | grep similitude
FEAT=${FEAT-brut} SR=${SR:-60} TT=130 PAS=80 python3 draft.py $4 2>&1 | grep blocs
python3 st2.py ${5:-$4} 2>&1 | grep "gardes\|appuis px\|focale"
./mref.sh $M ba1.pkl p${M:1}
