# usage: python transcribe.py audio.m4a out.txt [model]
import sys
from faster_whisper import WhisperModel
a, out = sys.argv[1], sys.argv[2]
model = sys.argv[3] if len(sys.argv) > 3 else "large-v3-turbo"
m = WhisperModel(model, device="cpu", compute_type="int8", cpu_threads=6)
segs, info = m.transcribe(a, language="ja", vad_filter=True, beam_size=1)
buf = {}
with open(out + ".raw", "w") as raw:
    for s in segs:
        raw.write(f"{s.start:.1f}\t{s.text}\n"); raw.flush()
        buf.setdefault(int(s.start) // 30 * 30, []).append(s.text.strip())
with open(out, "w") as f:
    for k in sorted(buf):
        f.write(f"[{k//60:02d}:{k%60:02d}] {''.join(buf[k])}\n")
print("done")
