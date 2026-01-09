import os
import requests
import sys

def send_telegram_report():
    # Mengambil Secret dari environment
    token = os.getenv('TELEGRAM_TOKEN')
    chat_id = os.getenv('TELEGRAM_CHAT_ID')
    
    # Deteksi Identitas Bot
    repo_full_name = os.getenv('GITHUB_REPOSITORY', 'Unknown/Unknown')
    
    if not token or not chat_id:
        print("❌ ERROR: Secret TELEGRAM_TOKEN atau TELEGRAM_CHAT_ID tidak ditemukan!")
        print("Pastikan Secret di level Organisasi diatur ke 'All Repositories'.")
        sys.exit(1)

    message = (
        f"✅ <b>UNIT BERHASIL TERHUBUNG</b>\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"🤖 <b>Bot ID:</b> {repo_full_name.split('/')[0]}\n"
        f"📁 <b>Repo:</b> {repo_full_name.split('/')[1]}\n"
        f"📡 <b>Status:</b> Online & Siap Perintah\n"
        f"━━━━━━━━━━━━━━━━━━━━"
    )

    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": message,
        "parse_mode": "HTML"
    }

    try:
        response = requests.post(url, json=payload, timeout=10)
        if response.status_code == 200:
            print(f"🚀 Laporan Telegram Berhasil Terkirim dari {repo_full_name}!")
        else:
            print(f"❌ Gagal kirim! Kode Status: {response.status_code}")
            print(f"Respon API: {response.text}")
    except Exception as e:
        print(f"❌ Terjadi kesalahan jaringan: {e}")

if __name__ == "__main__":
    send_telegram_report()
