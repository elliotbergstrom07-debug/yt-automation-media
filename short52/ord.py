# Ordtider med faster-whisper: python3 ord.py rost.wav ord.json
import sys,json
from faster_whisper import WhisperModel
s,_=WhisperModel("small.en",compute_type="int8").transcribe(sys.argv[1],word_timestamps=True)
w=[(float(x.start),float(x.end),x.word.strip()) for q in s for x in q.words]
json.dump(w,open(sys.argv[2],'w'));print(' '.join(f'{i}:{a[2]}@{a[0]:.2f}' for i,a in enumerate(w)))
