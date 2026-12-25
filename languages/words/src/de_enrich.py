import json,sys,re
S='/tmp/claude-0/s/540974363290/scratchpad/';W='/home/user/BioinfoPrep/languages/words/';sys.path.insert(0,W+'src');sys.argv=['x']
from de_match import *
H=json.load(open(W+'data/de_cognates.json'))
for b in 'rum|links|das Lied|die Frau|rosa|der Rand|der Laden|der Rock|arm|das|als'.split('|'):H.pop(b,None)
for w in list(H):
    if key(w)=='arm':H.pop(w)
json.dump(H,open(W+'data/de_cognates.json','w'),ensure_ascii=False,indent=0)
PL=json.load(open(S+'work/de_pl.json'))
PK={'der Mann':'Männer','der Tag':'Tage','die Mutter':'Mütter','der Junge':'Jungen','das Land':'Länder','das Wasser':'','der Ort':'Orte','das Wort':'Wörter','das Gesicht':'Gesichter','das Licht':'Lichter','der Dollar':'Dollar','der Deutsche':'Deutschen','das Ding':'Dinge','der Laden':'Läden','die Weise':'Weisen','der Kerl':'Kerle','die Bank':'Banken','der General':'Generäle','der Staat':'Staaten','der Geist':'Geister','der Druck':'','der Euro':'Euro','der Kumpel':'Kumpel','der Doktor':'Doktoren','der Park':'Parks','das Boot':'Boote','der Bus':'Busse','das Glas':'Gläser','das Risiko':'Risiken','das Eis':'','der Gast':'Gäste','das Feld':'Felder','die Milch':'','der Haufen':'Haufen','der Sturm':'Stürme','der Ton':'Töne','der Motor':'Motoren','der Ausdruck':'Ausdrücke','der Bauer':'Bauern','der Geschmack':'','der Stock':'Stöcke','der Hammer':'Hämmer','das Konto':'Konten','das Labor':'Labore','der Fremde':'Fremden','der Rand':'Ränder','der Sand':'','der Reifen':'Reifen','der Erwachsene':'Erwachsenen','der Magen':'Mägen','der Stift':'Stifte','der Jugendliche':'Jugendlichen','der Reis':'','der Wagen':'Wagen','die Kopfschmerzen':'','die Bank (seat)':'Bänke'}
SEIN=set('sein gehen kommen passieren werden bleiben fahren laufen fliegen fallen sterben geschehen verschwinden ankommen aufwachen aufstehen reisen rennen springen schwimmen einsteigen aussteigen umsteigen umziehen folgen fliehen kriechen klettern wandern steigen sinken wachsen weggehen ausgehen aufgehen rausgehen reingehen reinkommen mitkommen zurückkommen zurückkehren vorbeikommen hereinkommen herkommen hingehen losgehen untergehen auftauchen einschlafen ertrinken explodieren entkommen begegnen gelingen erscheinen abhauen weglaufen joggen reiten landen starten geboren auswandern ausziehen einziehen eintreten zurückgehen weitergehen rauskommen durchkommen hinfallen herunterfallen umfallen platzen heimkommen heimgehen loswerden abfahren abreisen spazieren kaputtgehen eintreffen umkehren aufwachsen scheitern existierenX'.split())
from collections import OrderedDict
D={};nov=[]
S3=[]
for w,g,p in LST:
    k=key(w);d={'w':w,'g':g,'p':p}
    if p=='noun' and w[:4] in('der ','die ','das '):
        x=PK.get(w,PL.get(w));x=x if isinstance(x,str) else (x[0] if x else '')
        if x:d['pl']='die '+x
    if p=='verb':
        v=V.get(k)
        if v:
            refl=w.startswith('sich ')
            a=v['PRÄ']['S']['3'];b=v['PRT']['S']['3'];c=v['PA2'];j=lambda x:' '.join(x) if isinstance(x,list) and v.get('hasPrefix') and len(x)==2 else (x[0] if isinstance(x,list) else x)
            r=' sich' if refl else ''
            def ins(s):
                t=s.split(' ');return t[0]+r+(' '+' '.join(t[1:]) if len(t)>1 else '')
            d['v']=[ins(j(a)),ins(j(b)),('ist ' if k in SEIN else 'hat'+r+' ' if refl else 'hat ')+(c[0] if isinstance(c,list) else c)]
        else:nov.append(w)
    if w in H:d['cog']=H[w]
    D[w+'|'+p]=d
