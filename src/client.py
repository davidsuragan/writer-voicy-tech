import requests
import os
import time
from src import config

class VoicyClient:
    def __init__(self):
        self.api_url = config.API_BASE_URL
        self.headers = config.HEADERS

    def upload_audio(self, file_path):
        if not os.path.exists(file_path):
            print(f"❌ Файл табылмады: {file_path}")
            return None

        print(f"🚀 Жүктелуде: {file_path}...")
        try:
            with open(file_path, 'rb') as f:
                files = {'audio': (os.path.basename(file_path), f, 'audio/mpeg')}
                response = requests.post(f"{self.api_url}/records", headers=self.headers, files=files, timeout=config.TIMEOUT)

            if response.status_code != 200:
                print(f"❌ Қате (Upload): {response.status_code}")
                return None

            record_id = response.json().get('id')
            print(f"✅ Жүктелді. ID: {record_id}")
            return record_id
        except Exception as e:
            print(f"❌ Қате (Upload): {e}")
            return None

    def get_text(self, record_id):
        print(f"⏳ Мәтінді алу (ID: {record_id})...")
        try:
            segments_res = requests.get(f"{self.api_url}/records/{record_id}/segments", headers=self.headers, timeout=config.TIMEOUT)
            
            if segments_res.status_code == 200:
                segments = segments_res.json()
                if segments:
                    text = " ".join([s.get('formatted_text', s.get('text', '')) for s in segments])
                    if text.strip():
                        return text
            
            print("❌ Мәтін әлі дайын емес немесе алынбады.")
            return None
        except Exception as e:
            print(f"❌ Қате (Get Text): {e}")
            return None

    def stt(self, file_path):
        record_id = self.upload_audio(file_path)
        if not record_id:
            return None

        print("⏳ Мәтінді күту...")
        for _ in range(20):
            time.sleep(3)
            text = self.get_text(record_id)
            if text:
                return text
        
        return None
