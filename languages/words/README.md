# 2,000 words in Tamil, Telugu, Kannada and German

Four Anki decks and one web tool. Everything assumes you start from zero.

| File | What it is |
|---|---|
| `tamil-2000.apkg`, `telugu-2000.apkg`, `kannada-2000.apkg`, `german-2000.apkg` | Anki decks. Import with File, Import. |
| `tool/` | The Four languages lab, a web tool for listening, letters, sounds, video checks and progress. |
| `src/` | The word lists, the sentences and the scripts that build everything. |

## The decks

Each deck has 2,000 words, sorted by how useful they are, in blocks of 100. Every word has audio, and almost every word has one or two short everyday sentences, also with audio.

| Card | You see or hear | You recall |
|---|---|---|
| 1 Understand | The word | The meaning |
| 2 Listen | Only the sound | The meaning |
| 3 Say | The meaning | The word, out loud |
| 4 Sentence by ear | A spoken sentence | What it says |

- A word's cards arrive in that order, so "Say" comes after you can already recognise it.
- To switch one kind off, open Browse, filter by card type, select all and suspend.
- Importing a newer version of a deck updates the cards and keeps your progress. I tested this in Anki.
- The three Indian decks open with a Letters subdeck: 62 signs for Tamil, 88 each for Telugu and Kannada. Each sign stands beside the matching Malayalam and Hindi letter.
- Tamil words show the written form and, where it differs, what people say.

## The tool

Open https://claude.ai/artifact/EJ7TThHv1fdMscdJ9P8h4j (private to its owner), or serve the folder yourself: `python3 -m http.server -d tool`, then go to `localhost:8000`.

| Tab | What it does |
|---|---|
| Words | Search, play and mark the 2,000 words. It shows how much ordinary speech your known words cover, and saves or loads a progress backup. |
| Listen | Sentences without text. Guess the meaning, rebuild the sentence word by word, or record yourself next to the voice. It can pick only sentences with at most one or two new words. |
| Letters | Trace each sign, then a quiz by ear. For German this tab is Sounds: pairs such as *schon* and *schön*, in several voices. |
| Check a video | Paste a transcript or open a subtitle file. It shows how many of the words you know and which ones to learn first. |
| Family | One meaning in all three Indian languages and Malayalam, with shared roots marked. |
| Endings | The small endings that carry most of the grammar, written and spoken. |
| Library | Beginner and native material, plus searches by topic in each language. |
| Ear test | Mark the words you missed in a clip, and follow your score over time. |

Progress is saved in the browser, and in the artifact's private store when the tool runs as the artifact. To move it to another device or to the LanguageLab website, open **Words**, then **Back up or move your progress**. `?l=ta` in the address opens the tool in that language (`de`, `ta`, `te`, `kn`).

## What the 2,000 words cover

Counted on real text, with the common endings included:

| Language | Covered | Counted on |
|---|---|---|
| German | 87% | Film and series subtitles |
| Tamil | 75% | Film and series subtitles |
| Telugu | 70% | Film and series subtitles |
| Kannada | 50% | News and travel-guide sentences (FLEURS), because I found no open subtitle collection of a useful size |

The Kannada figure is low mostly because that text is formal. Everyday speech should be easier, but I could not measure it.

## What to be careful about

- **No native speaker has checked this.** The Indian word lists, meanings and sentences, and the German example sentences, were written with AI help. I checked them against dictionaries and real text where possible, and corrected what I found.
- I looked every word up in the real text I had (subtitles, news and assistant commands). 169 of the Tamil words, 283 of the Telugu and 341 of the Kannada did not turn up in the form shown. Many are ordinary verbs, such as Tamil *varu* (to come), that are listed in a dictionary form people rarely use on its own. Others I could not confirm this way.
- Voices are computer voices. I checked every clip with speech recognition, recorded the weak ones again and kept the best take. About 325 of the 13,480 Indian-language clips still could not be confirmed, mostly one-syllable words and single letters. If a relative says a word differently, trust them.
- Word order for the three Indian languages is a blend of real frequency counts and how common each meaning is across languages. Everyday words were moved up by hand, so ranks are approximate. About 20 words in each of the three have no example sentence. Every German word has at least one.
- "You already know" notes come only from the sources below. A word without a note may still be related. I went through every Malayalam and Hindi note by hand. I dropped old words nobody uses today, put misspellings right, and added "but there it means ..." where the Malayalam word has moved to another meaning (Tamil *nāṟkāli* is a chair, Malayalam *nālkkāli* is a four-legged animal).
- Library links came from web search and could not be opened from here. Some may have moved.

## Sources and licences

| Used for | Source | Licence |
|---|---|---|
| Word counts | FrequencyWords, from OpenSubtitles 2018 | CC BY-SA 4.0 |
| Kannada counts, checks | FLEURS (Google) | CC BY 4.0 |
| Checking word forms | MASSIVE 1.1 (Amazon) | CC BY 4.0 |
| Checking word forms | WMT24++ (Google) | Apache 2.0 |
| German nouns | german-nouns | CC BY-SA 4.0 |
| German verbs | german-verbs-dict | Apache 2.0 |
| German meanings | Ding dictionary (TU Chemnitz) | GPL |
| English relatives | CogNet (Batsuren, Bella and Giunchiglia, ACL 2019, P19-1302) | CC BY-NC-SA 4.0 |
| English relatives | IE-CoR | CC BY 4.0 |
| Hindi and Malayalam relatives | IndoWordNet (IIT Bombay) | CC BY-NC-SA 4.0 |
| Dravidian roots | Burrow and Emeneau, *A Dravidian Etymological Dictionary* | Cited by entry number |
| Kannada meanings | Alar (V. Krishna) | ODbL |
| Tamil, Telugu, Kannada voices | AI4Bharat Indic-TTS | MIT |
| German voices | Piper: Thorsten, Kerstin, Ramona, Karlsson, Eva K | CC0 and M-AILABS terms |

CogNet and IndoWordNet allow non-commercial use only, so treat the decks and the tool as personal study material.

## Rebuild

```
python3 src/make_dr.py <jobs dir>                 # word data and audio job lists
python3 src/build_decks.py ta <audio dir> <node_modules/@fontsource>
python3 src/make_tool.py <audio root> <FrequencyWords content/2018>
python3 src/check_deck.py Tamil <scratch dir>     # imports into a real Anki collection and tests it
```
