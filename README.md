# La Cité Descartes vu du ciel

Une carte pour suivre, de 1953 à aujourd'hui, la naissance de la Cité Descartes, à Champs-sur-Marne et Noisy-le-Grand, où se trouve le campus de l'Université Gustave Eiffel : une ferme au milieu des champs, puis le RER, l'ESIEE, l'université, les grandes écoles et les laboratoires.

- **Sept mosaïques** de photographies aériennes de l'IGN (1953, 1969, 1980, 1985, 1987 en couleur, 1994, 1999), assemblées et calées pour ce projet ;
- les **orthophotos récentes** de l'IGN (2003, 2008, 2014, 2018, 2021, vue actuelle) affichées en direct ;
- trois modes de comparaison : rideau, transparence, image seule ;
- une **visite guidée en 12 étapes**, illustrée d'un cliché vertical de 1923 et d'une vue oblique de 1929 et commentée par une voix off (ElevenLabs, voix « Claire Estelle », modèle Eleven v4).

Le périmètre est limité aux îlots situés à moins de 500 m de l'axe qui relie les bâtiments Copernic et Bienvenüe.

Déclinaison d'[Austerlitz vu du ciel](https://github.com/mamatdunet/72avenuepmf).

## Voir le site

Le site est statique. En local :

```bash
python3 -m http.server 8000
```

puis ouvrir `http://localhost:8000/`. Il peut être déposé tel quel sur n'importe quel hébergement de fichiers statiques (`vercel.json` est fourni).

## Contenu

| | |
|---|---|
| `index.html`, `leaflet.js` | la visionneuse |
| `couches.js`, `tiles/` | les sept mosaïques, en tuiles |
| `zone.js` | le périmètre |
| `visite.js`, `audio/`, `docs/` | la visite : textes, repères de la voix, illustrations |
| `DEMARCHE.md` | comment c'est fait, ce qui a raté, ce qui n'est pas vérifié |
| `SOURCES.md` | d'où viennent les images et les faits |
| `fabrication/` | les programmes |

Photographies : IGN, Licence Ouverte Etalab 2.0. Assemblage, récit et programmes : Claude (Anthropic), à la demande de Matthieu.
