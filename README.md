# RADENT MULTI TOOLS

Aplikasi CLI Python untuk Termux dengan tampilan neon. Berisi lima modul:

1. **AI Prompt Generator** — prompt gambar, image-to-video, dan storyboard affiliate.
2. **TikTok Content Tools** — ide video, hook, caption, dan hashtag.
3. **Local Automation** — pengelompokan file lokal berdasarkan ekstensi (meminta konfirmasi sebelum memindahkan).
4. **Website Checker** — memeriksa respons HTTP dan waktu respons sebuah URL.
5. **Multi Tools / Utilities** — catatan lokal, info sistem, dan ukuran file.

## Instalasi di Termux

```bash
pkg update && pkg upgrade -y
pkg install python git -y
git clone https://github.com/USERNAME/radent-multi-tools.git
cd radent-multi-tools
python main.py
```

Ganti `USERNAME` dengan username GitHub milikmu.

## Jalankan langsung dari folder proyek

```bash
python main.py
```

## Catatan

- Tidak membutuhkan API key atau paket Python tambahan.
- AI Prompt Generator membuat teks prompt secara lokal; fitur ini tidak mengirim prompt ke layanan AI.
- TikTok Content Tools membantu menyiapkan konten, bukan bot untuk login, scraping, auto-like, atau auto-follow.
- Website Checker hanya melakukan permintaan HTTP biasa. Gunakan untuk situs yang boleh kamu periksa.
- File Organizer hanya bekerja pada folder yang kamu pilih dan meminta konfirmasi sebelum memindahkan file. File dengan nama tujuan yang sudah ada akan dilewati, tidak ditimpa.
- Jangan memasukkan password, token, atau API key ke source code publik.
