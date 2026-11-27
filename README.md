<div align="center">

# ⚔️ ReconSensei v1.0
### *Indonesian Domain Enumeration, OSINT Asset Inventory & Live Probing Deck*

[![Version](https://img.shields.io/badge/Version-1.0.0-00ff66?style=for-the-badge&logo=gnubash&logoColor=black)](https://github.com/Arappp118/id-reconsensei)
[![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Dependencies](https://img.shields.io/badge/Dependencies-Zero%20External%20Libs-00d4ff?style=for-the-badge)](requirements.txt)
[![License](https://img.shields.io/badge/License-MIT-a855f7?style=for-the-badge)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Linux%20%7C%20Parrot%20%7C%20Kali-lightgrey?style=for-the-badge&logo=linux&logoColor=black)](#%EF%B8%8F-persyaratan-sistem)
[![Scope](https://img.shields.io/badge/Scope-Passive%20OSINT%20%26%20Recon-ef4444?style=for-the-badge)](#%EF%B8%8F-disclaimer-hukum--etika)

[📖 Ringkasan](#-ringkasan-overview) •
[✨ Fitur Utama](#-fitur-utama) •
[🖥️ Tampilan & Menu TUI](#%EF%B8%8F-tampilan--daftar-menu-tui) •
[🔄 Alur Sistem](#-alur--flow-sistem) •
[🧠 Algoritma](#-algoritma--logika-internal) •
[🎮 Cara Penggunaan](#-cara-penggunaan)

</div>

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

**ReconSensei v1.0** adalah tool **CLI & Terminal UI (TUI)** berbasis **100% Python 3 Standard Library** yang dirancang untuk enumerasi domain ekosistem Indonesia (`.go.id`, `.ac.id`, `.sch.id`, dan subdomain CSIRT), pengelolaan inventaris aset OSINT, *passive subdomain harvesting* via Certificate Transparency (`crt.sh`), sanitasi daftar target yang berantakan/rusak, serta *live DNS & HTTP/HTTPS probing* secara paralel.

Karena tidak bergantung pada library pihak ketiga (`pip install` tidak diperlukan), ReconSensei sangat ringan, portabel, dan siap langsung dipakai di Parrot Security OS, Kali Linux, Ubuntu, Debian, maupun distribusi Linux/macOS lainnya.

---

## ✨ Fitur Utama

| Modul | Fitur | Kemampuan Teknis |
| :--- | :--- | :--- |
| 🏛️ **Asset Catalog** | **Katalog Target Indonesia Offline** | Database lokal terkurasi (`data/domains.json`) memuat **955 domain resmi**: Pemerintah (`.go.id`), Kampus (`.ac.id`), CSIRT resmi, dan Sekolah (`.sch.id`). |
| ⚡ **Live Prober** | **Live Probe Engine 1.0** | Pengujian multi-thread (`ThreadPoolExecutor`, default 25 worker) untuk resolusi DNS, CNAME, HTTP/HTTPS status code, `<title>`, dan banner `Server`. |
| 🔍 **Fingerprinter** | **Tech Stack Detector** | Mendeteksi otomatis web server, CDN/WAF banner, bahasa server, dan CMS/framework populer dari header HTTP, cookie, dan HTML body. |
| 🌐 **CT Harvester** | **Passive Subdomain Harvester (`crt`)** | Mengambil daftar subdomain dari *Certificate Transparency Logs* (`crt.sh`) secara pasif tanpa mengirim paket ke server target. |
| 🛰️ **New Cert Feed** | **Live Discovery Feed (`pull-new`)** | Menarik sertifikat SSL terbaru berdasarkan zona/domain (`go.id`, `ac.id`, dll.), membandingkan dengan DB lokal, dan menawarkan *auto-inject*. |
| 🧹 **Sanitizer** | **Smart Deduplicator & Normalizer (`merge`)** | Ekstraktor *boundary-aware* untuk memisahkan domain yang menempel tanpa spasi/baris baru, menghapus protokol/port/path/`www.`/wildcard, dan deduplikasi. |
| 🎯 **Dork Engine** | **Google Dorks Generator** | Menghasilkan 4 template dork OSINT pasif siap pakai untuk dokumen sensitif, portal login/SSO, *open directory*, dan kontak CSIRT / RFC 2350. |
| 📁 **Exporter** | **Multi-Format & Target Folder** | Ekspor hasil ke `.txt`, `.csv`, `.json`, serta pembuatan struktur folder kerja `target_output/<domain>/` secara otomatis. |

### 📊 Komposisi Database Lokal (`data/domains.json`)
Total **955 domain terverifikasi** tersimpan siap pakai secara offline:

| Kategori | Jumlah | Cakupan Utama |
| :--- | :---: | :--- |
| **`pemerintah`** | **632** | Pemda Kab/Kota (`489`), Kementerian/Lembaga Pusat (`141`), Pemprov (`2` tag khusus + pemprov lain di pemda/pusat) |
| **`pendidikan`** | **285** | PTS Unggulan (`217`), PTN & Institut (`37`), Politeknik & Poltekkes (`31`) |
| **`csirt`** | **29** | Subdomain CSIRT resmi instansi pusat & pemerintah daerah |
| **`sekolah`** | **9** | Sampel domain institusi sekolah (`.sch.id`) |

**Filter Wilayah (`--region`) yang tersedia:** `kalimantan` (`56`), `sumatera` (`94`), `jawa` (`116`), `sulawesi` (`108`), `bali_nusa_tenggara` (`52`), `maluku` (`19`), `papua` (`46`), `pusat_dan_kementerian` (`141`), dan `nasional` (`323`).

### 🔍 Teknologi yang Dideteksi (`detect_technologies`)
- **Web Server / Infrastruktur**: `Nginx`, `Apache`, `IIS`, `Cloudflare` (`Server` & `cf-ray`), `LiteSpeed`, `OpenResty`
- **Bahasa / Framework / CMS**: `PHP`, `ASP.NET`, `Laravel`, `CodeIgniter`, `WordPress`, `Joomla`, `Moodle`, `Drupal`

---

## 🖥️ Tampilan & Daftar Menu TUI

Saat dijalankan dengan perintah `reconsensei`, Anda akan masuk ke **Dek Operasi Intelijen**:

```text
┌──[ DEK OPERASI INTELIJEN & ENUMERASI TARGET ]─────────────────────────────────────────┐
│  [01] 🏛️  Katalog Domain Pemerintah (.go.id) — 38 Provinsi & Seluruh Kab/Kota         │
│  [02] 🎓  Katalog Perguruan Tinggi (.ac.id) — PTN, PTS & Poltekkes Kemenkes           │
│  [03] 🛡️  Katalog Subdomain CSIRT Resmi (csirt.*.go.id)                              │
│  [04] ⚡  Live Probing & Tech Fingerprint Engine 1.0 [KILLER]                         │
│  [05] 🌐  Passive Subdomain Harvester (crt.sh Certificate Engine) [PRO]               │
│  [06] 🛰️  Live Discovery & New Cert Feed (pull-new) [AUTO-UPGRADE]                    │
│  [07] ➕  Inject Custom Target ke Database Lokal (reconsensei add)                    │
│  [08] 🔍  Pencarian Cepat Domain (Search Keyword / Regex)                             │
│  [09] 🧹  Smart Deduplicator & Normalizer (Memperbaiki File Tergabung/Corrupt)        │
│  [10] 🎯  Google Dorks Generator (Advanced Passive Intelligence)                      │
│  [11] 📁  Export Struktur Target Folder (Lazyhunter / Target Output)                  │
│  [00] 🚪  Terminate Session / Keluar                                                 │
└───────────────────────────────────────────────────────────────────────────────────────┘
```

### Panduan Lengkap Setiap Menu TUI

| Kode | Menu | Sub-Opsi & Aksi Lanjutan |
| :---: | :--- | :--- |
| **`[01]`** | **Katalog Pemerintah (`.go.id`)** | Pilih 1 dari 9 filter wilayah (`1` Kalimantan, `2` Sumatera, `3` Jawa, `4` Sulawesi, `5` Bali & Nusa Tenggara, `6` Maluku, `7` Papua, `8` Pusat & Kementerian, `9` Semua) → Simpan `.txt` atau langsung **Live Probe**. |
| **`[02]`** | **Katalog Kampus (`.ac.id`)** | Pilih 1 dari 4 kategori (`1` PTN, `2` PTS, `3` Politeknik/Poltekkes, `4` Semua) → Simpan `.txt` atau langsung **Live Probe**. |
| **`[03]`** | **Katalog CSIRT Resmi** | Memuat seluruh subdomain CSIRT (`category == "csirt"` atau mengandung `"csirt"`) → Simpan `csirt_indonesia.txt` atau langsung **Live Probe**. |
| **`[04]`** | **Live Probing Engine 1.0** | Pilih sumber target: `[1]` `~/master_target_tambahan.txt`, `[2]` file `.txt` kustom, atau `[3]` input domain manual → Jalankan probe 25 thread & ekspor (`.txt` / `.csv` / `.json`). |
| **`[05]`** | **Passive Subdomain Harvester** | Masukkan root domain (mis. `itb.ac.id`) → Ambil subdomain dari `crt.sh` → Simpan `.txt`, **Live Probe**, atau buat struktur folder target. |
| **`[06]`** | **Live Discovery Feed (`pull-new`)** | Masukkan pola zona (default `go.id`) → Cari domain baru dari CT log yang belum ada di DB → **Auto-Inject ke DB**, simpan `.txt`, atau **Live Probe**. |
| **`[07]`** | **Inject Custom Target** | Masukkan domain baru → Otomatis diklasifikasikan ke kategori (`csirt`, `pemerintah`, `pendidikan`, `sekolah`, `kustom`) dan disimpan ke `data/domains.json`. |
| **`[08]`** | **Pencarian Cepat Domain** | Cari kata kunci pada field `domain` atau `name` di database → Tampilkan hingga 30 hasil awal + opsi simpan ke `.txt`. |
| **`[09]`** | **Smart Deduplicator & Normalizer** | Masukkan satu atau beberapa path file (dipisahkan spasi) + nama output → Ekstrak, pisahkan domain tergabung, normalisasi, dan deduplikasi. |
| **`[10]`** | **Google Dorks Generator** | Masukkan domain/pola target (default `*.go.id`) → Tampilkan 4 template dork (*Sensitive Docs*, *Admin Portals*, *Open Directories*, *CSIRT Contacts*). |
| **`[11]`** | **Export Struktur Target Folder** | Buat folder per domain di `./target_output/` (atau direktori kustom) untuk Pemprov, CSIRT, atau daftar dari file `.txt`. |
| **`[00]`** | **Terminate Session** | Keluar dari terminal TUI dengan aman (`0`, `00`, `exit`, `quit`). |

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
- **Boundary-aware splitting**: Sebelum tokenisasi, fungsi menyisipkan `\n` tepat setelah TLD Indonesia umum (`.go.id`, `.ac.id`, `.sch.id`, `.desa.id`, `.or.id`, `.my.id`, `.web.id`, `.co.id`, `.biz.id`) dan `.edu` bila langsung diikuti karakter alfanumerik. Ini memulihkan file daftar target yang rusak/tergabung tanpa pemisah (mis. `a.go.idb.go.id`).
- **Normalisasi token (`clean_domain`)**:
  1. `strip().lower()` dan abaikan baris kosong atau komentar (`#`).
  2. Hapus prefix wildcard berulang (`*.`).
  3. Ambil host murni: buang skema (`http://`, `https://`), path (`/`), port (`:`), dan query (`?`).
  4. Hapus prefix `www.`.
  5. Tolak ekstensi non-domain (`NON_DOMAIN_EXTENSIONS`: `.txt`, `.zip`, `.pdf`, `.png`, `.jpg`, `.jpeg`, `.sh`, `.py`, `.tar`, `.gz`, `.json`, `.csv`, `.md`, `.log`, `.bak`, `.rar`).
  6. Tolak IPv4 mentah dan pastikan format memenuhi regex `^[a-z0-9][a-z0-9.-]+\.[a-z]{2,}$`.
- **Deduplikasi**: Menggunakan `list(dict.fromkeys(...))` atau `sorted(set(...))` agar output bersih tanpa duplikat.

### 2. Multi-Threaded Live Probe & Klasifikasi (`run_live_prober` & `probe_single_target`)
- **Konkurensi**: Menggunakan `concurrent.futures.ThreadPoolExecutor(max_workers=25)` dan `as_completed(futures)` dengan `socket.setdefaulttimeout(3.5)`. Mendukung interupsi aman (`Ctrl+C`) yang membatalkan antrean future tersisa tanpa membuang hasil yang sudah masuk.
- **Resolusi DNS**: `socket.gethostbyname(target)` untuk IP, lalu `socket.gethostbyname_ex(target)` untuk mendeteksi CNAME/canonical host bila berbeda dari target.
- **HTTP/HTTPS Probe**: Mencoba `https://` terlebih dahulu (dengan `ssl.CERT_NONE` agar sertifikat self-signed/expired tetap terbaca), lalu fallback ke `http://` jika koneksi gagal di level socket/SSL. Jika server membalas `HTTPError` (mis. `403`, `404`, `500`), status dan header tetap dicatat.
- **Parsing Body**: Membaca maksimal **16 KB** (`resp.read(16384)`) pada respons sukses dan **4 KB** (`he.read(4096)`) pada `HTTPError` untuk mengekstrak `<title>`.
- **Klasifikasi Status**:
  - **ALIVE**: HTTP `200/201/204` (`OK`), `301/302/307/308` (`MOV`), `401/403` (`PRV`), `>=500` (`ERR`).
  - **DEAD**: Gagal resolusi DNS (`NXDOMAIN / Dead Host`).
  - **TIMEOUT**: DNS valid tetapi port `80` & `443` gagal dihubungi/timeout.

### 3. Tech Stack Fingerprinting (`detect_technologies`)
- Memeriksa header `Server`, `cf-ray`, `X-Powered-By`, dan `x-aspnet`.
- Memeriksa `Set-Cookie` dan konten HTML body untuk signature framework/CMS (`laravel_session`, `ci_session`, `wp-content`, `joomla`, `moodle`, `drupal`).

### 4. Passive Harvesting & Discovery (`crt` & `pull-new`)
- Mengirim request GET ke `https://crt.sh/?q=%.{target}&output=json`.
- Memecah field `name_value` per baris (`\n`), menormalisasi tiap entri dengan `clean_domain()`, dan menyaring subdomain yang berakhiran target/zone.
- Khusus `pull-new`: membaca hingga `500` entri CT log pertama, membandingkan terhadap himpunan domain di `data/domains.json`, lalu menawarkan injeksi otomatis (`csirt`, `pemerintah`, atau `pendidikan`).

### 5. Auto-Kategori Target Kustom (`add_custom_target`)
Saat menambahkan domain ke `data/domains.json` tanpa `-c/--category`:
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
Script ini memberi izin eksekusi pada `reconsensei.py` dan membuat symlink ke `~/.local/bin/reconsensei`.

### 3. Instalasi Manual
```bash
chmod +x reconsensei.py
mkdir -p ~/.local/bin
ln -sf "$(pwd)/reconsensei.py" ~/.local/bin/reconsensei
```
Pastikan `~/.local/bin` sudah terdaftar di `$PATH` Anda.

---

## 🎮 Cara Penggunaan

### Ringkasan Perintah CLI

| Subcommand | Fungsi | Contoh Cepat |
| :--- | :--- | :--- |
| *(tanpa argumen)* | Membuka Menu Interaktif TUI | `reconsensei` |
| `probe` | Live DNS, HTTP status & tech stack probing | `reconsensei probe -f targets.txt -w 25 -o hasil` |
| `crt` | Passive subdomain harvesting via `crt.sh` | `reconsensei crt unpad.ac.id` |
| `pull-new` | Cari domain baru dari CT logs vs DB lokal | `reconsensei pull-new go.id` |
| `add` | Tambah target kustom ke `data/domains.json` | `reconsensei add kampusbaru.ac.id` |
| `search` | Cari domain di DB berdasarkan kata kunci | `reconsensei search "bandung" -o bdg.txt` |
| `list` | Ekspor katalog per `--category` & `--region` | `reconsensei list --category csirt -o csirt.txt` |
| `merge` | Sanitasi, pisahkan domain tergabung & deduplikasi | `reconsensei merge a.txt b.txt -o clean.txt` |
| `-v` / `-h` | Cek versi (`v1.0.0`) atau bantuan CLI | `reconsensei -v` / `reconsensei -h` |

### Contoh Penggunaan Detail

#### 1. `probe` — Live DNS, HTTP Status & Tech Stack Probing
```bash
# Probe dari file target dengan 25 worker dan prefix output khusus
reconsensei probe -f targets.txt -w 25 -o hasil_scan

# Probe target langsung (satu atau dipisahkan koma)
reconsensei probe -t jabarprov.go.id,itb.ac.id,ugm.ac.id
```
Contoh output terminal saat probing:
```text
[ 200 OK ] jabarprov.go.id                103.xxx.xxx.xxx [Nginx,Laravel] | Portal Resmi Pemprov Jabar
[ 301 MOV] itb.ac.id                      167.205.xxx.xxx [Cloudflare  ] | HTTP 301
[ 403 PRV] portal.example.go.id           103.xxx.xxx.xxx [Apache,PHP  ] | HTTP 403: Forbidden
[  DEAD  ] old-host.example.go.id         -               [-           ] | NXDOMAIN / Dead Host
```
Opsi ekspor di akhir probe:
- `[1]` `<prefix>_alive.txt` — daftar domain aktif (1 domain per baris)
- `[2]` `<prefix>_report.csv` — kolom `Domain, Status, Code, IP, Server, Tech Stack, Title`
- `[3]` `<prefix>_report.json` — metadata lengkap termasuk `cname` dan `redirect`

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
├── README.md              # Dokumentasi utama (Fitur, Menu, Alur, Algoritma, dan Cara Penggunaan)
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

Untuk kebutuhan pengembangan lanjutan, *refactoring*, *upgrade* fitur, atau jika berpindah perangkat, akun, maupun asisten AI lain, seluruh konteks arsitektur, keputusan desain, daftar keterbatasan yang diketahui, dan template prompt handover telah didokumentasikan di [`PROJECT_MEMORY.md`](PROJECT_MEMORY.md).

---

## ⚖️ Disclaimer Hukum & Etika

> **PENTING**: Tool ini dikembangkan semata-mata untuk tujuan edukasi, riset keamanan siber defensif, inventarisasi aset publik resmi, dan pengujian dalam koridor hukum (VDP / Bug Bounty resmi). Pengguna bertanggung jawab penuh atas seluruh aktivitas yang dilakukan menggunakan tool ini.

---

<p align="center">
  <b>ReconSensei v1.0</b> — <i>Recon Smart, Hunt Hard, Stay Ethical. ⚔️</i>
</p>