json.dump(D,open(S+'work/de_full.json','w'),ensure_ascii=False)
print('no verb data',nov)

INS='übernehmen überlegen unterscheiden überprüfen überleben unterhalten überzeugen überlassen untersuchen unterschreiben wiederholen unterrichten unterstützen übersetzen unterbrechen'.split()
MAN={'kennenlernen':['lernt kennen','lernte kennen','hat kennengelernt'],'festhalten':['hält fest','hielt fest','hat festgehalten'],'stattfinden':['findet statt','fand statt','hat stattgefunden'],'feststellen':['stellt fest','stellte fest','hat festgestellt'],'vorbereiten':['bereitet vor','bereitete vor','hat vorbereitet'],'bewegen':['bewegt','bewegte','hat bewegt'],'entstehen':['entsteht','entstand','ist entstanden'],'umgehen':['geht um','ging um','ist umgegangen'],'vorkommen':['kommt vor','kam vor','ist vorgekommen'],'eingehen':['geht ein','ging ein','ist eingegangen'],'löschen':['löscht','löschte','hat gelöscht'],'senden':['sendet','sendete','hat gesendet'],'verwenden':['verwendet','verwendete','hat verwendet'],'hängen':['hängt','hing','hat gehangen'],'schaffen':['schafft','schaffte','hat geschafft'],'backen':['backt','backte','hat gebacken'],'übersetzen':['übersetzt','übersetzte','hat übersetzt'],'möchten':['möchte','wollte','hat gewollt'],'herausfinden':['findet heraus','fand heraus','hat herausgefunden'],'geboren werden':['wird geboren','wurde geboren','ist geboren worden'],'vorhaben':['hat vor','hatte vor','hat vorgehabt'],'loswerden':['wird los','wurde los','ist losgeworden'],'mitkommen':['kommt mit','kam mit','ist mitgekommen'],'wehtun':['tut weh','tat weh','hat wehgetan'],'herunterladen':['lädt herunter','lud herunter','hat heruntergeladen'],'verlaufen':['verläuft sich','verlief sich','hat sich verlaufen'],'treten':['tritt','trat','hat getreten']}
OLD={'muß':'muss','mußte':'musste','wußte':'wusste','läßt':'lässt','vergißt':'vergisst','paßt':'passt','paßte':'passte','haßt':'hasst','haßte':'hasste','verläßt':'verlässt','faßt':'fasst','faßte':'fasste','vermißt':'vermisst','vermißte':'vermisste','verpaßt':'verpasst','verpaßte':'verpasste','schloß':'schloss','schoß':'schoss','genoß':'genoss','riß':'riss','schiß':'schiss','überläßt':'überlässt'}
for d in D.values():
    if d['p']!='verb':continue
    k=key(d['w'])
    if k in MAN:d['v']=MAN[k];continue
    v=d['v']
    if k in INS:
        for i in(0,1):
            a,b=v[i].split(' ');v[i]=b+a
        v[2]='hat '+v[2].split(' ')[-1]
    d['v']=[' '.join(OLD.get(y,y) for y in x.split(' ')) for x in v]
    if 'ß' in ''.join(d['v']):OD=1
json.dump(D,open(S+'work/de_full.json','w'),ensure_ascii=False)
print([d['v'] for d in D.values() if d['p']=='verb' and ('ß' in ''.join(d['v']) or key(d['w']) in INS)])
import random;random.seed(5)
