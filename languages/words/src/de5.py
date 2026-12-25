exec(open('/tmp/claude-0/s/540974363290/scratchpad/work/de4.py').read().split("rows.sort")[0])
import sys,math;sys.path.insert(0,S+'wf')
from wordfreq import word_frequency as wf
KEEP=set('''Januar Februar März April Mai Juni Juli August September Oktober November Dezember Frühling Sommer Herbst Winter Montag Dienstag Mittwoch Donnerstag Freitag Samstag Sonntag
Bahnhof Haltestelle U-Bahn Bahn Ticket Verspätung umsteigen abfahren Fahrrad geradeaus Ampel Eingang Ausgang Parkplatz Führerschein Verkehr Aufzug
Kartoffel Tomate Zwiebel Banane Apfel Obst Gemüse Salat Reis Nudel Butter Salz Pfeffer Saft Getränk Löffel Gabel Topf Brötchen Wurst Hähnchen Speisekarte Kellner Trinkgeld Durst durstig vorkommen
Apotheke Zahnarzt Zahn Krankenschwester Ärztin Kopfschmerzen Handtuch Seife putzen aufräumen backen Bäckerei Supermarkt Kasse Bargeld Kreditkarte Datum Uhrzeit Schrank Lampe Sofa Badezimmer Wohnzimmer Kühlschrank Herd
Österreich Schweiz Indien Geschwister Nichte Ferien Feiertag Hobby Fußball kostenlos besetzt arbeitslos zwanzig dreißig vierzig fünfzig übermorgen vorgestern Ausländer Umwelt Stift Heft Buchstabe
niedrig kühl höflich fleißig schüchtern geduldig bunt roh schneien frieren Bibliothek ausschalten einschalten speichern herunterladen Bildschirm Passwort E-Mail Regenschirm Mütze Socke Hose Hemd geschieden Erwachsene Jugendliche Ausbildung Bildung zuständig ungesund erziehen gültig gemütlich Unterschrift ausprobieren herzlichen Glückwunsch hungrig mitbringen mitkommen einsteigen aussteigen umziehen duschen Medikament wehtun regnen Suppe Teller Gepäck Ausweis vorschlagen leihen umdrehen schmutzig dünn losgehen aussprechen unterbrechen Fieber Kneipe hilfreich faul Hausaufgabe anmachen zumachen abbiegen Autobahn bedanken einschlafen Benzin intelligent Wäsche Klamotten Spielzeug hinsetzen wandern Motorrad fotografieren'''.split())
seen=[]
for w,g,p,n in rows:
    k=re.sub(r' \(.*\)','',w);b=re.sub(r'^(der|die|das|sich) ','',k)
    f=wf(b,'de') if ' ' not in b else min(wf(x.strip('!'),'de') for x in b.split())*.3
    s=.55*math.log(n+1)+.45*math.log(f*1.5e8+1)
    seen.append([w,g,p,s,b in KEEP or k in('herzlichen Glückwunsch',)])
seen.sort(key=lambda r:-r[3]);k=[r for r in seen if r[4]];o=[r for r in seen if not r[4]]
sel=k+o[:2000-len(k)];sel.sort(key=lambda r:-r[3])
print(len(sel),len(k));print('dropped',[r[0] for r in o[2000-len(k):]])
json.dump([[w,g,p] for w,g,p,_,_ in sel],open('/home/user/BioinfoPrep/languages/words/data/de_list.json','w'),ensure_ascii=False)
print([r[0] for r in sel[:40]]);print([r[0] for r in sel[-60:]])
# token coverage of the list in subtitles
have=set(re.sub(r'^(der|die|das|sich) ','',re.sub(r' \(.*\)','',r[0])).lower() for r in sel)
L=json.load(open(S+'work/de_lem.json'));T=151705378;print('coverage of subtitle text',round(100*sum(n for l,n,f in L if l in have or any(x in have for x,_ in f[:2]))/T,1))
