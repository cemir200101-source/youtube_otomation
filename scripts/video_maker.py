import os, random, math

# ffmpeg yolu garanti
import imageio_ffmpeg
os.environ["IMAGEIO_FFMPEG_EXE"] = imageio_ffmpeg.get_ffmpeg_exe()

from moviepy import ImageClip, AudioFileClip, concatenate_videoclips, CompositeAudioClip
from utils.logger import log, error

IMG_DIR   = "assets/images"
MUSIC_PTH = "assets/music/bg.mp3"   # var ise karıştırırız
VIDEO_OUT = "assets/videos/video.mp4"
SRT_OUT   = "assets/videos/subtitles.srt"

def _pick_images(n):
    files = [os.path.join(IMG_DIR, f) for f in os.listdir(IMG_DIR)
             if f.lower().endswith((".jpg",".jpeg",".png"))]
    if not files:
        raise FileNotFoundError("No images in assets/images")
    if len(files) < n:
        # azsa tekrar kullan
        files = (files * (math.ceil(n/len(files))))[:n]
    random.shuffle(files)
    return files[:n]

def _ken_burns(img_path, dur, w=1280):
    # Hafif zoom-in + sağa pan
    def zoom(t):  # 0 -> 1.05
        return 1.0 + 0.05*(t/dur)
    clip = (
        ImageClip(img_path)
        .with_duration(dur)
        .resized(lambda t: zoom(t))
    )
    # genişlik sabitle
    clip = clip.resized(width=w)
    return clip

def _write_srt(sentences, durs):
    def to_ts(sec):
        ms = int((sec - int(sec))*1000)
        s  = int(sec) % 60
        m  = (int(sec)//60) % 60
        h  = int(sec)//3600
        return f"{h:02}:{m:02}:{s:02},{ms:03}"
    t = 0.0
    lines = []
    for i,(txt,d) in enumerate(zip(sentences,durs), start=1):
        start, end = to_ts(t), to_ts(t+d)
        lines.append(f"{i}\n{start} --> {end}\n{txt}\n")
        t += d
    os.makedirs(os.path.dirname(SRT_OUT), exist_ok=True)
    with open(SRT_OUT,"w",encoding="utf-8") as f:
        f.write("\n".join(lines))
    return SRT_OUT

def create_video_from_audio(tts_bundle, sentences, title="Title", out_path=VIDEO_OUT):
    """
    tts_bundle: {"parts":[mp3...], "durations":[sec...], "total":sec}
    sentences : list[str]
    """
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        parts   = tts_bundle["parts"]
        durs    = tts_bundle["durations"]
        images  = _pick_images(len(parts))

        # sahneleri kur
        vclips = []
        aclips = []
        for img, mp3, dur in zip(images, parts, durs):
            a = AudioFileClip(mp3)
            v = _ken_burns(img, a.duration)  # gerçek ses süresi varsa onu kullan
            vclips.append(v)
            aclips.append(a)

        # video & ses birleştir
        video = concatenate_videoclips(vclips, method="chain")
        narration = concatenate_videoclips([], method="chain")  # placeholder
        # MoviePy 2.x’te ses kompoziti:
        full_voice = aclips[0]
        for extra in aclips[1:]:
            full_voice = full_voice.append(extra)

        # arka plan müzik (varsa)
        if os.path.exists(MUSIC_PTH):
            bg = AudioFileClip(MUSIC_PTH).volumex(0.18)  # ~ -15/-18dB
            # ses uzunluğunu videoya kırp
            if bg.duration > full_voice.duration:
                bg = bg.subclipped(0, full_voice.duration)
            final_audio = CompositeAudioClip([full_voice, bg])
        else:
            final_audio = full_voice

        video = video.with_audio(final_audio)

        # dışa aktar
        video.write_videofile(out_path, fps=24, codec="libx264", audio_codec="aac")
        _write_srt(sentences, durs)
        log("Video created (multi-scene with music & srt)")
        return out_path
    except Exception as e:
        error(f"Video creation failed: {e}")
        raise


