"""How much running text do the N most common word forms cover, by language?
pip install wordfreq; python word_coverage.py en es hi ta
Counts exact word forms (walk, walked = 2), mixed spoken and written sources, so read it as a comparison between languages."""
import sys
from wordfreq import top_n_list, word_frequency
N = [1000, 2000, 5000, 10000]
print('lang', *N)
for lang in sys.argv[1:] or 'en es hi bn ta'.split():
    f = [word_frequency(w, lang) for w in top_n_list(lang, max(N))]
    print(lang, *(f'{100 * sum(f[:n]):.0f}%' for n in N))
