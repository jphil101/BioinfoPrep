"""Trim, level and encode clips to course/audio: wNNN.mp3 (synthetic words) and sNN.mp3 (human sentences).
Usage: python encode_audio.py <word wavs> <sentence wavs>"""
import sys, subprocess, concurrent.futures as cf
from pathlib import Path
OUT = Path(__file__).resolve().parent.parent / 'course' / 'audio'
TRIM = "silenceremove=start_periods=1:start_threshold=-48dB:start_silence=0.06,areverse,silenceremove=start_periods=1:start_threshold=-48dB:start_silence=0.12,areverse,loudnorm=I=-17:TP=-2,adelay=60,apad=pad_dur=0.12"
def enc(a):
    src, dst = a
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-af', TRIM, '-ac', '1', '-ar', '24000', '-b:a', '40k', '-map_metadata', '-1', dst], check=True)
jobs = [(f, OUT / f'w{f.stem}.mp3') for f in sorted(Path(sys.argv[1]).glob('[0-9]*.wav'))]
jobs += [(f, OUT / f's{f.stem}.mp3') for f in sorted(Path(sys.argv[2]).glob('[0-9]*.wav'))]
with cf.ThreadPoolExecutor(4) as ex: list(ex.map(enc, jobs))
print(len(jobs), 'clips', sum(f.stat().st_size for f in OUT.glob('*.mp3')) // 1024, 'KB')
