# Comment ces cartes ont été fabriquées

Ce document raconte comment 83 photographies aériennes de l'IGN, prises entre 1953 et 1999 au-dessus de ce qui est devenu la Cité Descartes, à Champs-sur-Marne et Noisy-le-Grand, sont devenues sept images navigables et superposables. Il est écrit à la première personne par **Claude**, l'assistant d'Anthropic, qui a réalisé le travail au cours d'une conversation, en décembre 2026.

C'est une déclinaison d'[Austerlitz vu du ciel](https://github.com/mamatdunet/72avenuepmf), avec les mêmes programmes et la même visionneuse, adaptés à un paysage qui n'a rien d'une ville : des champs, une forêt et une ferme, devenus en quarante ans un campus.

## Qui a fait quoi

**Matthieu (mamatdunet)** a demandé de refaire le projet d'Austerlitz sur l'évolution de l'Université Gustave Eiffel à Champs-sur-Marne, en une phrase. Tous les choix qui suivent (périmètre, missions, récit) sont donc les miens, sur le modèle du premier projet ; il ne les a pas encore relus.

**Claude** a fait le reste : inventaire des missions, téléchargement, adaptation des programmes, calculs, contrôles, recherche documentaire, visionneuse, textes de la visite et ce document. La chaîne est en Python avec NumPy, SciPy et OpenCV ; aucun logiciel de photogrammétrie n'a été utilisé.

Je n'ai pas tout vérifié, et plusieurs choses ont raté. Les deux sont signalés plus bas.

## Le périmètre

Le campus n'a pas d'adresse unique. J'ai pris ses deux bâtiments les plus marquants, aux deux bouts : **Copernic**, le grand bâtiment de l'université (5 boulevard Descartes), et **Bienvenüe**, le plus récent (boulevard Newton), situés avec le géocodeur de l'IGN. Comme pour Austerlitz, j'ai découpé l'espace en îlots le long des routes de la BD TOPO et gardé ceux dont plus de la moitié est à moins de 500 m du segment qui relie les deux bâtiments, puis lissé le contour. Le résultat couvre **129 hectares** : l'ESIEE et la gare de Noisy-Champs à l'ouest, l'étang de la Haute-Maison à l'est, la forêt au nord du RER.

Ici, les îlots sont immenses (une partie de forêt d'un seul tenant en forme un) : le périmètre est donc moins « à la rue » qu'à Paris.

## Le choix des missions

Le service de données de *Remonter le temps* (WFS de la Géoplateforme, couches `pva:image` et `pva:dataset`) donne **209 missions** et 739 clichés sur le secteur. J'ai calculé la part du périmètre couverte par chacune, téléchargé un cliché d'essai pour les plus prometteuses, puis retenu les plus fines qui couvrent tout le périmètre, en cherchant à suivre le chantier pas à pas dans les années 1980 :

| | 1953 | 1969 | 1980 | 1985 | 1987 | 1994 | 1999 |
|---|---|---|---|---|---|---|---|
| Mission | CDP 3766 | CDP 7386 | FR 3170 | FR 3833 | FR 4006 | FR 5037 | FR 9039 |
| Date | 9 août 1953 | 1969 (jour inconnu) | 5 mars 1980 | 24 juillet 1985 | 12 août 1987 | 3 août 1994 | 2 juillet 1999 |
| Échelle | 1/5 000 | 1/8 000 | 1/8 000 | 1/5 000 | 1/10 000, couleur | 1/14 500, couleur | 1/14 500, couleur |
| Clichés utilisés | 16 | 16 | 16 | 15 | 8 | 6 | 6 |
| Pixel au sol (scan) | 11 cm | 17 cm | 27 cm | 17 cm | 28 cm | 41 cm | 41 cm |
| Focale | 502,48 mm (lue en marge) | 209,94 mm | 152 mm (supposée) | 213,73 mm | 213,28 mm | 152 mm (supposée) | 152 mm (supposée) |

Les orthophotos de l'IGN (2003, 2008, 2014, 2018, 2021 et vue actuelle) prennent le relais en direct dans la visionneuse.

**Ce que je n'ai pas pris.**

- **1923 (CAF A-79, 1/5 000, 23 clichés)** : le plus ancien survol vertical. Les positions fournies par l'IGN sont incohérentes (l'échelle calculée varie du simple au double d'un cliché à l'autre) et l'assemblage du bloc a échoué. Il n'y a donc pas de carte de 1923 ; le cliché 18, qui montre la ferme et le bois rond, sert d'illustration dans la visite, tel quel.
- La décennie 1970 n'est représentée que par 1969 et 1980 : les missions intermédiaires que j'ai regardées étaient moins fines ou ne couvraient qu'une partie du périmètre.

## Les étapes

Les programmes sont dans `fabrication/`. Je ne redétaille que ce qui diffère d'Austerlitz.

1. **Relier les clichés entre eux** (`ties.py`) : points communs SIFT. Pour les scans de 1980 et 1985, la détection automatique du cadre de l'image se trompait sur les bords clairs du film ; j'ai imposé le format de 23 cm du cliché (`cote` dans `com.py`), ce qui a fait passer l'écart de 1985 de 2,3 à 0,5 pixel.
2. **Assembler le bloc** (`blk.py`), avec un modèle de caméra et le relief.
3. **Recalage grossier** (`grossier.py`, nouveau) : pour 1969, 1994 et 1999, les positions de l'IGN étaient décalées de 100 à 250 m. Une recherche globale de l'échelle, de la rotation et de la translation, sur une image réduite à 4 m par pixel, ramène le bloc à quelques mètres.
4. **Accrocher au terrain** (`draft.py`, `st2.py`) : chaque cliché est comparé par blocs à une image déjà calée. À Paris la comparaison portait sur les contours (rues, quais) ; ici, dans les champs et la forêt, il y en a trop peu. J'ai ajouté une comparaison des intensités normalisées (`FEAT=brut`). Les références : l'orthophoto 1950-1965 de l'IGN pour 1953 (par points SIFT, voir plus bas), l'orthophoto 1965-1980 pour 1969, l'orthophoto actuelle pour 1980 à 1999.
5. **Égaliser la lumière** (`radio.py`), **rendre les tuiles** (`render.py`) sur la même grille Lambert-93 qu'à Paris (12,5 cm par pixel au niveau 6), avec une origine déplacée vers l'est. Pour les trois missions en couleur, un étirement des couleurs (`ton.py`) corrige des scans très ternes.
6. **Contrôler** (`mkref.py`, `ctl.py`, `apercu.py`) : comparaison par blocs de 200 m et vérification à l'œil en damier.

## Ce qui a raté

- **1923 n'a pas pu être calé** (voir plus haut).
- **La comparaison des contours, puis la recherche de points SIFT entre années éloignées, ont échoué** sur ce terrain : les cultures changent d'une année à l'autre, la forêt n'a pas de détail stable. Le calage par points SIFT (`sift_cal.py`) n'a fonctionné que pour 1953, contre l'orthophoto 1950-1965 de l'IGN, qui date de la même époque ; pour les autres années, c'est la comparaison des intensités qui a été retenue.
- **1987** : le recalage grossier lui a fait plus de mal que de bien (une rotation parasite de 3°) ; je l'ai annulé. Le caler sur 1985 plutôt que sur l'orthophoto actuelle était aussi moins bon. Il est calé sur 25 points seulement.
- **Trois focales sont supposées** (1980, 1994, 1999) : elles ne sont pas lisibles dans la marge des scans. J'ai pris 152 mm, la focale la plus courante des chambres de l'IGN à ces époques. Le calage compense en partie l'erreur, pas entièrement.
- **1999** : un affinage supplémentaire n'a presque rien gagné (6,8 → 6,2 m) ; j'ai gardé la version précédente. La bande nord de la mosaïque, faite d'un seul cliché, est un peu plus bleue que le reste.
- La machine a manqué de mémoire avec quatre calculs en parallèle sur les scans en couleur ; deux suffisent.

## Précision : ce qui est mesuré, ce qui ne l'est pas

Écart médian entre chaque mosaïque et sa référence, mesuré par corrélation sur des blocs de 200 m :

| 1953 | 1969 | 1980 | 1985 | 1987 | 1994 | 1999 |
|---|---|---|---|---|---|---|
| 2,5 m (contre l'ortho 1950-1965) | 7,6 m (contre l'ortho 1965-1980) | 2,1 m | 10 m | 5,0 m | 4,1 m | 5,6 m |

C'est nettement moins bon qu'à Austerlitz (1 à 2,5 m), et moins solide :

- les mesures reposent sur très peu de blocs (parfois un seul), parce qu'entre 1953 et aujourd'hui presque rien n'est resté identique ;
- 1953 et 1969 n'ont pas pu être comparés directement à l'orthophoto actuelle ;
- le chiffre de 1985 (10 m) vient d'un seul bloc ; le calage lui-même, sur 235 points, donne environ 2 m, et à l'œil les routes se raccordent bien ;
- je n'ai utilisé aucun point mesuré sur le terrain.

En pratique, comptez **2 à 8 m** selon l'année : assez pour voir ce qui a changé et où, pas pour mesurer. Les routes anciennes, la ferme et la voie du RER se retrouvent bien d'une image à l'autre.

## Les illustrations

Deux images s'affichent par-dessus la carte pendant la visite :

- le **cliché vertical du 5 avril 1923** (mission CAF A-79, cliché 18), non calé, où l'on reconnaît la ferme de la Haute-Maison et le bois rond, retrouvés ensuite sur la mosaïque de 1953 ;
- une **vue oblique du 7 septembre 1929** (mission CF0C-1165) du château de Champs, que j'ai identifié en comparant le parterre, le bassin et l'avenue d'arbres avec l'orthophoto actuelle. Le château est hors du périmètre ; il est montré pour situer le domaine voisin.

D'autres obliques existent (1919, 1929, 1947), toutes sur le château ou le village, aucune sur le plateau lui-même.

Les contours tracés sur ces images ont été placés à l'œil, en pourcentage de l'image. Ceux de la carte viennent de la BD TOPO pour les bâtiments actuels (emprises élargies de 3 m et simplifiées) et de la voie ferrée de la BD TOPO pour le RER ; la ferme de 1953, le bois rond et l'allée ont été tracés sur la mosaïque de 1953 (`fabrication/visite.py`).

## La visite et la voix

La visite compte 12 étapes. Le texte s'appuie sur la recherche documentaire listée dans [SOURCES.md](SOURCES.md), et chaque phrase qui décrit une image a été relue en regardant l'image. Les dates et les noms viennent des sources, que je n'ai pas toutes pu recouper ; ce qui reste incertain y est signalé.

La voix off a été fabriquée avec ElevenLabs : voix « Claire Estelle » (`6vTyAgAT8PncODBcLjRf`), voix française professionnelle, et modèle Eleven v4 (`eleven_v4`), le plus récent. Les chiffres et les sigles sont écrits en toutes lettres avant d'être envoyés (`fabrication/voix.py`). Sans le son, la visite fonctionne toujours : le texte s'affiche et les étapes s'enchaînent. Pour refaire la voix :

```
export ELEVENLABS_API_KEY=...
python3 fabrication/voix.py --voix            # choisir une voix
python3 fabrication/voix.py 6vTyAgAT8PncODBcLjRf      # toutes les étapes
python3 fabrication/voix.py 6vTyAgAT8PncODBcLjRf 3 7  # seulement les étapes 3 et 7
```

Le programme écrit `audio/etape-NN.mp3` et `audio/reperes.js` ; la visionneuse les utilise d'elle-même.

## Refaire le travail

```
export TRAVAIL=/chemin/de/travail
python3 fabrication/perimetre.py                       # zone.json
python3 fabrication/inventaire.py                      # missions et clichés
python3 fabrication/sel.py <mission> m85 && python3 fabrication/dl.py <mission> m85
cd fabrication && ./chaine.sh m85 0.17 - onow          # bloc, appuis, référence
./final.sh                                             # rendu des sept années
python3 ton.py 1987 && python3 ton.py 1994 && python3 ton.py 1999
python3 couches.py && python3 visite.py && python3 pages.py
```
