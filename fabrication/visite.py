# écrit visite.js : les étapes de la visite guidée, avec les contours tirés de la BD TOPO (donnees/batiments.json)
# et ceux, dessinés à la main sur la mosaïque de 1953, de ce qui a disparu (ferme, bois rond, allée).
import json,os,math
from shapely.geometry import LineString
D=os.path.dirname(os.path.abspath(__file__))
B=json.load(open(os.path.join(D,'donnees','batiments.json')))
def cercle(x,y,r,n=28): return [[round(x+r*math.cos(2*math.pi*k/n),1),round(y+r*math.sin(2*math.pi*k/n),1)] for k in range(n)]
def ruban(pts,l): return [[round(x,1),round(y,1)] for x,y in LineString(pts).buffer(l,cap_style=2).simplify(1).exterior.coords[:-1]]
# lus sur la mosaïque de 1953 (grille Lambert-93 tous les 100 m)
FERME=[[669917,6859993],[669925,6860055],[670030,6860038],[670022,6859965]]
BOIS=cercle(669557,6859870,82)
ALLEE=ruban([(669955,6860200),(669730,6859710)],9)
def z(nom,geo,de=None,a=None,etq=None):
    r=[nom,geo,de,a]
    if etq: r.append(etq)
    while r and r[-1] is None: r.pop()
    return r

V=[]
def etape(t,x,y,zm,a,b,txt,img,zone=(),ill=None,lien=None):
    assert len(img)==len(txt),t
    e=dict(t=t,x=x,y=y,z=zm,a=a,b=b,img=img)
    if zone: e['zone']=list(zone)
    if ill: e['ill']=ill
    if lien: e['lien']=lien
    e['txt']=txt; V.append(e)

etape("Un campus dans les champs",669800,6860100,2.4,'1953','auj',[
 "À Champs-sur-Marne, à la limite de Noisy-le-Grand, la Cité Descartes réunit aujourd'hui l'Université Gustave Eiffel, plusieurs grandes écoles et des laboratoires de recherche.",
 "Deux bâtiments en marquent les extrémités : Copernic, le long bâtiment de l'université, et Bienvenüe, le plus récent, au bord des voies du RER.",
 "Il y a soixante-dix ans, il n'y avait là que des champs, des bois et une ferme.",
 "On a assemblé ici sept survols de l'IGN, de 1953 à 1999, en les limitant aux îlots situés à moins de cinq cents mètres de l'axe qui va de Copernic à Bienvenüe.",
 "Les orthophotos récentes de l'IGN prennent le relais à partir de 2003, jusqu'à la vue d'aujourd'hui."],
 ['auj','auj','1953','1953','auj'],
 zone=[z('Copernic',B['copernic'],1),z('Bienvenüe',B['bienvenue'],1)])

etape("1923, la ferme et le bois rond",669800,6860000,3.0,'1953','1953',[
 "La plus ancienne photographie verticale du lieu conservée par l'IGN date du 5 avril 1923.",
 "En haut à droite, une grande cour fermée de bâtiments : c'est la ferme de la Haute-Maison.",
 "Au centre, un bois parfaitement rond, traversé par un chemin, et deux allées rectilignes au milieu des labours.",
 "Ce cliché n'a pas pu être calé sur la carte : il est montré tel quel, mais on retrouve ses formes sur la mosaïque de 1953."],
 ['1953','1953','1953','1953'],
 zone=[z('Ferme de la Haute-Maison',FERME,3),z('Bois rond',BOIS,3)],
 ill=[["docs/vertical-1923-haute-maison.jpg","5 avril 1923, photographie verticale : la ferme de la Haute-Maison en haut à droite, le bois rond au centre. IGN, mission CAF A-79, cliché 18.",0,2,
   [["Ferme de la Haute-Maison",1,0.1,[75.5,8,88.5,8,88,21.5,75.5,20],[82,4]],
    ["Bois rond",2,0.15,[37.5,28,44,29.5,46,38,45.5,47,40,53,34,52.5,29.5,46,28.5,38,31,31],[37.5,25]]]]])

etape("Le château voisin",669800,6860000,2.6,'1953','1953',[
 "À un kilomètre au nord-est, de l'autre côté de la forêt, se trouve le château de Champs.",
 "Il a été bâti au tout début du dix-huitième siècle pour un financier, Paul Poisson de Bourvallais.",
 "En 1895, la famille Cahen d'Anvers l'achète et restaure ses jardins ; elle le donne à l'État en 1935.",
 "Le château est en dehors du périmètre de nos cartes, mais cette vue oblique de 1929 montre le parterre et le domaine dont dépendaient en partie les terres alentour."],
 ['1953','1953','1953','1953'],
 ill=[["docs/oblique-1929-chateau.jpg","7 septembre 1929, vue oblique : le château de Champs, son parterre de broderie et le village. IGN, mission CF0C-1165, cliché 2.",0,3,
   [["Château de Champs",0,0.3,[44.5,27,57,27,57,37.5,44.5,37.5],[50.5,23.5]],
    ["Parterre de broderie",1,0.6,[45.5,13.5,66.5,13.5,66,26.5,46,26.5],[56,10]]]]],
 lien=["Le château de Champs-sur-Marne (Centre des monuments nationaux)","https://www.chateau-champs-sur-marne.fr/"])

