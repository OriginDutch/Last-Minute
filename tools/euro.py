"""Foreign clubs for European football: made up, modelled on real clubs' strength.
Writes const EURO, const ECC and const EUROH into game.js and adds English European titles to CUPH.
Club: [name, country, strength (our rating scale, best-XI), colour 1, colour 2, founded]"""
import json, re, random, subprocess

CC = {  # country: [name, CL places, EL places, UECL places]
 'ESP':['Spain',4,2,1],'GER':['Germany',4,2,1],'ITA':['Italy',4,2,1],'FRA':['France',3,2,1],
 'POR':['Portugal',2,2,1],'NED':['Netherlands',2,2,1],'BEL':['Belgium',1,2,1],'TUR':['Turkey',1,2,1],
 'SCO':['Scotland',1,1,2],'AUT':['Austria',1,2,1],'GRE':['Greece',1,2,1],'CZE':['Czechia',1,1,2],
 'DEN':['Denmark',1,1,2],'SUI':['Switzerland',1,1,2],'CRO':['Croatia',1,1,2],'SRB':['Serbia',1,1,1],
 'UKR':['Ukraine',1,1,1],'NOR':['Norway',1,1,1],'POL':['Poland',0,1,2],'SWE':['Sweden',0,1,2],
 'ISR':['Israel',0,1,1],'CYP':['Cyprus',0,0,2],'HUN':['Hungary',0,0,2],'ROU':['Romania',0,0,2],
 'BUL':['Bulgaria',0,0,2],'SVK':['Slovakia',0,0,1],'SVN':['Slovenia',0,0,1],'AZE':['Azerbaijan',0,0,1],
 'KAZ':['Kazakhstan',0,0,1],'MDA':['Moldova',0,0,1]}

