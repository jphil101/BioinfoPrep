"""German listening pairs. usage: make_de_pairs.py <jobs.json>  -> tool/data/de_pairs.json + tts jobs"""
import json,sys,subprocess
from pathlib import Path
R=Path(__file__).resolve().parent.parent
SETS=[
('long','Long or short vowel','Long vowels are held; short ones are clipped. In spelling, a doubled consonant means short; an h, a doubled vowel or ie means long.',
 'Stadt:city|Staat:state;Bett:bed|Beet:flower bed;offen:open|Ofen:oven;im:in the|ihm:him;Mitte:middle|Miete:rent;Schiff:ship|schief:crooked;still:quiet|Stil:style;satt:full (fed)|Saat:seed;Ratte:rat|Rate:rate;kann:can|Kahn:small boat;denn:because|den:the;bitten:to ask for|bieten:to offer;Hölle:hell|Höhle:cave;Hütte:hut|Hüte:hats;füllen:to fill|fühlen:to feel;Masse:mass|Maße:measurements;Wall:rampart|Wahl:choice'),
('ue-u','ü or u','For ü, say ee and round your lips as for oo without moving your tongue.',
 'mussten:had to|müssten:would have to;Bruder:brother|Brüder:brothers;Mutter:mother|Mütter:mothers;Kuchen:cake|Küchen:kitchens;fuhren:drove|führen:to lead;wurde:became|würde:would;durfte:was allowed|dürfte:might;drucken:to print|drücken:to press;Zuge:train (old form)|Züge:trains;Blute:blood (old form)|Blüte:blossom'),
('ue-i','ü or i','Same tongue, different lips: spread for i, round for ü.',
 'Tier:animal|Tür:door;vier:four|für:for;Kissen:pillow|küssen:to kiss;Kiste:box|Küste:coast;Ziege:goat|Züge:trains;spielen:to play|spülen:to wash up;liegen:to lie down|lügen:to tell lies;missen:to miss|müssen:must;Biene:bee|Bühne:stage;Stiele:handles|Stühle:chairs'),
('oe-o','ö or o','For ö, say ay as in day and round your lips.',
 'schon:already|schön:beautiful;konnte:was able|könnte:could;Tochter:daughter|Töchter:daughters;Boden:floor|Böden:floors;Vogel:bird|Vögel:birds;mochte:liked|möchte:would like;Ofen:oven|Öfen:ovens;fordern:to demand|fördern:to support;losen:to draw lots|lösen:to solve'),
('oe-e','ö or e','Same tongue, different lips: spread for e, round for ö.',
 'kennen:to know|können:to be able;Sehne:tendon|Söhne:sons;lesen:to read|lösen:to solve;Hefe:yeast|Höfe:courtyards;Besen:broom|bösen:evil;helle:bright|Hölle:hell;Meere:seas|Möhre:carrot;stecke:put|Stöcke:sticks'),
('ch-sch','ch or sch','For the soft ch, start from the y in yes and blow. For sch, round your lips as in shoe.',
 'Kirche:church|Kirsche:cherry;mich:me|misch:mix!;Löcher:holes|Löscher:extinguisher;wichen:gave way|wischen:to wipe;Gicht:gout|Gischt:sea spray;Männchen:little man|Menschen:people'),
('ei-ie','ei or ie','ei sounds like eye, ie like ee. Read the second letter in English and you have it.',
 'Wein:wine|Wien:Vienna;Leid:sorrow|Lied:song;heiß:hot|hieß:was called;reisen:to travel|Riesen:giants;bleiben:to stay|blieben:stayed;schreiben:to write|schrieben:wrote;Zeit:time|zieht:pulls;Reise:journey|Riese:giant'),
('e-er','-e or -er at the end','A final -e is the a in about. A final -er opens to a short ah, and there is no r.',
 'bitte:please|bitter:bitter;Lehre:teaching|Lehrer:teacher;eine:a (die words)|einer:one;jede:every (die words)|jeder:every (der words);Liebe:love|lieber:rather;gute:good|guter:good (der words);Fische:fish (plural)|Fischer:fisherman;lese:read|Leser:reader'),
('z-s','z or s','z is always ts, even at the start of a word. A single s before a vowel buzzes like English z.',
 'Zeit:time|seit:since;zelten:to camp|selten:rarely;Ziege:goat|Siege:victories;Zauber:magic|sauber:clean;Zehen:toes|sehen:to see;heizen:to heat|heißen:to be called;ganz:whole|Gans:goose;reizen:to provoke|reißen:to tear;Zoo:zoo|so:so'),
]
VO=['thorsten-high','kerstin-low','ramona-low','karlsson-low','eva_k-x_low']
sets=[];W={}
for id,name,how,t in SETS:
    ps=[]
    for p in t.split(';'):
        q=[]
        for x in p.split('|'):
            w,g=x.split(':');W.setdefault(w,f'p{len(W)}');q.append([W[w],w,g])
        assert len(q)==2;ps.append(q)
    sets.append(dict(id=id,name=name,how=how,pairs=ps))
json.dump(dict(voices=[str(i) for i in range(len(VO))],sets=sets),open(R/'tool/data/de_pairs.json','w'),ensure_ascii=False,indent=0)
json.dump([[f'{k}-{i}',w+'.',v,0,.92] for w,k in W.items() for i,v in enumerate(VO)],open(sys.argv[1],'w'),ensure_ascii=False)
ph=lambda w:subprocess.run(['espeak-ng','-v','de','--ipa','-q',w],capture_output=True,text=True).stdout.strip()
print(len(W),'words')
for s in sets:print(s['id'],'  '.join(f'{a[1]} {ph(a[1])} / {b[1]} {ph(b[1])}' for a,b in s['pairs']))
