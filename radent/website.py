import time
import urllib.request
import urllib.error
from .ui import heading, ask, GREEN, RED

def run():
    heading("WEBSITE CHECKER")
    url = ask("Masukkan URL (contoh https://example.com)")
    if not url:
        print("URL kosong.")
        return
    if not url.startswith(("http://", "https://")):
        url = "https://" + url
    request = urllib.request.Request(url, headers={"User-Agent": "RADENT-Multi-Tools/1.0"})
    start = time.perf_counter()
    try:
        with urllib.request.urlopen(request, timeout=12) as response:
            elapsed = (time.perf_counter() - start) * 1000
            print(f"{GREEN}Status: ONLINE{GREEN}")
            print("HTTP:", response.status)
            print("URL akhir:", response.geturl())
            print(f"Waktu respons: {elapsed:.0f} ms")
    except urllib.error.HTTPError as exc:
        elapsed = (time.perf_counter() - start) * 1000
        print(f"{RED}Server merespons dengan HTTP {exc.code}{RED}")
        print(f"Waktu: {elapsed:.0f} ms")
    except Exception as exc:
        print(f"{RED}Tidak dapat mengakses website: {exc}")
    print("Gunakan hanya untuk pemeriksaan website yang boleh kamu akses.")
