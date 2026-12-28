# Malayalam script package

For someone who speaks Malayalam, reads Hindi, and has never learned the script.

- `course/index.html`: the course. One file, works offline in any browser. Twelve lessons, stroke tracing, audio, quizzes and a letter chart.
- `malayalam-script.apkg`: the Anki deck. 623 cards in 13 subdecks that match the lessons.

## How to use them

1. Do one lesson in the course. Trace each letter, then write it on paper.
2. Import the `.apkg` (Anki: File, Import) and study from the top deck, "Malayalam script". The lessons come in order.
3. Set 15–20 new cards a day. In deck options turn on FSRS and leave desired retention at 0.90.
4. Reviews first, new cards second. If a day gets heavy, lower the new cards rather than skipping reviews.

At 20 new cards a day the deck lasts about a month. By the end of lesson 8 you know 85% of the symbols on an average page.

| Cards | Number | What you do |
|---|---|---|
| Letter, read | 103 | See the letter, say the sound |
| Letter, write | 103 | Hear and see the sound, write the letter |
| Word, read | 246 | Read it aloud, check with the audio |
| Word, dictation | 96 | Listen and write |
| Look-alikes | 37 | Tell similar letters apart |
| Sentences | 38 | Read a real sentence, then hear a person say it |

## What to be careful about

- Single words use computer voices, checked by speech recognition rather than by a person. Speech recognition is weak on single words, so treat that check as rough. Where the main voice was misheard and a second voice was heard exactly right, the second voice was used (16 words). If a clip disagrees with your family, trust your family.
- "History" notes are sourced. "Picture it" notes are memory tricks written for this course.
- Most history sources were read through search extracts, not in full. The course's Sources page says which.
- Stroke order follows the Nupuram typeface. Other people may write some letters differently.

## Rebuild

`src/data.py` holds all the content. Change it, then from `src/`:

```
npm i @fontsource/{noto-sans-malayalam,manjari,chilanka,noto-sans-brahmi,noto-sans-grantha,noto-sans-devanagari}
pip install genanki fonttools brotli
python build_course.py node_modules/@fontsource
python build_deck.py node_modules/@fontsource
```

Card IDs are fixed, so importing a rebuilt deck updates your cards and keeps your progress.

## Credits

- Pen paths: Nupuram typeface, Santhosh Thottingal / SMC (MIT)
- Sentence recordings: SMC Malayalam Speech Corpus (CC BY-SA 4.0), trimmed and levelled; the clips stay under that licence
- Fonts: Noto, Manjari, Chilanka (SIL OFL)
- Word audio: Piper text to speech, voices Arjun and Meera; 16 words by AI4Bharat Indic-TTS (MIT)
