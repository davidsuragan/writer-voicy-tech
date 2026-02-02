HOST = "https://writer.voicy.tech"
API_BASE_URL = f"{HOST}/api/my"

SESSION_ID = "your_session_id_here"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36",
    "Accept": "*/*",
    "Origin": HOST,
    "Referer": f"{HOST}/",
    "Cookie": f"session={SESSION_ID}"
}

TIMEOUT = 30
OUTPUT_FILE = "result.txt"
