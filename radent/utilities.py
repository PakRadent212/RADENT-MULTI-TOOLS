from datetime import datetime
from pathlib import Path
from .ui import heading, ask

def run():
    heading("MULTI TOOLS / UTILITIES")
    print("1. Catatan cepat")
    print("2. Info waktu dan sistem")
    print("3. Hitung ukuran file")
    choice = ask("Pilih", "1")
    if choice == "1":
        note = ask("Isi catatan")
        if note:
            folder = Path("radent_output")
            folder.mkdir(exist_ok=True)
            file = folder / "catatan.txt"
            with file.open("a", encoding="utf-8") as f:
                f.write(f"[{datetime.now().isoformat(timespec='minutes')}] {note}\n")
            print("Catatan tersimpan di", file.resolve())
    elif choice == "2":
        import platform
        print("Waktu lokal:", datetime.now().astimezone().isoformat(timespec="seconds"))
        print("Python:", platform.python_version())
        print("Sistem:", platform.system(), platform.release())
    elif choice == "3":
        path = Path(ask("Path file")).expanduser()
        if path.is_file():
            print(f"Ukuran: {path.stat().st_size:,} byte")
        else:
            print("File tidak ditemukan.")
    else:
        print("Pilihan tidak tersedia.")
