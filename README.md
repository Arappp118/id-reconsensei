# ReconSensei v1.0 ⚔️
### *Indonesian Domain Enumeration, OSINT Asset Inventory & Live Probing Deck*

<p align="center">
  <img src="https://img.shields.io/badge/Version-1.0.0-00ff66?style=for-the-badge&logo=gnubash&logoColor=black" alt="Version">
  <img src="https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Dependencies-Zero%20External%20Libs-00d4ff?style=for-the-badge" alt="Dependencies">
  <img src="https://img.shields.io/badge/Platform-Linux%20%7C%20Parrot%20%7C%20Kali-lightgrey?style=for-the-badge&logo=linux&logoColor=black" alt="Platform">
  <img src="https://img.shields.io/badge/Scope-Passive%20OSINT%20%26%20Recon-red?style=for-the-badge" alt="Scope">
</p>

```text
   ██████╗ ███████╗ ██████╗ ██████╗ ███╗   ██╗███████╗███████╗███╗   ██╗███████╗███████╗██╗
   ██╔══██╗██╔════╝██╔════╝██╔═══██╗████╗  ██║██╔════╝██╔════╝████╗  ██║██╔════╝██╔════╝██║
   ██████╔╝█████╗  ██║     ██║   ██║██╔██╗ ██║███████╗█████╗  ██╔██╗ ██║███████╗█████╗  ██║
   ██╔══██╗██╔══╝  ██║     ██║   ██║██║╚██╗██║╚════██║██╔══╝  ██║╚██╗██║╚════██║██╔══╝  ██║
   ██║  ██║███████╗╚██████╗╚██████╔╝██║ ╚████║███████║███████╗██║ ╚████║███████║███████╗██║
   ╚═╝  ╚═╝╚══════╝ ╚═════╝ ╚═════╝ ╚═╝  ╚═══╝╚══════╝╚══════╝╚═╝  ╚═══╝╚══════╝╚══════╝╚═╝
 [─── KILLER OSINT DECK ─── LIVE TARGET & ASSET INTELLIGENCE ─── v1.0.0 ───]
 ├── OPERATOR  : wh4 │ PARROT SEC / LINUX KERNEL
 ├── CAPABILITY: Passive CT-Harvester, Live Status, Tech Detector, Multi-Export
 └── DATABASE  : 955+ Verified Domains (.go.id, .ac.id, .sch.id, CSIRT)
```

---

## 📖 Ringkasan (Overview)

**ReconSensei v1.0** adalah tool CLI dan TUI (Terminal User Interface) berbasis Python 3 *standard library* untuk enumerasi domain Indonesia (`.go.id`, `.ac.id`, `.sch.id`, dan subdomain CSIRT), pengelolaan inventaris aset OSINT, *passive subdomain harvesting* melalui Certificate Transparency (`crt.sh`), sanitasi daftar target, dan *live DNS/HTTP probing* multi-thread.

Dirancang ringan tanpa dependensi pihak ketiga eksternal (*zero external dependencies*), ReconSensei dapat langsung dijalankan di lingkungan Linux (Parrot OS, Kali Linux, Ubuntu, Debian) maupun terminal lain yang memiliki Python 3.8+.

---

## ✨ Fitur Utama

