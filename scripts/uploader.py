import os
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from google_auth_oauthlib.flow import InstalledAppFlow
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from utils.logger import log, error

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]
CLIENT_SECRETS_FILE = "credentials/client_secret.json"
TOKEN_FILE = "credentials/token.json"

def get_authenticated_service():
    creds = None

    # 1) Daha önce alınmış token varsa yükle
    if os.path.exists(TOKEN_FILE):
        try:
            creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)
        except Exception:
            creds = None

    # 2) Token yoksa veya geçersizse yenile / yeniden al
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                CLIENT_SECRETS_FILE, SCOPES
            )
            # run_console yerine run_local_server kullan
            creds = flow.run_local_server(port=0, prompt='consent')

        # 3) Token'ı kaydet (tekrar sormasın)
        os.makedirs(os.path.dirname(TOKEN_FILE), exist_ok=True)
        with open(TOKEN_FILE, 'w', encoding='utf-8') as f:
            f.write(creds.to_json())

    youtube = build("youtube", "v3", credentials=creds)
    log('YouTube authenticated')
    return youtube

def upload_video(file_path, title, description, tags=None, categoryId='22', privacyStatus='public'):
    try:
        youtube = get_authenticated_service()
        body = {
            'snippet': {
                'title': title,
                'description': description,
                'tags': tags or [],
                'categoryId': categoryId
            },
            'status': {'privacyStatus': privacyStatus}
        }
        media = MediaFileUpload(file_path, chunksize=-1, resumable=True)
        request = youtube.videos().insert(
            part=','.join(body.keys()),
            body=body,
            media_body=media
        )
        response = None
        while response is None:
            status, response = request.next_chunk()
            if status:
                log(f"Upload progress: {int(status.progress() * 100)}%")
        log('Upload completed')
        return response
    except Exception as e:
        error(f'Upload failed: {e}')
        raise
