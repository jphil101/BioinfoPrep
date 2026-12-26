"""Build ../<lang>-2000.apkg from data/<lang>.json.
Usage: python build_decks.py <lang> <audio dir> <node_modules/@fontsource dir>    (needs genanki, fonttools, brotli)"""
import json,re,sys,shutil,sqlite3,tempfile,zipfile
from html import escape
from pathlib import Path
import genanki
from fontTools.ttLib import TTFont
HERE=Path(__file__).resolve().parent;LG=sys.argv[1];AUD=Path(sys.argv[2]);FS=Path(sys.argv[3])
D=json.load(open(HERE.parent/'data'/f'{LG}.json'));N=D['name'];LI=['de','ta','te','kn'].index(LG);INDIC=LG!='de'
MID=1735110100+LI*10;DID=1735120000+LI*100;OUT=HERE.parent/f'{N.lower()}-2000.apkg';TMP=Path(tempfile.mkdtemp());media=[];have=set()
ACC={'de':('#0b57a4','#8cc0ff','#e8f1fb','#12263c'),'ta':('#a63a00','#ffb38a','#fdeee4','#37200f'),'te':('#0c6b58','#7fdcc5','#e4f5f1','#0f2f29'),'kn':('#8a1c5c','#ff9fd2','#fbe8f3','#351328')}[LG]
FONTS={'ta':[('ta','noto-sans-tamil','tamil')],'te':[('te','noto-sans-telugu','telugu')],'kn':[('kn','noto-sans-kannada','kannada')],'de':[]}[LG]
if INDIC:FONTS+=[('dev','noto-sans-devanagari','devanagari'),('ml','noto-sans-malayalam','malayalam')]
for n,pkg,sub in FONTS:
    f=TTFont(FS/pkg/'files'/f'{pkg}-{sub}-400-normal.woff2');f.flavor=None;p=TMP/f'_lang2000_{n}.ttf';f.save(p);media.append(str(p))
def snd(a):
    if not a:return ''
    if a not in have:
        src=AUD/f'{a}.mp3'
        if not src.exists():raise SystemExit(f'missing audio {a}')
        p=TMP/f'l2k_{LG}_{a}.mp3';shutil.copy(src,p);media.append(str(p));have.add(a)
    return f'[sound:l2k_{LG}_{a}.mp3]'
FACE=''.join(f'@font-face{{font-family:l2k{n};src:url("_lang2000_{n}.ttf")}}' for n,_,_ in FONTS);FF=','.join(f'l2k{n}' for n,_,_ in FONTS)
CSS=FACE+'''
.card{--ink:#17202a;--mute:#5b6672;--act:%s;--tint:%s;--line:#d9dfe5;--m:#0b57a4;--f:#b3261e;--n:#1b7a3d;background:#fff;color:var(--ink);text-align:center;margin:0;padding:16px;
 font:18px/1.5 -apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,%s sans-serif}
.card.nightMode,.card.night_mode,.nightMode .card,.night_mode .card{--ink:#edf1f5;--mute:#a9b4bf;--act:%s;--tint:%s;--line:#3a444e;--m:#8cc0ff;--f:#ff9d95;--n:#86dba2;background:#14181c;color:var(--ink)}
.wrap{max-width:560px;margin:0 auto;display:grid;grid-template-columns:minmax(0,1fr);gap:14px;justify-items:center}
.ask{color:var(--mute);font-size:16px}.w{font-size:%s;line-height:1.35;max-width:100%%;overflow-wrap:anywhere}.big{font-size:30px;line-height:1.35;max-width:100%%;overflow-wrap:anywhere}
.mean{font-size:24px;line-height:1.35}.pos{color:var(--mute);font-size:15px}.read{color:var(--mute);font-size:18px}.read b{color:var(--ink);font-weight:600}
.m{color:var(--m)}.f{color:var(--f)}.n{color:var(--n)}
.box{text-align:left;width:100%%;box-sizing:border-box;border-top:1px solid var(--line);padding-top:12px}.box>small{display:block;font-size:14px;color:var(--act);margin-bottom:4px}
.s{margin:0 0 10px}.s p{margin:0}.s .t{font-size:21px;line-height:1.5}.s .e,.s .r{color:var(--mute);font-size:16px}.s b,.t b{color:var(--act);font-weight:600}
table{border-collapse:collapse;width:100%%}td{padding:4px 10px 4px 0;vertical-align:top;font-size:17px;overflow-wrap:anywhere}td:first-child{color:var(--mute);font-size:15px;width:34%%}
.chips{display:flex;flex-wrap:wrap;gap:8px;justify-content:center}.chips span{background:var(--tint);border-radius:10px;padding:4px 10px;font-size:18px;line-height:1.4}.chips small{display:block;font-size:14px;color:var(--mute)}
.glyph{font-size:110px;line-height:1.5}a{color:var(--act)}
'''%(ACC[0],ACC[2],FF+',' if FF else '',ACC[1],ACC[3],'46px' if INDIC else '42px')
W=lambda s:f'<div class="wrap">{s}</div>'
def model(i,name,fields,tmpl):
    return genanki.Model(MID+i,f'{N} 2000: {name}',fields=[{'name':f} for f in fields],css=CSS,sort_field_index=0,templates=[{'name':n,'qfmt':W(q),'afmt':W(a)} for n,q,a in tmpl])
