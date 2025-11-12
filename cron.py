# cron.py
import requests

# URL của file Hostinger
url = "https://aihubos.com/check_audit.php"


try:
    response = requests.get(url, params=params, timeout=10)
    print("✅ Gọi thành công:", response.status_code)
    print("Phản hồi:", response.text)
except Exception as e:
    print("❌ Lỗi:", e)
