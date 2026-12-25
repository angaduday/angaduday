import subprocess, struct, json, os, tempfile, urllib.request

BARS = 120
urls = [
    "https://res.cloudinary.com/dd2lkuurc/video/upload/v1773823047/Anna_Theme_gkip68.mp3",
    "https://res.cloudinary.com/dd2lkuurc/video/upload/v1773823047/Bartan_Fight_kngevs.wav",
    "https://res.cloudinary.com/dd2lkuurc/video/upload/v1773823046/Don_t_Call_Me_A_Loser_cpzkpb.wav",
    "https://res.cloudinary.com/dd2lkuurc/video/upload/v1773823050/Jungle_Body_Burning_tu4gco.wav",
    "https://res.cloudinary.com/dd2lkuurc/video/upload/v1773823048/Post_Kill_yudqyq.wav",
    "https://res.cloudinary.com/dd2lkuurc/video/upload/v1773823035/Celebration_Theme_hmokwg.wav",
    "https://res.cloudinary.com/dd2lkuurc/video/upload/v1773823035/Google_Gemini_Theme_Track_Complete_sgmvma.wav",
    "https://res.cloudinary.com/dd2lkuurc/video/upload/v1773833878/Celebration_Theme_un4yv2.mp3",
    "https://res.cloudinary.com/dd2lkuurc/video/upload/v1773833879/Cold_Open_Roast_Battle_v3_u4peiz.mp3",
    "https://res.cloudinary.com/dd2lkuurc/video/upload/v1773833879/Google_Play_Live_India_Event_2023_Theme_Music_fef7at.mp3",
    "https://res.cloudinary.com/dd2lkuurc/video/upload/v1773833879/Loser_theme_axkvqy.mp3",
]

results = {}
tmpdir = tempfile.mkdtemp()

for url in urls:
    fname = url.rsplit("/", 1)[1]
    local = os.path.join(tmpdir, fname)
    print(f"Downloading {fname}...", flush=True)
    try:
        urllib.request.urlretrieve(url, local)
    except Exception as e:
        print(f"  FAILED: {e}")
        results[url] = None
        continue

    raw = local + ".raw"
    r = subprocess.run(
        ["ffmpeg", "-y", "-i", local, "-ac", "1", "-f", "f32le", "-ar", "22050", raw],
        capture_output=True
    )
    if r.returncode != 0:
        print(f"  DECODE FAILED")
        results[url] = None
        continue

    with open(raw, "rb") as f:
        data = f.read()
    n_samples = len(data) // 4
    samples = struct.unpack(f"<{n_samples}f", data)

    step = max(1, n_samples // BARS)
    peaks = []
    for i in range(BARS):
        start = i * step
        end = min(start + step, n_samples)
        chunk = samples[start:end]
        peak = max(abs(s) for s in chunk) if chunk else 0
        peaks.append(round(peak, 4))

    mx = max(peaks) if peaks else 1
    if mx > 0:
        peaks = [round(p / mx, 3) for p in peaks]

    results[url] = peaks
    print(f"  OK: {len(peaks)} peaks")
    os.remove(local)
    os.remove(raw)

os.rmdir(tmpdir)

outpath = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".peaks.json")
with open(outpath, "w") as f:
    json.dump(results, f)
print(f"\nDone. {sum(1 for v in results.values() if v)} of {len(urls)} extracted.")
print(f"Saved to {outpath}")
