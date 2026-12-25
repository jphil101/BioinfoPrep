"""Import a deck into a real (empty) Anki collection twice and check it. usage: check_deck.py <Name> <scratch dir>   (pip install anki)"""
import os,shutil,collections,json,re,sys
from pathlib import Path
from anki.collection import Collection, ImportAnkiPackageRequest, ImportAnkiPackageOptions
N,D=sys.argv[1],sys.argv[2]+'/'+sys.argv[1];shutil.rmtree(D,ignore_errors=True);os.makedirs(D)
pkg=str(Path(__file__).resolve().parent.parent/f'{N.lower()}-2000.apkg');c=Collection(D+'/c.anki2')
for k in range(2):
    r=c.import_anki_package(ImportAnkiPackageRequest(package_path=pkg,options=ImportAnkiPackageOptions()))
    print('import',k+1,'new',len(r.log.new),'updated',len(r.log.updated),'dup',len(r.log.duplicate),'| notes',c.note_count(),'cards',c.card_count())
nm=[d.name for d in c.decks.all_names_and_ids()];print(len(nm),'decks',nm[:5],nm[-1])
print(collections.Counter(c.get_card(i).template()['name'] for i in c.find_cards('')))
m=c.media.check();print('media missing',list(m.missing)[:5],'unused',list(m.unused)[:5],'files',len(os.listdir(c.media.dir())));print('empty cards',len(c.get_empty_cards().notes))
top=f'{N} 2000';conf=c.decks.config_dict_for_deck_id(c.decks.id(top));conf['new']['perDay']=400;c.decks.update_config(conf);c.decks.select(c.decks.id(top))
q=c.sched.get_queued_cards(fetch_limit=330);seq=[(c.get_card(x.card.id).note().fields[0],c.get_card(x.card.id).template()['name'][:1]) for x in q.cards];print('order',[f'{a} [{b}]' for a,b in seq[:14]],'...',[f'{a} [{b}]' for a,b in seq[60:72]])
first={};bad=0
for i,(a,b) in enumerate(seq):
    if b in'123':first.setdefault(a,[]).append(b)
print('words whose first card is not 1:',sum(v[0]!='1' for v in first.values()),'same word twice in a row:',sum(seq[i][0]==seq[i+1][0] for i in range(len(seq)-1)))
out=[];ids=c.find_cards('')
for i in ids:
    k=c.get_card(i);o=k.render_output(browser=False);out.append(dict(key=k.note().fields[0],t=k.template()['name'],q=k.question(),a=k.answer(),snd=[len(o.question_av_tags),len(o.answer_av_tags)]))
print('unrendered',sum('{{' in v['q']+v['a'] for v in out));print('sounds',collections.Counter((v['t'],v['snd'][0]) for v in out))
json.dump(out,open(D+'/cards.json','w'));c.close()