C = [
 # Spain
 ['Madrid Imperial','ESP',89,'#FFFFFF','#C9A227',1902],['Barcelona Condal','ESP',88,'#1F3A93','#8E1B3A',1899],
 ['Madrid Atlántico','ESP',84,'#C8102E','#FFFFFF',1903],['Bilbao Ría','ESP',79,'#D52B1E','#FFFFFF',1898],
 ['Sevilla Giralda','ESP',78,'#FFFFFF','#D52B1E',1890],['Donostia Real','ESP',79,'#0067B1','#FFFFFF',1909],
 ['Valencia Turia','ESP',77,'#FFFFFF','#111111',1919],['Mediterráneo Amarillo','ESP',79,'#FFE500','#005BAC',1923],
 ['Sevilla Verdiblanco','ESP',78,'#00954C','#FFFFFF',1907],['Vigo Atlántida','ESP',74,'#8AC3EE','#FFFFFF',1923],
 ['Girona Muralla','ESP',76,'#D52B1E','#FFFFFF',1930],['Pamplona Navarra','ESP',73,'#C8102E','#0A1E5A',1920],
 # Germany
 ['München Südstern','GER',89,'#DC052D','#FFFFFF',1900],['Dortmund Westfalia','GER',84,'#FDE100','#111111',1909],
 ['Leverkusen Chemie','GER',84,'#E32221','#111111',1904],['Leipzig Messestadt','GER',82,'#FFFFFF','#DD0741',2009],
 ['Frankfurt Adler','GER',79,'#111111','#E1000F',1899],['Stuttgart Schwaben','GER',79,'#FFFFFF','#E32219',1893],
 ['Wolfsburg Werk','GER',75,'#65B32E','#FFFFFF',1945],['Mönchengladbach Fohlen','GER',76,'#FFFFFF','#00A651',1900],
 ['Freiburg Breisgau','GER',76,'#E2001A','#111111',1904],['Hoffenheim Kraichgau','GER',75,'#1C63B7','#FFFFFF',1899],
 ['Berlin Spree','GER',73,'#EB1923','#FFFFFF',1906],['Bremen Weser','GER',74,'#1D9053','#FFFFFF',1899],
 # Italy
 ['Milano Navigli','ITA',86,'#0068A8','#111111',1908],['Milano Duomo','ITA',83,'#FB090B','#111111',1899],
 ['Torino Savoia','ITA',84,'#111111','#FFFFFF',1897],['Napoli Vesuvio','ITA',84,'#12A0D7','#FFFFFF',1926],
 ['Roma Capitolina','ITA',80,'#8E1F2F','#F0BC42',1927],['Roma Tevere','ITA',79,'#87D8F7','#FFFFFF',1900],
 ['Bergamo Orobica','ITA',83,'#1E71B8','#111111',1907],['Firenze Giglio','ITA',78,'#482E92','#FFFFFF',1926],
 ['Bologna Felsina','ITA',79,'#A21C26','#1A2F48',1909],['Torino Superga','ITA',75,'#881F19','#FFFFFF',1906],
 ['Udine Friuli','ITA',73,'#111111','#FFFFFF',1896],['Genova Lanterna','ITA',72,'#A0172F','#001E52',1893],
 # France
 ['Paris Lutèce','FRA',86,'#004170','#DA291C',1970],['Marseille Vieux-Port','FRA',80,'#FFFFFF','#2FAEE0',1899],
 ['Monaco Rocher','FRA',80,'#E7192C','#FFFFFF',1924],['Lyon Confluence','FRA',79,'#FFFFFF','#14387F',1950],
 ['Lille Flandres','FRA',80,'#E01E13','#FFFFFF',1944],['Nice Azur','FRA',77,'#C8102E','#111111',1904],
 ['Lens Bassin Minier','FRA',77,'#FFD600','#D2001F',1906],['Rennes Bretagne','FRA',77,'#E13327','#111111',1901],
 ['Strasbourg Alsace','FRA',75,'#009FE3','#FFFFFF',1906],['Nantes Loire','FRA',72,'#FCD405','#00A651',1943],
 ['Toulouse Garonne','FRA',72,'#6B3FA0','#FFFFFF',1970],['Brest Penn-ar-Bed','FRA',73,'#E30613','#FFFFFF',1950],
 # Portugal
 ['Lisboa Águia','POR',82,'#E30613','#FFFFFF',1904],['Porto Invicta','POR',82,'#00428C','#FFFFFF',1893],
 ['Lisboa Leões','POR',82,'#008057','#FFFFFF',1906],['Braga Minho','POR',78,'#E30613','#FFFFFF',1921],
 ['Guimarães Berço','POR',74,'#FFFFFF','#111111',1922],['Coimbra Mondego','POR',70,'#111111','#FFFFFF',1887],
 ['Funchal Atlântico','POR',70,'#00843D','#FFFFFF',1910],['Setúbal Sado','POR',68,'#00843D','#FFFFFF',1910],
 # Netherlands
 ['Amsterdam Mokum','NED',81,'#FFFFFF','#D2122E',1900],['Eindhoven Lichtstad','NED',81,'#ED1C24','#FFFFFF',1913],
 ['Rotterdam Maas','NED',80,'#E30613','#111111',1908],['Alkmaar Kaasstad','NED',77,'#DB0021','#FFFFFF',1967],
 ['Enschede Tukkers','NED',75,'#E30613','#FFFFFF',1965],['Utrecht Domstad','NED',74,'#E30613','#FFFFFF',1970],
 ['Groningen Martini','NED',71,'#00A651','#FFFFFF',1971],['Heerenveen Friesland','NED',72,'#0057B8','#FFFFFF',1920],
 # Belgium
 ['Brugge Zwart-Blauw','BEL',79,'#0067B1','#111111',1891],['Brussel Paars','BEL',77,'#4B2582','#FFFFFF',1908],
 ['Brussel Unie','BEL',77,'#FFD200','#003DA5',1897],['Genk Limburg','BEL',76,'#0055A4','#FFFFFF',1988],
 ['Gent Leie','BEL',75,'#0047AB','#FFFFFF',1900],['Antwerpen Scheldestad','BEL',75,'#E30613','#FFFFFF',1880],
 ['Liège Meuse','BEL',72,'#E30613','#FFFFFF',1898],
 # Turkey
 ['İstanbul Boğaz','TUR',80,'#A90432','#FDB912',1905],['İstanbul Kadıköy','TUR',79,'#FFED00','#002D72',1907],
 ['İstanbul Kartal','TUR',77,'#111111','#FFFFFF',1903],['Trabzon Karadeniz','TUR',74,'#7B1C3A','#4FA3DC',1967],
 ['İstanbul Marmara','TUR',71,'#F37021','#1D2B5C',1990],['İzmir Ege','TUR',69,'#E30613','#00843D',1925],
 ['Konya Anadolu','TUR',67,'#00843D','#FFFFFF',1922],
 # Scotland
 ['Glasgow Shamrock','SCO',77,'#018749','#FFFFFF',1887],['Glasgow Clydesiders','SCO',76,'#1B458F','#FFFFFF',1872],
 ['Aberdeen Granite','SCO',69,'#E2001A','#FFFFFF',1903],['Edinburgh Lothian','SCO',68,'#7A1F2B','#FFFFFF',1874],
 ['Edinburgh Leith','SCO',66,'#00843D','#FFFFFF',1875],['Dundee Tayside','SCO',64,'#F58025','#111111',1909],
 # Austria
 ['Salzburg Mozart','AUT',77,'#E30613','#FFFFFF',1933],['Wien Hütteldorf','AUT',72,'#00843D','#FFFFFF',1899],
 ['Wien Favoriten','AUT',71,'#5B2D8E','#FFFFFF',1911],['Graz Mur','AUT',73,'#111111','#FFFFFF',1909],
 ['Linz Donau','AUT',70,'#111111','#FFFFFF',1908],
 # Greece
 ['Piraeus Thrylos','GRE',77,'#E30613','#FFFFFF',1925],['Athina Trifylli','GRE',74,'#00843D','#FFFFFF',1908],
 ['Athina Enosis','GRE',75,'#FFD200','#111111',1924],['Thessaloniki Thermaikos','GRE',75,'#111111','#FFFFFF',1926],
 ['Volos Pilio','GRE',65,'#0057B8','#E30613',2017],
 # Czechia
 ['Praha Letná','CZE',74,'#7A1F2B','#FFFFFF',1893],['Praha Eden','CZE',74,'#E30613','#FFFFFF',1892],
 ['Plzeň Pivo','CZE',72,'#E30613','#0057B8',1911],['Ostrava Havíř','CZE',66,'#FFFFFF','#0057B8',1922],
 # Denmark
 ['København Byen','DEN',74,'#FFFFFF','#0057B8',1992],['Herning Midtjylland','DEN',74,'#111111','#E30613',1999],
 ['Brøndby Vestegnen','DEN',71,'#FFD200','#0057B8',1964],['Aarhus Smilets','DEN',69,'#FFFFFF','#0057B8',1880],
 ['Farum Nordsjælland','DEN',70,'#E30613','#FFD200',1991],
 # Switzerland
 ['Bern Gelb-Schwarz','SUI',74,'#FFD200','#111111',1898],['Basel Rheinknie','SUI',73,'#E30613','#0057B8',1893],
 ['Zürich Limmat','SUI',70,'#0057B8','#FFFFFF',1896],['Genève Léman','SUI',70,'#7A1F2B','#FFFFFF',1890],
 ['Lugano Ticino','SUI',70,'#111111','#FFFFFF',1908],
 # Croatia
 ['Zagreb Plavi','CRO',75,'#0057B8','#FFFFFF',1945],['Split Bili','CRO',71,'#FFFFFF','#0057B8',1911],
 ['Rijeka Kvarner','CRO',68,'#FFFFFF','#0057B8',1946],['Osijek Slavonija','CRO',67,'#FFFFFF','#0057B8',1947],
 # Serbia
 ['Beograd Marakana','SRB',75,'#E30613','#FFFFFF',1945],['Beograd Humska','SRB',71,'#111111','#FFFFFF',1945],
 ['Bačka Topola Severac','SRB',66,'#0057B8','#FFFFFF',1913],['Novi Sad Dunav','SRB',65,'#E30613','#FFFFFF',1921],
 # Ukraine
 ['Kyiv Dnipro','UKR',74,'#FFFFFF','#0057B8',1927],['Donetsk Hirnyk','UKR',74,'#F37021','#111111',1936],
 ['Lviv Halychyna','UKR',66,'#00843D','#FFFFFF',1992],['Kharkiv Slobozhan','UKR',66,'#FFD200','#0057B8',1925],
 # Norway
 ['Bodø Nordlys','NOR',75,'#FFD200','#111111',1916],['Molde Romsdal','NOR',71,'#0057B8','#FFFFFF',1911],
 ['Bergen Bryggen','NOR',68,'#E30613','#FFFFFF',1908],['Trondheim Nidaros','NOR',68,'#FFFFFF','#111111',1917],
 # Poland
 ['Warszawa Wisła','POL',71,'#00843D','#FFFFFF',1916],['Poznań Warta','POL',70,'#0057B8','#FFFFFF',1922],
 ['Kraków Wawel','POL',66,'#E30613','#FFFFFF',1906],['Chorzów Śląsk','POL',66,'#0057B8','#FFFFFF',1920],
 # Sweden
 ['Malmö Öresund','SWE',72,'#87CEEB','#FFFFFF',1910],['Stockholm Söder','SWE',69,'#00843D','#FFFFFF',1897],
 ['Stockholm Norrmalm','SWE',68,'#111111','#FFD200',1891],['Göteborg Älvsborg','SWE',67,'#0057B8','#FFFFFF',1904],
 # Israel, Cyprus, Hungary, Romania, Bulgaria and the rest
 ['Haifa Karmel','ISR',69,'#00843D','#FFFFFF',1913],['Tel Aviv Yarkon','ISR',68,'#FFD200','#0057B8',1906],
 ['Nicosia Ledra','CYP',68,'#00843D','#FFFFFF',1926],['Limassol Amathus','CYP',66,'#0057B8','#FFFFFF',1930],
 ['Larnaca Kition','CYP',65,'#00843D','#FFFFFF',1994],
 ['Budapest Józsefváros','HUN',70,'#00843D','#FFFFFF',1899],['Debrecen Hajdú','HUN',63,'#E30613','#FFFFFF',1902],
 ['București Militari','ROU',69,'#E30613','#0057B8',1947],['Cluj Ardeal','ROU',68,'#7A1F2B','#FFFFFF',1907],
 ['Razgrad Ludogorie','BUL',69,'#00843D','#FFFFFF',2001],['Sofia Vitosha','BUL',66,'#E30613','#FFFFFF',1948],
 ['Bratislava Dunaj','SVK',68,'#0057B8','#FFFFFF',1898],['Ljubljana Zmaj','SVN',66,'#00843D','#FFFFFF',1911],
 ['Bakı Xəzər','AZE',67,'#111111','#FFFFFF',1951],['Astana Steppe','KAZ',66,'#FFD200','#0057B8',2009],
 ['Tiraspol Nistru','MDA',63,'#FFD200','#111111',1997],
]

