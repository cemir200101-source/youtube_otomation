# app.py  (SUNUCU MODU – kalıcı)
from dotenv import load_dotenv
load_dotenv()

from flask import Flask, request, jsonify
from utils.logger import log, error
from scripts.script_generator import create_script
from scripts.tts_generator import text_to_speech
from scripts.video_maker import create_video_from_audio
from scripts.uploader import upload_video

app = Flask(__name__)

@app.route("/publish")
def publish():
    try:
        topic = request.args.get("topic","Space facts")
        log("Pipeline started")

        data = create_script(topic)  # {title, description, sentences}
        tts  = text_to_speech(data["sentences"])

        video_path = create_video_from_audio(
            tts_bundle=tts,
            sentences=data["sentences"],
            title=data["title"],
            out_path="assets/videos/video.mp4"
        )

        resp = upload_video(
            file_path=video_path,
            title=data["title"],
            description=data["description"],
            tags=[]
        )
        return jsonify({"status":"ok","videoId": resp.get("id"), "title": data["title"]})
    except Exception as e:
        error(f"Pipeline error: {e}")
        return jsonify({"status":"error","error":str(e)})

if __name__ == "__main__":
    # ⚠️ Burada KESİNLİKLE publish() çağırma; sadece sunucuyu çalıştır.
    app.run(host="0.0.0.0", port=5000, debug=False)