BACK=('<div class="mean">{{Meaning}}</div><div class="pos">{{Type}}</div>{{#Reading}}<div class="read">{{Reading}}</div>{{/Reading}}'
      '{{#Forms}}<div class="box"><small>Forms</small>{{Forms}}{{FormsAudio}}</div>{{/Forms}}{{#Examples}}<div class="box"><small>In a sentence</small>{{Examples}}</div>{{/Examples}}'
      '{{#Hook}}<div class="box"><small>You already know</small>{{Hook}}</div>{{/Hook}}{{#Sisters}}<div class="box"><small>Sister languages</small>{{Sisters}}</div>{{/Sisters}}')
WORD=model(1,'word',['Rank','Word','Audio','Ear','Meaning','Type','Reading','Forms','FormsAudio','Examples','Hook','Sisters','Clue'],
  [('1 Understand','<div class="ask">What does it mean?</div><div class="w">{{Word}}</div>{{Audio}}','<div class="w">{{Word}}</div>{{Audio}}'+BACK),
   ('2 Listen','<div class="ask">Listen. What does it mean?</div>{{Ear}}','<div class="w">{{Word}}</div>'+BACK),
   ('3 Say','<div class="ask">Say it in '+N+'</div><div class="mean">{{Meaning}}</div><div class="pos">{{Type}}</div>{{#Clue}}<div class="read">{{Clue}}</div>{{/Clue}}','<div class="w">{{Word}}</div>{{Audio}}'+BACK)])
SENT=model(2,'sentence',['Rank','Text','Audio','Meaning','Reading','Words','Note'],
  [('4 Sentence by ear','<div class="ask">Listen. What is being said?</div>{{Audio}}','<div class="big">{{Text}}</div>{{Audio}}{{#Reading}}<div class="read">{{Reading}}</div>{{/Reading}}<div class="mean">{{Meaning}}</div><div class="chips">{{Words}}</div>{{#Note}}<div class="ask">{{Note}}</div>{{/Note}}')])
LETTER=model(3,'letter',['Rank','Letter','Sound','Audio','Twins','Word','Tip'],
  [('5 Letter','<div class="ask">What sound?</div><div class="glyph">{{Letter}}</div>','<div class="glyph">{{Letter}}</div>{{Audio}}<div class="mean">{{Sound}}</div><div class="chips">{{Twins}}</div>{{#Word}}<div class="box"><small>In a word</small>{{Word}}</div>{{/Word}}{{#Tip}}<div class="box"><small>Tell it apart</small>{{Tip}}</div>{{/Tip}}'),
   ('6 Write','<div class="ask">Write this letter on paper</div>{{Audio}}<div class="mean">{{Sound}}</div><div class="chips">{{Twins}}</div>','<div class="glyph">{{Letter}}</div>{{Audio}}{{#Word}}<div class="box"><small>In a word</small>{{Word}}</div>{{/Word}}')]) if INDIC else None
esc=lambda t:escape(t,quote=False);P=D['words'];SS=D['sents']
CODE={'der':'m','die':'f','das':'n'}
def show(w):
    a=w['w'].split(' ')[0]
    return f'<span class="{CODE[a]}">{esc(w["w"])}</span>' if LG=='de' and w['p']=='noun' and a in CODE else esc(w['w'])
def mark(s,i):
    o='';c=0
    for a,b,k in s['k']:
        o+=esc(s['t'][c:a])+(f'<b>{esc(s["t"][a:b])}</b>' if k==i else esc(s['t'][a:b]));c=b
    return o+esc(s['t'][c:])
def examples(w,i):
    o=''
    for si in w['s']:
        s=SS[si];o+=f'<div class="s"><p class="t">{mark(s,i)} {snd(s["a"])}</p>'+(f'<p class="r">{esc(s["r"])}</p>' if s.get('r') else '')+(f'<p class="r">In writing: {esc(s["wr"])}</p>' if s.get('wr') else '')+f'<p class="e">{esc(s["en"])}</p></div>'
    return o
def table(rows):return '<table>'+''.join(f'<tr><td>{esc(a)}</td><td>{b}</td></tr>' for a,b in rows if b)+'</table>' if rows else ''
def forms(w):
    if 'pl' in w:return table([('plural',esc(w['pl']))])
    if LG=='de' and 'v' in w:return table(list(zip(('now: er/sie','past: er/sie','spoken past'),map(esc,w['v']))))
    if 'fm' in w:return table([(a,esc(b)+(f'<br><span class="read">{esc(c)}</span>' if c else '')) for a,b,c in w['fm']])
    return ''
