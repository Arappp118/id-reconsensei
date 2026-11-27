# ReconSensei v3.0 [KILLER EDITION] ⚔️
### *The Ultimate Indonesian Domain Enumeration & OSINT Asset Intelligence Deck*

<p align="center">
  <img src="https://img.shields.io/badge/Version-3.0.0--PRO-00ff66?style=for-the-badge&logo=gnubash&logoColor=black" alt="Version">
  <img src="https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Platform-Linux%20%7C%20Parrot%20%7C%20Kali-lightgrey?style=for-the-badge&logo=linux&logoColor=black" alt="Platform">
  <img src="https://img.shields.io/badge/License-MIT-purple?style=for-the-badge" alt="License">
  <img src="https://img.shields.io/badge/Scope-OSINT%20%26%20Recon-red?style=for-the-badge&logo=target" alt="Scope">
</p>

```text
   ██████╗ ███████╗ ██████╗ ██████╗ ███╗   ██╗███████╗███████╗███╗   ██╗███████╗███████╗██╗
   ██╔══██╗██╔════╝██╔════╝██╔═══██╗████╗  ██║██╔════╝██╔════╝████╗  ██║██╔════╝██╔════╝██║
   ██████╔╝█████╗  ██║     ██║   ██║██╔██╗ ██║███████╗█████╗  ██╔██╗ ██║███████╗█████╗  ██║
   ██╔══██╗██╔══╝  ██║     ██║   ██║██║╚██╗██║╚════██║██╔══╝  ██║╚██╗██║╚════██║██╔══╝  ██║
   ██║  ██║███████╗╚██████╗╚██████╔╝██║ ╚████║███████║███████╗██║ ╚████║███████║███████╗██║
   ╚═╝  ╚═╝╚══════╝ ╚═════╝ ╚═════╝ ╚═╝  ╚═══╝╚══════╝╚══════╝╚═╝  ╚═══╝╚══════╝╚══════╝╚═╝
 [─── KILLER OSINT DECK ─── LIVE TARGET & ASSET INTELLIGENCE ─── v3.0.0-PRO ───]
 ├── OPERATOR  : wh4 │ PARROT SEC / LINUX KERNEL
 ├── CAPABILITY: Passive CT-Harvester, Live Status, Tech Detector, Multi-Export
 └── DATABASE  : 955+ Verified Domains (.go.id, .ac.id, .sch.id, CSIRT)
```

---

## 📖 Overview

**ReconSensei** adalah mesin pencari domain, pengelola inventaris aset publik, dan platform intelijen target (*reconnaissance deck*) terlengkap yang dirancang khusus untuk ekosistem domain Indonesia (`.go.id`, `.ac.id`, `.sch.id`, dan subdomain CSIRT resmi).

Dibuat untuk para **Bug Bounty Hunter, Penetration Tester, Red Teamers, dan Peneliti Keamanan Siber**, tool ini memadukan **katalog lokal offline berisi 955+ domain resmi Indonesia** dengan **mesin live prober berkecepatan tinggi** dan **pemanen sertifikat pasif (*Certificate Transparency Logs*)**.

---

## ⚡ Fitur Utama (Core Highlights)