| Fitur | Deskripsi |
| :--- | :--- |
| 🏛️ **Katalog Target Indonesia Offline** | Database lokal (`data/domains.json`) berisi **955 domain terkurasi**: **632** Pemerintah (`.go.id` pusat & daerah), **285** Pendidikan (`.ac.id` PTN, PTS, Politeknik/Poltekkes), **29** CSIRT resmi, dan **9** Sekolah (`.sch.id`). |
| ⚡ **Live Probe Engine 1.0** | Pengujian paralel berbasis `ThreadPoolExecutor` (default 25 worker) untuk resolusi DNS, deteksi CNAME, HTTP/HTTPS status code (`200`, `301/302`, `401/403`, `5xx`, `DEAD`, `TIMEOUT`), pengambilan `<title>`, dan banner `Server`. |
| 🔍 **Tech Stack Fingerprinting** | Deteksi otomatis web server (*Nginx, Apache, IIS, Cloudflare, LiteSpeed, OpenResty*) dan stack/CMS (*PHP, ASP.NET, Laravel, CodeIgniter, WordPress, Joomla, Moodle, Drupal*). |
| 🌐 **Passive Subdomain Harvester (`crt`)** | Pengambilan subdomain pasif dari Certificate Transparency Logs (`crt.sh`) tanpa menyentuh server target secara langsung. |
| 🛰️ **Live Discovery Feed (`pull-new`)** | Menarik sertifikat SSL baru berdasarkan pola TLD/domain (default `go.id`) dan membandingkannya dengan `domains.json` untuk menemukan target baru yang belum terdaftar. |
| 🧹 **Smart Sanitizer & Deduplicator (`merge`)** | Ekstraktor domain *boundary-aware* yang mampu memisahkan domain tergabung tanpa spasi/baris baru, menghapus protokol/port/path/`www.`/wildcard `*.`, dan menyaring ekstensi non-domain. |
| 🎯 **Google Dorks Generator** | Menghasilkan template kueri dork pasif siap pakai untuk dokumen sensitif, portal login/admin/SSO, direktori terbuka, dan kontak CSIRT/RFC 2350. |
| 📁 **Multi-Format & Lazyhunter Export** | Ekspor hasil probe ke `.txt`, `.csv`, `.json`, serta pembuatan struktur folder `target_output/<domain>/` secara otomatis. |

---

## 🔄 Alur / Flow Sistem

### 1. Arsitektur Alur Utama (Mode TUI vs Mode CLI)

```mermaid
flowchart TD
    A["Start: reconsensei [args]"] --> B{"Ada subcommand CLI?"}
    B -- "Tidak" --> C["TUI Interactive Loop (Menu 00 - 11)"]
    B -- "Ya" --> D{"Subcommand"}

    D -- "probe (-t / -f)" --> E["Sanitasi & Ekstrak Domain"]
    E --> F["Live Probe Engine (ThreadPoolExecutor)"]
    F --> G["Tampilkan Status + Opsi Ekspor (.txt/.csv/.json)"]

    D -- "crt <domain>" --> H["Query crt.sh JSON API"]
    H --> I["Parse & Filter Subdomain Valid"]
    I --> J["Opsi: Simpan .txt / Live Probe / Folder"]

    D -- "pull-new [zone]" --> K["Query crt.sh (maks 500 entri awal)"]
    K --> L["Diff dengan data/domains.json"]
    L --> M["Opsi: Auto-Inject DB / Simpan .txt / Live Probe"]

    D -- "add <domain>" --> N["Validasi & Auto-Kategori -> Simpan domains.json"]
    D -- "search <query>" --> O["Filter domains.json -> Print / Simpan -o"]
    D -- "merge <files> -o" --> P["Boundary-Aware Extract & Deduplikasi -> Output"]
    D -- "list --category" --> Q["Filter Kategori/Region -> Print / Simpan -o"]

    C --> E
    C --> H
    C --> K
    C --> N
    C --> O
    C --> P
    C --> Q
```

### 2. Alur Detail *Live Probing* (`probe_single_target`)

```mermaid
flowchart LR
    T["Input Domain"] --> C["clean_domain()"]
    C -- "Invalid" --> S["Skip (None)"]
    C -- "Valid" --> D["DNS Resolve: socket.gethostbyname()"]
    D -- "gaierror / timeout" --> DEAD["Status: DEAD (NXDOMAIN)"]
    D -- "OK (IP + CNAME)" --> H1["Coba HTTPS (timeout 4s, SSL unverified)"]
    H1 -- "Response / HTTPError" --> P["Ambil Status Code, Server, Redirect, Title, Tech Stack"]
    H1 -- "Connection Error" --> H2["Fallback HTTP (timeout 4s)"]
    H2 -- "Response / HTTPError" --> P
    H2 -- "Gagal Keduanya" --> TO["Status: TIMEOUT (Port 80/443 Closed)"]
```

---

## 🧠 Algoritma & Logika Internal

Seluruh logika utama berada di [`reconsensei.py`](reconsensei.py) dengan pendekatan sebagai berikut:

