from .ui import heading, ask, GREEN, RESET

def run():
    heading("AI PROMPT GENERATOR")
    print("1. Prompt gambar")
    print("2. Prompt image-to-video")
    print("3. Storyboard affiliate 10 detik")
    choice = ask("Pilih jenis", "1")
    subject = ask("Nama produk/objek", "produk pilihan")
    style = ask("Gaya visual", "realistis, premium, natural soft lighting")
    ratio = ask("Rasio", "9:16")
    detail = ask("Detail yang wajib dipertahankan", "bentuk, warna, logo, dan kemasan asli")

    if choice == "1":
        result = (f"Buat gambar {subject}. Gaya: {style}. Komposisi profesional, "
                  f"fokus jelas pada objek, tekstur realistis, pencahayaan seimbang, "
                  f"rasio {ratio}. Pertahankan {detail}. Jangan menambahkan teks atau "
                  "elemen yang tidak diminta.")
    elif choice == "2":
        result = (f"Animasikan {subject} menjadi video singkat yang halus. "
                  f"Gaya {style}. Gerakan kamera stabil dan natural, gerakan objek "
                  f"masuk akal, tanpa perubahan bentuk atau detail. Pertahankan {detail}. "
                  f"Rasio {ratio}. Hindari flicker, distorsi, objek tambahan, dan gerakan patah.")
    elif choice == "3":
        result = (f"STORYBOARD AFFILIATE 10 DETIK — {subject}\n"
                  "0–2 dtk: tampilkan produk secara utuh.\n"
                  "2–5 dtk: close-up fitur dan detail utama.\n"
                  "5–8 dtk: tunjukkan penggunaan/manfaat secara wajar.\n"
                  "8–10 dtk: hero shot produk dan ajakan melihat detail.\n"
                  f"Visual: {style}. Rasio {ratio}. Kunci produk: {detail}.\n"
                  "Voice-over: singkat, jelas, tidak membuat klaim berlebihan.")
    else:
        print("Pilihan tidak tersedia.")
        return
    print(f"\n{GREEN}HASIL PROMPT{RESET}\n{result}")
    save = ask("Simpan ke file? (y/n)", "y").lower()
    if save == "y":
        from pathlib import Path
        path = Path("radent_output")
        path.mkdir(exist_ok=True)
        target = path / "prompt.txt"
        target.write_text(result + "\n", encoding="utf-8")
        print(f"Disimpan: {target.resolve()}")
