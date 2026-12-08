"""Generate a voiceover with Kokoro (open-source TTS, runs locally).

Step 1 - lines -> one WAV per line + durations:
    python3 voiceover.py lines script.json [--voice af_heart] [--speed 1.05]
    script.json: [{"id": "hook", "text": "Worried about screen time?"}, ...]
    -> vo/<id>.wav and vo/durations.json  (use the durations to time your scenes)

Step 2 - place the lines on the timeline -> one track:
    python3 voiceover.py place timing.json total_seconds
    timing.json: {"hook": 0.25, "twist": 4.3, ...}   (start time of each line, seconds)
    -> vo/vo.wav

Good voices: af_heart (warm female, default), af_bella (bright female), am_michael (calm male),
am_fenrir (energetic male), bf_emma (British female). Use speed 1.0-1.1.
Model files (~350 MB) are downloaded from GitHub on first use into ~/.kokoro.
"""
import json, os, subprocess, sys
import numpy as np

KDIR = os.path.expanduser("~/.kokoro")
URL = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/"

def ensure():
    try:
        import kokoro_onnx, soundfile  # noqa
    except ImportError:
        subprocess.run([sys.executable, "-m", "pip", "install", "--break-system-packages", "-q", "kokoro-onnx", "soundfile"], check=True)
    os.makedirs(KDIR, exist_ok=True)
    for f in ["kokoro-v1.0.onnx", "voices-v1.0.bin"]:
        p = f"{KDIR}/{f}"
        if not os.path.exists(p) or os.path.getsize(p) < 1_000_000:
            subprocess.run(["curl", "-sL", "-o", p, URL+f], check=True)

def lines(script, voice="af_heart", speed=1.05):
    ensure()
    import soundfile as sf
    from kokoro_onnx import Kokoro
    k = Kokoro(f"{KDIR}/kokoro-v1.0.onnx", f"{KDIR}/voices-v1.0.bin")
    os.makedirs("vo", exist_ok=True); dur = {}
    for item in json.load(open(script)):
        s, sr = k.create(item["text"], voice=voice, speed=speed, lang="en-us")
        sf.write(f"vo/{item['id']}.wav", s, sr); dur[item["id"]] = round(len(s)/sr, 2)
    json.dump(dur, open("vo/durations.json", "w"), indent=1); print(json.dumps(dur))

def place(timing, total):
    import soundfile as sf
    total = float(total); tm = json.load(open(timing)); sr = 24000
    out = np.zeros(int(total*sr))
    for k, t in tm.items():
        s, sr2 = sf.read(f"vo/{k}.wav"); i = int(t*sr); j = min(len(out), i+len(s))
        out[i:j] += s[:j-i]
        print(f"{k}: {t:.2f} -> {t+len(s)/sr:.2f}s")
    sf.write("vo/vo.wav", out, sr)

if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "lines":
        voice = a[a.index("--voice")+1] if "--voice" in a else "af_heart"
        speed = float(a[a.index("--speed")+1]) if "--speed" in a else 1.05
        lines(a[1], voice, speed)
    elif a[0] == "place": place(a[1], a[2])