### 1. Sanitasi & Ekstraksi Domain (`clean_domain` & `extract_all_domains_from_text`)
- **Boundary-aware splitting**: Sebelum melakukan tokenisasi, fungsi menyisipkan `\n` tepat setelah TLD Indonesia umum (`.go.id`, `.ac.id`, `.sch.id`, `.desa.id`, `.or.id`, `.my.id`, `.web.id`, `.co.id`, `.biz.id`) dan `.edu` jika langsung diikuti karakter alfanumerik. Ini memperbaiki file target yang rusak/tergabung tanpa pemisah (mis. `a.go.idb.go.id`).
- **Normalisasi token (`clean_domain`)**:
  1. `strip().lower()` dan abaikan baris kosong atau komentar (`#`).
  2. Hapus prefix wildcard berulang (`*.`).
  3. Ambil host murni: buang skema (`http://`, `https://`), path (`/`), port (`:`), dan query (`?`).
  4. Hapus prefix `www.`.
  5. Tolak ekstensi non-domain (`NON_DOMAIN_EXTENSIONS`: `.txt`, `.zip`, `.pdf`, `.png`, `.jpg`, `.jpeg`, `.sh`, `.py`, `.tar`, `.gz`, `.json`, `.csv`, `.md`, `.log`, `.bak`, `.rar`).
  6. Tolak alamat IPv4 mentah dan pastikan format memenuhi regex `^[a-z0-9][a-z0-9.-]+\.[a-z]{2,}$`.
- **Deduplikasi**: Menggunakan `list(dict.fromkeys(...))` atau `sorted(set(...))` agar tidak ada duplikat.

### 2. Multi-Threaded Live Probe & Klasifikasi (`run_live_prober` & `probe_single_target`)
- **Konkurensi**: Menggunakan `concurrent.futures.ThreadPoolExecutor(max_workers=25)` dan `as_completed(futures)` dengan `socket.setdefaulttimeout(3.5)`. Mendukung interupsi aman (`Ctrl+C`) yang membatalkan antrean future tersisa dan tetap menyimpan hasil yang sudah masuk.
- **Resolusi DNS**: `socket.gethostbyname(target)` untuk IP, lalu `socket.gethostbyname_ex(target)` untuk mendeteksi CNAME/canonical host bila berbeda dari target.
- **HTTP/HTTPS Probe**: Mencoba `https://` terlebih dahulu (dengan `ssl.CERT_NONE` agar sertifikat self-signed/expired tetap terbaca), dan hanya melakukan fallback ke `http://` jika koneksi gagal di level socket/SSL. Jika server merespons `HTTPError` (mis. `403`, `404`, `500`), status dan header tetap dicatat.
- **Parsing Body**: Membaca maksimal **16 KB** (`resp.read(16384)`) pada respons sukses dan **4 KB** (`he.read(4096)`) pada `HTTPError` untuk mengekstrak tag `<title>` agar hemat memori dan cepat.
- **Klasifikasi Status**:
  - **ALIVE**: HTTP `200/201/204` (`OK`), `301/302/307/308` (`MOV`), `401/403` (`PRV`), `>=500` (`ERR`).
  - **DEAD**: Gagal resolusi DNS (`NXDOMAIN / Dead Host`).
  - **TIMEOUT**: DNS valid tetapi port `80` & `443` gagal dihubungi/timeout.

### 3. Tech Stack Fingerprinting (`detect_technologies`)
- Memeriksa header `Server` (Nginx, Apache, IIS/Microsoft, Cloudflare, LiteSpeed, OpenResty) serta header `cf-ray`.
- Memeriksa header `X-Powered-By` dan `x-aspnet` (PHP, ASP.NET).
- Memeriksa `Set-Cookie` dan konten HTML body untuk signature framework/CMS: `laravel_session` / `laravel`, `ci_session` / `codeigniter`, `wp-content` / `wordpress`, `joomla`, `moodle`, `drupal`.

### 4. Passive Harvesting & Discovery (`crt` & `pull-new`)
- Mengirim request GET ke endpoint publik `https://crt.sh/?q=%.{target}&output=json`.
- Memecah field `name_value` per baris (`\n`), menormalisasi tiap entri dengan `clean_domain()`, dan menyaring agar hanya subdomain yang berakhiran target/zone yang diambil.
- Khusus `pull-new`: membaca hingga `500` entri CT log pertama, membandingkan terhadap himpunan domain di `data/domains.json`, lalu menawarkan injeksi otomatis dengan kategori inferred (`csirt` jika mengandung `"csirt"`, `pemerintah` jika `.go.id`, selainnya `pendidikan`).