etape("1953 : la Haute-Maison",669780,6859960,3.4,'1953','auj',[
 "Le 9 août 1953, l'IGN survole le plateau à basse altitude : chaque cliché couvre à peine un kilomètre de côté.",
 "La ferme de la Haute-Maison est une ferme seigneuriale du dix-septième siècle, entourée de fossés : sur la paroisse de Champs, mais dans la seigneurie de Noisy-le-Grand.",
 "Une allée d'arbres y mène depuis le sud, et le bois rond est toujours là, à l'ouest.",
 "Aujourd'hui, la ferme existe encore, au milieu du campus : c'est devenu la Maison des étudiants.",
 "Le bois rond, lui, a disparu."],
 ['1953','1953','1953','auj','auj'],
 zone=[z('Ferme de la Haute-Maison',FERME,1),z('Allée',ALLEE,2,2),z('Bois rond',BOIS,2)])

etape("1969 : la ville nouvelle sur le papier",669800,6860100,2.5,'1969','1953',[
 "Seize ans plus tard, en 1969, le paysage n'a presque pas changé : la forêt au nord, les champs au sud, la ferme au milieu.",
 "Pourtant, depuis le schéma directeur de 1965, la région parisienne prévoit ici une ville nouvelle, à l'est de Paris : Marne-la-Vallée.",
 "Son établissement public d'aménagement, l'EPAMARNE, sera créé en 1972 ; il rachètera la ferme de la Haute-Maison en 1975.",
 "Sur cette mosaïque, l'ouest est un peu moins bien calé que le reste : quelques mètres d'écart avec les autres années."],
 ['1969','1953','1969','1969'],
 zone=[z('Ferme de la Haute-Maison',FERME,0,2)])

etape("1980 : le RER traverse la forêt",669800,6860250,2.6,'1980','1969',[
 "Le 5 mars 1980, une tranchée nette coupe la forêt d'ouest en est : la ligne A du RER, prolongée vers Torcy.",
 "La gare de Noisy-Champs, à l'extrémité ouest, ouvrira le 19 décembre 1980.",
 "Au sud-ouest, les premiers lotissements de pavillons sont apparus le long de la nouvelle route.",
 "Au centre, la ferme et ses champs attendent encore."],
 ['1980','1980','1980','1980'],
 zone=[z('RER A',B['rer'],0,1,[669900,6860470]),z('Ferme de la Haute-Maison',FERME,3)])

etape("1985 : les premiers chantiers",669600,6860050,3.0,'1985','1980',[
 "En 1983, l'État et l'EPAMARNE décident de faire de ce plateau un pôle d'enseignement et de recherche : la Cité Descartes.",
 "Le 24 juillet 1985, les chantiers sont ouverts : des voies, des ronds-points, et deux grands terrassements.",
 "À l'ouest, celui de l'ESIEE, l'école d'ingénieurs de la chambre de commerce de Paris : ses travaux commencent officiellement une semaine plus tard, le 1er août.",
 "Au centre, celui d'un long bâtiment, qui deviendra Copernic."],
 ['1980','1985','1985','1985'],
 zone=[z('ESIEE',B['esiee'],2),z('Copernic',B['copernic'],3)])

etape("1987 : l'ESIEE de Dominique Perrault",669550,6860050,3.4,'1987','1985',[
 "En août 1987, deux ans plus tard, l'école est debout : un très long bâtiment courbe, adossé à une série d'ailes en peigne.",
 "Elle est l'œuvre de l'architecte Dominique Perrault, lauréat du concours en 1983, et sera inaugurée le 25 novembre 1987.",
 "L'ESIEE quitte alors ses locaux de la rue Falguière, à Paris.",
 "À côté, la longue barre de Copernic est achevée elle aussi : d'après une brochure d'architecture, c'était d'abord un centre de formation de l'entreprise Bull, dessiné par Bertrand Bonnier."],
 ['1987','1987','1985','1987'],
 zone=[z('ESIEE',B['esiee'],0),z('Copernic',B['copernic'],3)])

