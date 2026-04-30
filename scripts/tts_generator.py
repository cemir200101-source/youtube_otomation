import os
from gtts import gTTS
from utils.logger import log, error

OUT_DIR = "assets/audio"

def text_to_speech(sentences):
    """
    sentences: list[str]
    returns: {"parts": [audio_path,...], "durations": [sec,...], "total": sec}
    """
    os.makedirs(OUT_DIR, exist_ok=True)
    parts, durs = [], []
    for idx, line in enumerate(sentences, start=1):
        try:
            tts = gTTS(text=line, lang="en")
            path = os.path.join(OUT_DIR, f"part_{idx:02}.mp3")
            tts.save(path)
            # süreyi kaba tahmin et (gTTS'te doğrudan yok, 150 wpm ≈ 10 char/s)
            est = max(1.2, len(line) / 13.0)
            parts.append(path); durs.append(est)
        except Exception as e:
            error(f"gTTS failed ({idx}): {e}")
            continue
    total = sum(durs)
    log(f"TTS via gTTS, {len(parts)} parts, ~{total:.1f}s")
    return {"parts":parts, "durations":durs, "total":total}
