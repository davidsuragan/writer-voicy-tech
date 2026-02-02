from src.client import VoicyClient
from src import config
import os
import sys

def main():
    client = VoicyClient()
    
    record_id = sys.argv[1] if len(sys.argv) > 1 else None
    
    if not record_id and os.path.exists("last_id.txt"):
        with open("last_id.txt", "r") as f:
            record_id = f.read().strip()
            
    if not record_id:
        print("❌ Record ID табылмады. 'upload.py' іске қосыңыз немесе ID-ді аргумент ретінде беріңіз.")
        return

    text = client.get_text(record_id)
    if text:
        print("\n--- ДАЙЫН МӘТІН ---")
        print(text)
        
        with open(config.OUTPUT_FILE, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"\n✅ Мәтін '{config.OUTPUT_FILE}' файлына сақталды.")
    else:
        print("\n⏳ Мәтін әлі дайын емес. Біраз уақыттан кейін қайтадан тексеріңіз.")

if __name__ == "__main__":
    main()