HK={'en':'English','hi':'Hindi','ml':'Malayalam'}
def hook(w):return '<br>'.join(f'{HK[h[0]]} <b>{esc(h[1])}</b> <span class="read">({esc(h[2])})</span>' for h in w.get('h',[]))
def clue(w):
    t=re.sub(r'\s*\(.*?\)','',w['r'].split(' · ')[0] if INDIC else w['w']);t=re.sub('^(der|die|das|sich) ','',t);return f'starts with “{esc(t[:1])}”, {len(t.split())} words' if ' ' in t else f'starts with “{esc(t[:1])}”'
SRC=D.get('credit','')
decks={0:genanki.Deck(DID,f'{N} 2000',f'The {len(P)} most useful {N} words, most frequent first, with audio and sentences. {SRC}')}
B=100
for b in range(0,len(P),B):n=b//B+1;decks[n]=genanki.Deck(DID+n,f'{N} 2000::{b+1:04d}-{min(b+B,len(P)):04d}')
if D.get('letters'):decks[90]=genanki.Deck(DID+90,f'{N} 2000::0000 Letters')
place={}  # guid -> {template ord: (deck id, position)}
def add(dk,m,key,fields,tags,pos):
    g=genanki.guid_for('lang-2000-v1',LG,m.name,key);decks[dk].add_note(genanki.Note(m,fields,guid=g,tags=tags));place[g]=pos
for i,l in enumerate(D.get('letters',[])):
    add(90,LETTER,l['c'],[f'{i+1:03d} {l["c"]}',esc(l['c']),esc(l['s']),snd(l.get('a')),''.join(f'<span>{esc(x)}<small>{esc(y)}</small></span>' for x,y in l['tw']),l.get('w',''),esc(l.get('tip',''))],['letter',l['set'].replace(' ','-')],{0:i*2,1:i*2+25})
KIND={'noun':'noun','verb':'verb'}
for i,w in enumerate(P):
    b=i//B;j=i%B;base=1000+b*1000
    add(b+1,WORD,w.get('id',w['w']+'|'+w['p']),[f'{i+1:04d} {w["w"]}',show(w),snd(w['a']),snd(w.get('spa') or w['a']),esc(w['g']),esc(w['p']),w.get('rd',''),forms(w),snd(w.get('fa')),examples(w,i),hook(w),table([(a,x) for a,x in w.get('si',[])]),clue(w)],[w['p'].replace(' ','-')],{0:base+j*4,1:base+j*4+82,2:base+j*4+163})
seen=set()
for si,s in sorted(enumerate(SS),key=lambda t:t[1]['lv']):
    b=s['lv']//B;j=s['lv']%B;base=1000+b*1000;used=set();ch=''
    for a,e,k in s['k']:
        if k>=0 and k not in used:used.add(k);ch+=f'<span>{esc(P[k]["w"])}<small>{esc(P[k]["g"].split(";")[0])}</small></span>'
    nt=(f'In writing: {esc(s["wr"])}' if s.get('wr') else '')
    if s['t'] in seen:continue
    seen.add(s['t']);add(b+1,SENT,s['t'],[f'{s["lv"]+1:04d} {s["t"][:40]}',esc(s['t']),snd(s['a']),esc(s['en']),esc(s.get('r','')),ch,nt],['sentence'],{0:base+j*4+242})
pk=genanki.Package(list(decks.values()));pk.media_files=media;raw=TMP/'raw.apkg';pk.write_to_file(raw)
# give every card its own position, so a word is met first by eye, then by ear, then from memory
z=zipfile.ZipFile(raw);db=TMP/'c.anki2';db.write_bytes(z.read('collection.anki2'));c=sqlite3.connect(db)
gu=dict(c.execute('select id,guid from notes'));allp=sorted({(p,g,o) for g,q in place.items() for o,p in q.items()});rank={(g,o):n+1 for n,(p,g,o) in enumerate(allp)}
for cid,nid,o in c.execute('select id,nid,ord from cards').fetchall():c.execute('update cards set due=? where id=?',(rank[(gu[nid],o)],cid))
c.commit();nc=c.execute('select count(*) from cards').fetchone()[0];nn=c.execute('select count(*) from notes').fetchone()[0];c.close()
with zipfile.ZipFile(OUT,'w',zipfile.ZIP_STORED) as o:
    for i in z.infolist():o.writestr(i.filename,db.read_bytes() if i.filename=='collection.anki2' else z.read(i.filename),zipfile.ZIP_DEFLATED if i.filename in('collection.anki2','media') else zipfile.ZIP_STORED)
print(OUT.name,nn,'notes',nc,'cards',len(media),'media',OUT.stat().st_size//1024//1024,'MB')
