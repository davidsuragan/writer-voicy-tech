from src.client import VoicyClient
import sys
import os

def main():
    client = VoicyClient()
    audio_file = sys.argv[1] if len(sys.argv) > 1 else "test.mp3"
    
    if not os.path.exists(audio_file):
        print(f"⚠️ {audio_file} табылмады.")
        return

    record_id = client.upload_audio(audio_file)
    if record_id:
        with open("last_id.txt", "w") as f:
            f.write(str(record_id))
        print(f"💡 ID 'last_id.txt' файлына сақталды. Енді 'python get_text.py' бұйрығын қосыңыз.")

if __name__ == "__main__":
    main()
