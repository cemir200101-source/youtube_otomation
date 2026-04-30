==========================================
YouTube Automation (Windows, Local) - README
==========================================

Bu paket Windows üzerinde yerel çalıştırma içindir.

# 0) Önkoşullar
- Python 3.10+
- FFmpeg kurulu olmalı (moviepy ihtiyaç duyar).
  * Kolay kurulum: https://www.gyan.dev/ffmpeg/builds/ (ffmpeg-git-essentials.zip indir, bin klasörünü PATH'e ekle)
- YouTube OAuth client_secret.json dosyan (Google Cloud Console'dan)
  * Bu dosyayı `credentials/client_secret.json` olarak kaydet

# 1) Hızlı Başlangıç
1. ZIP'i çıkar.
2. `start_setup.bat` dosyasını ÇİFT TIKLA:
   - Sanal ortam kurar
   - Gerekli paketleri kurar
3. `.env.example` dosyasını `.env` olarak kopyala ve doldur:
   - OPENAI_API_KEY=sk-...
   - TELEGRAM_BOT_TOKEN=12345:ABC...
   - SERVICE_URL=http://127.0.0.1:5000
4. FFmpeg kurulu değilse kur (bkz. yukarıdaki link).

# 2) Çalıştırma
- 1. Terminal (Flask servis): `run_app.bat` (çift tık)
- 2. Terminal (Telegram bot): `run_bot.bat` (çift tık)
- Telefonundan Telegram'da botuna `/start` ve ardından `/publish Space facts` yaz.

# 3) İlk kez YouTube OAuth token alma
- `publish` işlemi sırasında konsolda bir URL verebilir; tarayıcıda açıp Google hesabınla izin ver, kodu geri konsola gir.
- Oluşan token dosyası `credentials/` içinde saklanır.

# 4) Önemli Notlar
- `assets/images/` içine en az 1 adet .jpg/.png ekle.
- ElevenLabs kullanmazsan metin okuma gTTS ile yapılır.
- Üretilen videolar `assets/videos/` altına kaydedilir.

# 5) Yaygın Hatalar
- "MoviePy: no ffmpeg": FFmpeg kur ve PATH'e ekle.
- "OPENAI_API_KEY missing": .env dosyasını doldur, sonra terminali yeniden aç.
- "YouTube InstalledAppFlow requires interaction": İlk token oluşturma sırasında çıkan URL'yi takip et.

İyi otomasyonlar! 🚀