| Fitur | Deskripsi |
| :--- | :--- |
| 🏛️ **Katalog Target Indonesia Lengkap** | Database offline terverifikasi memuat **38 Pemerintah Provinsi**, **Seluruh Kabupaten & Kota**, **Subdomain CSIRT resmi BSSN/Pemda**, **PTN & Politeknik Negeri**, serta **149+ PTS Unggulan**. |
| ⚡ **Live Probe Engine 3.0** | Pengujian status DNS & HTTP/HTTPS paralel berbasis *multi-threading* (25+ worker), mendeteksi kode respon (`200 OK`, `301 Redirect`, `403 Forbidden`, `500 Error`, atau `DEAD/NXDOMAIN`). |
| 🔍 **Tech Stack Fingerprinting** | Otomatis mendeteksi teknologi web server (*Nginx, Apache, IIS, Cloudflare, LiteSpeed*) dan framework/CMS (*WordPress, Laravel, CodeIgniter, Moodle, ASP.NET*). |
| 🌐 **Passive Subdomain Harvester Pro** | Menarik seluruh subdomain publik via *Certificate Transparency Logs (crt.sh)* secara instan, 100% pasif, tanpa menyentuh server target. |
| 🛰️ **Live Discovery Feed (`pull-new`)** | Menemukan subdomain dan web instansi baru yang baru saja menerbitkan sertifikat SSL di internet dalam hitungan hari terakhir. |
| 🧹 **Smart Sanitizer & Deduplicator** | Memperbaiki daftar target yang rusak, memisahkan domain yang tergabung tanpa spasi, membuang URL prefix (`http://`, `www.`), dan menyaring file non-domain. |
| 🎯 **Google Dorks Generator** | Template dork terarah untuk mencari dokumen terbuka sensitif (*PDF, XLS, SK, Anggaran*), portal login admin/SSO, dan direktori *Index Of*. |
| 📁 **Multi-Format Export & Lazyhunter Ready** | Ekspor hasil dalam format `.txt`, `.csv` (spreadsheet ready), `.json`, atau langsung membuat struktur folder target (`target_output/<domain>/`). |

---

## 🚀 Instalasi Cepat

### 1. Clone Repositori
```bash
git clone https://github.com/wh4/reconsensei.git
cd reconsensei
```

### 2. Jalankan Script Instalasi Otomatis
```bash
chmod +x install.sh
./install.sh
```

*Atau instal manual ke binary PATH Anda:*
```bash
chmod +x reconsensei.py
mkdir -p ~/.local/bin
ln -sf $(pwd)/reconsensei.py ~/.local/bin/reconsensei
```

Pastikan `~/.local/bin` sudah ada di `$PATH` Anda (biasanya otomatis di Parrot OS / Kali Linux / Ubuntu).

---

## 🎮 Cara Penggunaan (Usage)

ReconSensei dapat dioperasikan dalam **2 Mode**:

### Mode 1: Menu Interaktif Terminal (TUI)
Cukup ketik perintah berikut di terminal mana saja:
```bash
reconsensei
```

Akan muncul Dek Operasi Intelijen bernomor lengkap:
```text
┌──[ DEK OPERASI INTELIJEN & ENUMERASI TARGET ]─────────────────────────────────────────┐
│  [01] 🏛️  Katalog Domain Pemerintah (.go.id) — 38 Provinsi & Seluruh Kab/Kota       │
│  [02] 🎓  Katalog Perguruan Tinggi (.ac.id) — PTN, PTS & Poltekkes Kemenkes          │
│  [03] 🛡️  Katalog Subdomain CSIRT Resmi (csirt.*.go.id)                            │
│  [04] ⚡  Live Probing & Tech Fingerprint Engine 3.0 [KILLER]                        │
│  [05] 🌐  Passive Subdomain Harvester (crt.sh Certificate Engine) [PRO]              │
│  [06] 🛰️  Live Discovery & New Cert Feed (pull-new) [AUTO-UPGRADE]                   │
│  [07] ➕  Inject Custom Target ke Database Lokal (reconsensei add)                  │
│  [08] 🔍  Pencarian Cepat Domain (Search Keyword / Regex)                           │
│  [09] 🧹  Smart Deduplicator & Normalizer (Memperbaiki File Tergabung/Corrupt)      │
│  [10] 🎯  Google Dorks Generator (Advanced Passive Intelligence)                    │
│  [11] 📁  Export Struktur Target Folder (Lazyhunter / Target Output)                │
│  [00] 🚪  Terminate Session / Keluar                                               │
└──────────────────────────────────────────────────────────────────────────────────────┘
```

---

### Mode 2: Perintah CLI Langsung (Scriptable / Pipeline)