G = '/home/claude/lm/game.js'
rnd = random.Random(1956)
names = [c[0] for c in C]; assert len(names) == len(set(names)), 'duplicate names'
for c in C: assert c[1] in CC, c

# made-up European winners. Country weights loosely follow real history.
CLW = {'ESP':.28,'ENG':.21,'ITA':.17,'GER':.12,'NED':.08,'POR':.06,'FRA':.03,'SCO':.02,'SRB':.015,'ROU':.015}
ELW = {'ESP':.21,'ENG':.17,'ITA':.15,'GER':.11,'POR':.08,'NED':.08,'BEL':.04,'FRA':.03,'TUR':.03,'SWE':.03,'UKR':.03,'RUS':0,'SCO':.02,'AUT':.02}
ECW = {'ENG':.35,'GRE':.15,'ITA':.15,'ESP':.1,'BEL':.08,'NED':.07,'POR':.05,'TUR':.05}

d = json.loads(subprocess.check_output(['node','-e',
 "const s=require('fs').readFileSync('%s','utf8');const H=eval(s.match(/const HIST=(\\[.*?\\]);\\n/s)[1]);const R=eval(s.match(/const CLUBREG=(\\[.*?\\]);\\n/s)[1]);const U=eval(s.match(/const CUPH=(\\[.*?\\]);\\n/s)[1]);process.stdout.write(JSON.stringify({H,R,U}))" % G]))