### 5. Auto-Kategori Target Kustom (`add_custom_target`)
Saat menambahkan domain ke `data/domains.json` tanpa flag `-c/--category`:
- Mengandung `"csirt"` → `category="csirt"`, `subcategory="csirt"`
- Berakhiran `go.id` → `category="pemerintah"`, `subcategory="pemda"`
- Berakhiran `ac.id` → `category="pendidikan"`, `subcategory="pts"`
- Berakhiran `sch.id` → `category="sekolah"`, `subcategory="sekolah"`
- Lainnya → `category="kustom"`, `subcategory="kustom"`

---

## 🚀 Instalasi

### 1. Clone Repositori
```bash
git clone https://github.com/Arappp118/id-reconsensei.git
cd id-reconsensei
```

### 2. Instalasi Otomatis (Direkomendasikan)
```bash
chmod +x install.sh
./install.sh
```
Script ini akan memberi izin eksekusi pada `reconsensei.py` dan membuat symlink ke `~/.local/bin/reconsensei`.

### 3. Instalasi Manual
```bash
chmod +x reconsensei.py
mkdir -p ~/.local/bin
ln -sf "$(pwd)/reconsensei.py" ~/.local/bin/reconsensei
```
Pastikan `~/.local/bin` terdaftar pada variabel `$PATH` Anda.

---

## 🎮 Cara Penggunaan

ReconSensei v1.0 dapat digunakan melalui **Mode Interaktif (TUI)** maupun **Mode CLI Langsung**.

### Mode 1: Terminal UI Interaktif (TUI)
Jalankan tanpa argumen:
```bash
reconsensei
```
Menu operasi yang tersedia:
- `[01]` **Katalog Domain Pemerintah (`.go.id`)** — Filter berdasarkan wilayah (`kalimantan`, `sumatera`, `jawa`, `sulawesi`, `bali_nusa_tenggara`, `maluku`, `papua`, `pusat_dan_kementerian`, atau `semua`), lalu simpan `.txt` atau langsung Live Probe.
- `[02]` **Katalog Perguruan Tinggi (`.ac.id`)** — Filter `ptn`, `pts`, `politeknik_poltekkes`, atau `semua`.
- `[03]` **Katalog Subdomain CSIRT Resmi** — Daftar `csirt.*.go.id` beserta opsi simpan/probe.
- `[04]` **Live Probing & Tech Fingerprint Engine 1.0** — Pilih sumber dari file default, file `.txt` kustom, atau input domain langsung.
- `[05]` **Passive Subdomain Harvester (`crt.sh`)** — Ambil subdomain pasif lalu simpan `.txt`, probe langsung, atau buat folder target.
- `[06]` **Live Discovery & New Cert Feed (`pull-new`)** — Cari domain baru dari sertifikat SSL terbaru dan injeksi ke `domains.json`.
- `[07]` **Inject Custom Target** — Tambah domain baru ke database lokal.
- `[08]` **Pencarian Cepat Domain** — Cari berdasarkan keyword pada field `domain` atau `name`.
- `[09]` **Smart Deduplicator & Normalizer** — Gabungkan dan bersihkan beberapa file target sekaligus.
- `[10]` **Google Dorks Generator** — Buat 4 kategori Google Dork pasif untuk target tertentu.
- `[11]` **Export Struktur Target Folder** — Buat direktori `target_output/<domain>/` untuk Pemprov, CSIRT, atau dari file `.txt`.
- `[00]` **Keluar** — Mengakhiri sesi dengan aman.

---

### Mode 2: Perintah CLI Langsung

Cek versi & bantuan:
```bash
reconsensei -v
reconsensei -h
```

