from .ui import heading, ask, GREEN, RESET

def run():
    heading("TIKTOK CONTENT TOOLS")
    topic = ask("Topik/produk", "produk harian")
    audience = ask("Target penonton", "pengguna umum")
    tone = ask("Gaya bahasa", "ramah dan persuasif")
    kind = ask("Jenis konten (review/tutorial/unboxing)", "review")
    caption = (f"{topic}: kenali detail dan cara penggunaannya! "
               f"Konten {kind} singkat untuk {audience}.")
    tags = ["#TikTok", "#ReviewProduk", "#Rekomendasi", "#TipsHarian"]
    print(f"\n{GREEN}IDE KONTEN{RESET}")
    print(f"Hook: “Lihat dulu detail {topic} ini!”")
    print(f"Alur: pembuka 2 detik → tunjukkan detail → demo wajar → penutup.")
    print(f"Caption ({tone}): {caption}")
    print("Hashtag:", " ".join(tags))
    print("\nCatatan: periksa fakta dan kebijakan platform sebelum memublikasikan.")