etape("1994 : l'université arrive",669800,6860100,2.8,'1994','1987',[
 "En 1991, l'État crée l'Université de Marne-la-Vallée, l'une des universités nouvelles du plan Université 2000.",
 "Le 3 août 1994, le campus a pris forme : de nouvelles rues, de nouveaux bâtiments au nord-ouest, et la longue barre de Copernic, qui accueille aujourd'hui l'université.",
 "Au nord, un vaste chantier est ouvert le long des voies du RER : celui de la future École des ponts.",
 "La ferme de la Haute-Maison, rachetée par l'EPAMARNE, est cédée à l'université et deviendra la Maison des étudiants."],
 ['1994','1994','1994','1994'],
 zone=[z('Copernic',B['copernic'],1,1),z('Chantier',B['carnot'],2,2),z('Ferme de la Haute-Maison',B['hautemaison'],3)])

etape("1999 : les grandes écoles s'installent",669850,6860150,3.0,'1999','1994',[
 "Le 2 juillet 1999, le bâtiment Carnot est achevé, avec ses ailes en peigne : il a été dessiné par l'agence Chaix et Morel.",
 "L'École nationale des ponts et chaussées s'y installe en 1997, avec l'École nationale des sciences géographiques de l'IGN, venue de Saint-Mandé.",
 "À l'est, l'école d'architecture de Bernard Tschumi ouvre ses portes la même année.",
 "Au sud-est, de nouveaux bâtiments universitaires bordent la ferme : Lavoisier, et Rabelais avec sa façade courbe."],
 ['1999','1999','1999','1999'],
 zone=[z('Carnot',B['carnot'],0,1),z("École d'architecture",B['ensa'],2,2),z('Lavoisier',B['lavoisier'],3),z('Rabelais',B['rabelais'],3)])

etape("2003-2021 : Coriolis et Bienvenüe",669850,6860250,3.0,'2003','2021',[
 "Les orthophotos de l'IGN prennent le relais : on voit ici 2003, puis 2014, puis 2021.",
 "En 2011, deux laboratoires publics de recherche, le LCPC et l'INRETS, fusionnent pour former l'IFSTTAR, qui s'installe à la Cité Descartes à partir de 2012.",
 "La même année, l'École des ponts achève le bâtiment Coriolis.",
 "Puis, le long du RER, s'élève Bienvenüe, de l'architecte Jean-Philippe Pargade : un très grand bâtiment de bureaux et de laboratoires, partagé par l'IFSTTAR, l'École des ponts et le CSTB."],
 ['2003','2014','2014','2021'],
 zone=[z('Coriolis',B['coriolis'],2,2),z('Bienvenüe',B['bienvenue'],3)])

etape("Aujourd'hui : l'Université Gustave Eiffel",669700,6860200,2.5,'auj','1953',[
 "Le 1er janvier 2020, l'université de Marne-la-Vallée, l'IFSTTAR, l'école d'architecture, l'ESIEE, l'ENSG et l'EIVP s'unissent pour former l'Université Gustave Eiffel.",
 "Elle compte environ dix-sept mille étudiants, répartis sur sept campus en France, dont celui-ci.",
 "À l'ouest, près de la gare de Noisy-Champs, le chantier circulaire est celui de la future gare du Grand Paris Express, terminus des lignes 15 Sud et 16.",
 "Et au milieu de tout cela, la ferme de la Haute-Maison est toujours là, comme en 1923."],
 ['auj','auj','auj','1953'],
 zone=[z('Gare du Grand Paris Express',B['gpe'],2,2),z('Ferme de la Haute-Maison',B['hautemaison'],3)],
 lien=["Université Gustave Eiffel","https://www.univ-gustave-eiffel.fr/"])

tete="""// Visite commentée de la Cité Descartes (Champs-sur-Marne, Noisy-le-Grand), autour de l'Université Gustave Eiffel. Fabriqué par fabrication/visite.py.
// Une étape par bloc : t titre ; x, y centre de la vue (Lambert-93) ; z zoom (6 = 12,5 cm par pixel) ;
// a image montrée d'abord, b image montrée ensuite ('1953', '1969', '1980', '1985', '1987', '1994', '1999',
// puis les orthophotos de l'IGN servies en direct : '2003', '2008', '2014', '2018', '2021', 'auj', et 'plan') ;
// txt une phrase par ligne ; zone contours tracés sur la carte [légende, [[x, y], ...] en Lambert-93] (+ première et dernière phrases, place de l'étiquette, facultatifs) ; lien [texte, adresse] ;
// img l'image montrée pendant chaque phrase, dans l'ordre de txt ;
// ill illustrations [fichier, légende, première phrase, dernière phrase, repères] affichées par-dessus la carte.
//     repères tracés sur le cliché : [étiquette, phrase, moment dans la phrase (0 à 1), contour en % de l'image, place de l'étiquette, dernière phrase (facultatif)]
// Les faits d'histoire viennent des documents listés dans SOURCES.md ; le reste se lit sur les images.
"""
open(os.path.join(D,'..','visite.js'),'w').write(tete+'window.VISITE=[\n'+',\n'.join(json.dumps(e,ensure_ascii=False,separators=(',',':')) for e in V)+'];\n')
print(len(V),'étapes')
