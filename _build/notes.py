#!/usr/bin/env python3
"""Build the Virtual Handpan's note samples from D W's Notes.zip.

Each file is one struck tone field of a real NovaPans, recorded by D W.
Leading silence is trimmed, the peak normalised to -1 dBFS, mono 128k mp3.
Pitch is measured with a harmonic comb around equal temperament so the
browser can transpose a sample to any key at the right rate.

    python3 _build/notes.py /path/to/Notes
"""
import json, subprocess, sys, wave, pathlib, re, tempfile
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "notes"
SEMI = {n: i for i, n in enumerate(
    ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"])}

# the clean, full-level set (Sep 17 exports); the Sep 4 WAVs are very quiet
NOTES = ["A2", "A3", "A4", "A5", "B3", "B4",
         "Csharp3", "Csharp4", "Csharp5", "Csharp6",
         "D3", "D4", "D5", "E3", "E4", "E5",
         "Fsharp3", "Fsharp4", "Fsharp5",
         "Gsharp3", "Gsharp4", "Gsharp5"]


def midi_of(name):
    m = re.match(r"([A-G](?:sharp)?)(\d)", name)
    pc = m.group(1).replace("sharp", "#")
    return 12 * (int(m.group(2)) + 1) + SEMI[pc]


def decode(path):
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as t:
        wav = t.name
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(path),
                    "-ac", "1", "-ar", "44100", wav], check=True)
    w = wave.open(wav)
    x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    w.close()
    pathlib.Path(wav).unlink(missing_ok=True)
    return x, 44100


def comb_f0(x, sr, expected):
    x = (x - x.mean()) * np.hanning(len(x))
    n = 1 << 17
    sp = np.abs(np.fft.rfft(x, n))
    fr = np.fft.rfftfreq(n, 1 / sr)
    best = None
    for cents in np.arange(-60, 60.5, 0.5):
        f0 = expected * 2 ** (cents / 1200)
        s = 0.0
        for k in range(1, 7):
            f = f0 * k
            if f > sr / 2 - 100:
                break
            i = int(np.argmin(abs(fr - f)))
            s += sp[max(0, i - 3):i + 4].max()
        if best is None or s > best[1]:
            best = (f0, s)
    return best[0]


def main(src):
    src = pathlib.Path(src)
    OUT.mkdir(parents=True, exist_ok=True)
    manifest = {}
    for name in NOTES:
        f = src / (name + ".mp3")
        x, sr = decode(f)
        amp = np.abs(x)
        on = int(np.argmax(amp > max(amp.max() * 0.05, 0.005)))
        start = max(0.0, on / sr - 0.012)
        midi = midi_of(name)
        f0 = comb_f0(x[on:on + int(0.8 * sr)], sr, 440 * 2 ** ((midi - 69) / 12))
        seg = x[on:]
        peak = float(np.abs(seg).max()) or 1.0
        gain = 0.89 / peak
        # one strike only: some files carry later takes far down the file
        keep = min(len(x) / sr - start, 4.2)
        out = OUT / f"{midi}.mp3"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{start:.3f}",
                        "-t", f"{keep:.3f}", "-i", str(f), "-af",
                        f"afade=t=in:d=0.006,afade=t=out:st={max(0, keep-0.18):.2f}:d=0.18,volume={gain:.3f}",
                        "-ac", "1", "-ar", "44100", "-b:a", "128k",
                        str(out)], check=True)
        manifest[midi] = {"file": f"assets/notes/{midi}.mp3", "hz": round(f0, 2),
                          "note": name}
        print(f"{name:9s} midi {midi:3d} f0 {f0:8.2f} gain {gain:5.2f} "
              f"{out.stat().st_size // 1024} KB")
    js = "window.NP_NOTES = " + json.dumps(manifest, separators=(",", ":")) + ";\n"
    (ROOT / "js" / "notes-data.js").write_text(js)
    total = sum(p.stat().st_size for p in OUT.glob("*.mp3"))
    print(f"{len(manifest)} notes, {total/1024:.0f} KB total")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "Notes")