H, R, U = d['H'], d['R'], d['U']
tier = [r[8]-1 for r in R]; est = [r[6] for r in R]
def tops(i):
    for part in H[i][1].split('|'):
        if part.startswith('0:'): return len([y for y in part[2:].split(',') if y])
    return 0
BLOCK = re.compile(r"for the trophies|complete the cabinet|never won (a thing|anything|a trophy|a single|any)|only (trophy|honour)|single trophy|empty (trophy )?cabinet|trophyless|never lifted", re.I)
blocked = {i for i in range(len(H)) if BLOCK.search(H[i][0])}

def pick_winner(cw, y, k):
    cc = rnd.choices(list(cw), list(cw.values()))[0]
    if cc == 'ENG':
        cand = [i for i in range(len(R)) if tier[i] <= 1 and est[i] + 5 <= y and i not in blocked]
        w = [(1 + .6*tops(i))**(2 if k == 'cl' else 1) * (1 if tier[i] == 0 else .15) for i in cand]
        return ('E', rnd.choices(cand, w)[0])
    cand = [j for j, c in enumerate(C) if c[1] == cc and c[5] + 5 <= y]
    if not cand: return pick_winner(cw, y, k)
    w = [max(.05, (c - 66) / 10) ** (5 if k == 'cl' else 3) for c in (C[j][2] for j in cand)]
    return ('F', rnd.choices(cand, w)[0])

