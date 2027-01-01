from pathlib import Path
import shutil
from .ui import heading, ask, GREEN, YELLOW

def organize_files():
    heading("FILE ORGANIZER (LOKAL)")
    folder = Path(ask("Folder yang ingin dirapikan", str(Path.home() / "Downloads"))).expanduser()
    if not folder.exists() or not folder.is_dir():
        print("Folder tidak ditemukan.")
        return
    categories = {
        "Gambar": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp"},
        "Dokumen": {".pdf", ".doc", ".docx", ".txt", ".rtf", ".odt"},
        "Video": {".mp4", ".mkv", ".mov", ".webm"},
        "Audio": {".mp3", ".wav", ".m4a", ".ogg"},
        "Arsip": {".zip", ".rar", ".7z", ".tar", ".gz"},
    }
    plan = []
    for item in folder.iterdir():
        if item.is_file():
            target_name = next((name for name, exts in categories.items()
                                if item.suffix.lower() in exts), "Lainnya")
            plan.append((item, folder / target_name / item.name))
    if not plan:
        print("Tidak ada file untuk dipindahkan.")
        return
    print(f"\nDitemukan {len(plan)} file. Contoh rencana:")
    for src, dst in plan[:12]:
        print(f"  {src.name}  →  {dst.parent.name}/")
    if ask("Lanjutkan pemindahan? (y/n)", "n").lower() != "y":
        print("Dibatalkan; tidak ada file yang diubah.")
        return
    moved = 0
    for src, dst in plan:
        dst.parent.mkdir(exist_ok=True)
        if dst.exists():
            print(f"Lewati (nama sudah ada): {src.name}")
            continue
        shutil.move(str(src), str(dst))
        moved += 1
    print(f"{GREEN}Selesai. {moved} file dipindahkan.{YELLOW} File duplikat tidak ditimpa.")

def run():
    heading("LOCAL AUTOMATION")
    print("1. Rapikan file berdasarkan tipe")
    print("2. Tampilkan lokasi folder kerja")
    choice = ask("Pilih", "1")
    if choice == "1":
        organize_files()
    elif choice == "2":
        print("Folder kerja:", Path.cwd())
    else:
        print("Pilihan tidak tersedia.")