ReconSensei sangat mudah diintegrasikan ke dalam skrip otomatisasi bash Anda:

#### 1. Live Probing File Target
Menguji daftar target dengan 25 thread paralel:
```bash
reconsensei probe -f targets.txt -w 25 -o hasil_scan
```
*Output: Menghasilkan `hasil_scan_alive.txt`, `hasil_scan_report.csv`, dan `hasil_scan_report.json`.*

#### 2. Probe Target Langsung
```bash
reconsensei probe -t jabarprov.go.id,itb.ac.id,ugm.ac.id
```

#### 3. Tarik Subdomain Pasif (via crt.sh)
```bash
reconsensei crt itb.ac.id
```

#### 4. Deteksi Web & Sertifikat Baru Terbit (`pull-new`)
Mencari domain/subdomain baru yang baru didaftarkan di internet:
```bash
reconsensei pull-new go.id
reconsensei pull-new ac.id
```

#### 5. Cari Domain Berdasarkan Kata Kunci
```bash
reconsensei search "surabaya"
reconsensei search "csirt"
```

#### 6. Ekspor Katalog Per Wilayah / Kategori
```bash
# Ekspor seluruh Pemda di Pulau Kalimantan
reconsensei list --category pemerintah --region kalimantan -o kalimantan.txt

# Ekspor seluruh CSIRT resmi se-Indonesia
reconsensei list --category csirt -o csirt_indonesia.txt
```

#### 7. Sanitasi, Deduplikasi & Perbaikan File Rusak
Membersihkan spasi, port, protokol `http://` / `www.`, memisahkan kata tergabung, dan membuang duplikat:
```bash
reconsensei merge list1.txt list2.txt corrupt_file.txt -o clean_targets.txt
```

#### 8. Tambahkan Target Kustom ke Database
```bash
reconsensei add kampusbaru.ac.id -c pendidikan
```

---

## 📂 Struktur Repositori

```
reconsensei/
├── reconsensei.py         # Skrip utama (CLI & TUI Engine)
├── install.sh             # Skrip instalasi satu langkah
├── requirements.txt       # Ketergantungan (Pure Python 3 standard library!)
├── README.md              # Dokumentasi lengkap
├── LICENSE                # Lisensi MIT
└── data/
    └── domains.json       # Database terkurasi 955+ domain resmi Indonesia
```

---

## 🛠️ Persyaratan Sistem

- **Sistem Operasi**: Linux (Parrot Security OS, Kali Linux, Ubuntu, Debian, Arch, Fedora) atau macOS.
- **Python**: Python 3.8 ke atas.
- **Dependensi Tambahan**: **ZERO external dependencies!** Menggunakan modul bawaan Python (`urllib`, `socket`, `ssl`, `concurrent.futures`, `json`, `csv`) sehingga sangat ringan, portabel, dan langsung jalan tanpa perlu `pip install`.

---

## ⚖️ Disclaimer Hukum & Etika (Legal Disclaimer)

> **PENTING**: Tool ini dikembangkan semata-mata untuk tujuan **edukasi, riset keamanan siber defensif, inventarisasi aset resmi, dan pengujian program Bug Bounty / Vulnerability Disclosure Program (VDP)** yang sah secara hukum. Pengguna bertanggung jawab penuh atas segala tindakan dan aktivitas yang dilakukan menggunakan tool ini. Penulis/pengembang tidak bertanggung jawab atas segala bentuk penyalahgunaan di luar koridor hukum dan etika.

---

## 👤 Author & Maintainer

- **Operator / Creator**: **wh4**
- **Platform**: Parrot OS / Debian GNU/Linux
- **Repository**: [https://github.com/wh4/reconsensei](https://github.com/wh4/reconsensei)

---
<p align="center">
  <b>ReconSensei v3.0 [KILLER EDITION]</b> — <i>Recon Smart, Hunt Hard, Stay Ethical. ⚔️</i>
</p>