#### 1. `probe` — Live DNS, HTTP Status & Tech Stack Probing
```bash
# Probe dari file target dengan 25 worker dan prefix output khusus
reconsensei probe -f targets.txt -w 25 -o hasil_scan

# Probe target langsung (satu atau dipisahkan koma)
reconsensei probe -t jabarprov.go.id,itb.ac.id,ugm.ac.id
```
*Di akhir proses probe, jika ada host yang alive, Anda dapat memilih ekspor ke `<prefix>_alive.txt`, `<prefix>_report.csv`, atau `<prefix>_report.json`.*

#### 2. `crt` — Passive Subdomain Harvester
```bash
reconsensei crt unpad.ac.id
reconsensei crt jabarprov.go.id
```

#### 3. `pull-new` — Penemuan Target Baru dari CT Logs
```bash
reconsensei pull-new go.id
reconsensei pull-new ac.id
```

#### 4. `add` — Tambah Target Kustom ke Database Lokal
```bash
# Auto-deteksi kategori dari ekstensi domain
reconsensei add kampusbaru.ac.id

# Tentukan kategori secara eksplisit (pemerintah | pendidikan | csirt | sekolah)
reconsensei add portalbaru.go.id -c pemerintah
```

#### 5. `search` — Pencarian Cepat di Database
```bash
reconsensei search "bandung"
reconsensei search "csirt" -o hasil_csirt.txt
```

#### 6. `list` — Ekspor Katalog per Kategori & Wilayah
Pilihan `--category`: `pemerintah`, `pendidikan`, `csirt`, `sekolah`, `all` (default: `pemerintah`).
```bash
# Ekspor seluruh pemda di wilayah Kalimantan
reconsensei list --category pemerintah --region kalimantan -o kalimantan.txt

# Ekspor seluruh domain CSIRT
reconsensei list --category csirt -o csirt_indonesia.txt

# Ekspor seluruh domain di database
reconsensei list --category all -o all_domains.txt
```

#### 7. `merge` — Sanitasi, Pemisahan Domain Tergabung & Deduplikasi
```bash
reconsensei merge list1.txt list2.txt file_rusak.txt -o clean_targets.txt
```

---

## 📂 Struktur Repositori

```text
id-reconsensei/
├── reconsensei.py         # Skrip utama (CLI Parser, TUI Engine, Prober, Harvester, Sanitizer)
├── install.sh             # Skrip instalasi symlink ke ~/.local/bin/reconsensei
├── requirements.txt       # Catatan versi Python minimum (Zero external dependencies)
├── README.md              # Dokumentasi utama (Alur, Algoritma, dan Cara Penggunaan)
├── PROJECT_MEMORY.md      # Memori konteks proyek & panduan handover lintas AI / device / akun
├── LICENSE                # Lisensi MIT
├── .gitignore             # Aturan pengecualian file sementara (*.txt, *.csv, target_output/, dll.)
└── data/
    └── domains.json       # Database terkurasi 955+ domain resmi Indonesia
```

---

## 🛠️ Persyaratan Sistem

- **OS**: Linux (Parrot Security OS, Kali Linux, Ubuntu, Debian, Arch, Fedora) atau macOS.
- **Python**: **3.8+**
- **Dependensi Eksternal**: **Tidak ada** (100% Python Standard Library: `os`, `sys`, `json`, `time`, `socket`, `ssl`, `csv`, `re`, `argparse`, `pathlib`, `concurrent.futures`, `urllib`).

---

## 🧠 Memori Proyek & Handover Lintas AI

Untuk kebutuhan pengembangan lanjutan, *refactoring*, *upgrade* fitur, atau jika berpindah perangkat, akun, maupun asisten AI lain, seluruh konteks arsitektur, keputusan desain, daftar bug/keterbatasan yang diketahui, dan template prompt handover telah didokumentasikan di [`PROJECT_MEMORY.md`](PROJECT_MEMORY.md).

---

## ⚖️ Disclaimer Hukum & Etika

> **PENTING**: Tool ini dikembangkan semata-mata untuk tujuan edukasi, riset keamanan siber defensif, inventarisasi aset publik resmi, dan pengujian dalam koridor hukum (VDP / Bug Bounty resmi). Pengguna bertanggung jawab penuh atas seluruh aktivitas yang dilakukan menggunakan tool ini.

---

<p align="center">
  <b>ReconSensei v1.0</b> — <i>Recon Smart, Hunt Hard, Stay Ethical. ⚔️</i>
</p>