eh = {j: {} for j in range(len(C))}; uh = {i: {} for i in range(len(R))}
for k, start, cw in [('cl', 1956, CLW), ('el', 1972, ELW), ('ec', 2022, ECW)]:
    for y in range(start, 2026):
        t, i = pick_winner(cw, y, k)
        (uh if t == 'E' else eh)[i].setdefault(k, []).append(y)

EURO = [c[:6] for c in C]
EUROH = ['|'.join(f"{k}:" + ','.join(map(str, v)) for k, v in eh[j].items()) for j in range(len(C))]
# merge English European titles into CUPH (same format as the domestic cups)
U2 = []
for i in range(len(R)):
    parts = [p for p in U[i].split('|') if p and p.split(':')[0] not in ('cl', 'el', 'ec')]
    parts += [f"{k}:" + ','.join(map(str, v)) for k, v in uh[i].items()]
    U2.append('|'.join(parts))
ECCJ = {k: v for k, v in CC.items()}

s = open(G).read()
def put(name, val):
    global s
    line = f'const {name}=' + json.dumps(val, separators=(',', ':'), ensure_ascii=False) + ';\n'
    if f'const {name}=' in s: s = re.sub(rf"const {name}=[\[{{].*?[\]}}];\n", lambda m: line, s, count=1, flags=re.S)
    else: s = s.replace('const HDIV=', line + 'const HDIV=', 1)
put('EURO', EURO); put('ECC', ECCJ); put('EUROH', EUROH); put('CUPH', U2)
open(G, 'w').write(s)

from collections import Counter
print('clubs', len(C), 'countries', len({c[1] for c in C}))
for k in ['cl', 'el', 'ec']:
    eng = Counter({R[i][0]: len(uh[i].get(k, [])) for i in range(len(R)) if uh[i].get(k)})
    fo = Counter({C[j][0]: len(eh[j].get(k, [])) for j in range(len(C)) if eh[j].get(k)})
    print(k, 'English', sum(eng.values()), eng.most_common(3), '| foreign top', fo.most_common(4))
