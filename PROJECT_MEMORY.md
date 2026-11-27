# PROJECT_MEMORY — ReconSensei v1.0

Dokumen ini adalah **memori konteks portabel (Single Source of Truth)** untuk proyek **ReconSensei**.
Tujuannya: apabila operator berpindah **AI assistant**, **device**, atau **akun**, dokumen ini memungkinkan AI atau developer berikutnya langsung memahami identitas proyek, arsitektur kode, alur logika, riwayat keputusan, keterbatasan teknis saat ini, dan rencana pengembangan (*upgrade/revisi*) tanpa harus menebak dari awal.

---

## 1. Identitas & Filosofi Proyek

| Atribut | Nilai |
| :--- | :--- |
| **Nama Proyek** | ReconSensei |
| **Versi Resmi Saat Ini** | `1.0.0` (`v1.0`) |
| **Operator / Owner** | `wh4` |
| **Lingkungan Utama** | Parrot OS / Debian GNU/Linux (`~/.local/bin/reconsensei`) |
| **Bahasa & Runtime** | Python 3.8+ (**Pure Standard Library / Zero External Dependencies**) |
| **Repo Lokal** | `/home/wh4/tools/reconsensei` |
| **Remote / Referensi** | `https://github.com/Arappp118/id-reconsensei.git` |
| **Ruang Lingkup** | OSINT pasif, manajemen inventaris domain Indonesia (`.go.id`, `.ac.id`, `.sch.id`, CSIRT), sanitasi target, dan live DNS/HTTP status probing. |

### Prinsip Desain Wajib Dipertahankan (Kecuali Diminta Dirombak)
1. **Zero External Dependencies**: Jangan menambah library pihak ketiga (`requests`, `rich`, `httpx`, `beautifulsoup4`, dll.) kecuali user secara eksplisit meminta migrasi ke virtualenv/pip. Portabilitas tanpa `pip install` adalah keunggulan utama v1.0.
2. **Dual Mode**: Setiap fitur inti sebaiknya tetap bisa diakses baik dari **TUI Interaktif** (`reconsensei`) maupun **CLI Subcommands** (`reconsensei <cmd>`).
3. **Estetika Terminal**: Gaya cyberpunk / hacker terminal berwarna ANSI (`G_NEON`, `C_CYAN`, `P_PURP`, `Y_GOLD`, `R_RED`, `R_FIRE`, `D_GREY`, `W_WHITE`) dengan prompt `wh4@reconsensei`.
4. **Bahasa UI**: Bahasa Indonesia untuk pesan interaksi, menu, status, dan dokumentasi; istilah teknis keamanan siber tetap menggunakan standar industri (DNS, CNAME, NXDOMAIN, CT Logs, VDP).

---

## 2. Riwayat Perubahan & Keputusan Penting

- **Initial Commit (`21141fd`)**: Proyek awalnya diberi label `v3.0.0-PRO [KILLER EDITION]` pada header/banner/README/install script (dan `v2.5` pada konfigurasi skill eksternal lama).
- **Normalisasi ke v1.0 (`v1.0.0`)**:
  - User meminta versi diseragamkan menjadi **versi 1.0 (`v1.0` / `1.0.0`)** sebagai rilis baseline resmi pertama yang rapi dan terstruktur.
  - Perubahan telah diterapkan pada:
    - `reconsensei.py`: `VERSION = "1.0.0"`, banner/docstring header, `User-Agent` (`ReconSensei-v1.0`), prompt `wh4@reconsensei`, label `Engine 1.0`.
    - `install.sh` & `requirements.txt`: label versi diubah ke `v1.0`.
    - `README.md`: ditulis ulang menjadi dokumentasi lengkap berisi Overview, Fitur, Alur/Flow (Mermaid), Algoritma/Logika internal, Cara Penggunaan TUI & CLI, dan Struktur Repo.
    - `PROJECT_MEMORY.md`: dibuat sebagai memori percakapan & konteks jangka panjang lintas AI/device/akun.

---

## 3. Struktur File & Skema Data

```text
/home/wh4/tools/reconsensei/
├── reconsensei.py       # Monolith engine (880 baris): TUI, CLI parser, prober, CT harvester, sanitizer
├── install.sh           # Installer bash: chmod +x & symlink ke ~/.local/bin/reconsensei
├── requirements.txt     # Catatan versi minimum Python (python>=3.8)
├── README.md            # Dokumentasi user & teknis lengkap
├── PROJECT_MEMORY.md    # File ini (AI & developer handover memory)
├── .gitignore           # Mengabaikan __pycache__, *.pyc, *.txt (kecuali requirements.txt), *.csv, probe_results*, target_output/
└── data/
    └── domains.json     # Database lokal JSON list of objects (955 entri saat v1.0)
```

### Skema `data/domains.json`
Setiap item adalah dictionary dengan 5 field:
```json
{
  "domain": "acehbaratkab.go.id",
  "category": "pemerintah",
  "subcategory": "pemda",
  "region": "sumatera",
  "name": "Acehbarat Kabupaten"
}
```

**Statistik Database Saat v1.0 (Total: 955 entri):**
- **`category`**:
  - `pemerintah`: 632
  - `pendidikan`: 285
  - `csirt`: 29
  - `sekolah`: 9
- **`subcategory`**:
  - `pemda`: 489, `pts`: 217, `pusat`: 141, `ptn`: 37, `politeknik_poltekkes`: 31, `csirt`: 29, `sekolah`: 9, `pemprov`: 2
- **`region`**:
  - `nasional`: 323, `pusat_dan_kementerian`: 141, `jawa`: 116, `sulawesi`: 108, `sumatera`: 94, `kalimantan`: 56, `bali_nusa_tenggara`: 52, `papua`: 46, `maluku`: 19

---

## 4. Peta Fungsi & Logika di `reconsensei.py`

| Fungsi | Tugas Utama | Detail Penting / Edge Cases |
| :--- | :--- | :--- |
| `watermark_header()`, `watermark_footer()`, `prompt()` | Rendering ASCII banner, footer, dan prompt input | `prompt()` menangkap `KeyboardInterrupt`/`EOFError` dan mengembalikan `"0"`. |
| `load_database()`, `save_database()` | Baca/tulis `data/domains.json` | Menggunakan path relatif `TOOL_DIR / "data" / "domains.json"` via `Path(__file__).resolve().parent`. |
| `clean_domain(raw)` | Validasi & normalisasi satu domain | Hapus `*.`, skema `://`, path `/`, port `:`, query `?`, prefix `www.`. Tolak `NON_DOMAIN_EXTENSIONS`, IPv4, dan domain tidak valid. |
| `extract_all_domains_from_text(text)` | Ekstraktor domain massal dari teks mentah/corrupt | Menyisipkan `\n` setelah TLD Indonesia (`.go.id`, `.ac.id`, `.sch.id`, `.desa.id`, `.or.id`, `.my.id`, `.web.id`, `.co.id`, `.biz.id`) dan `.edu` jika menempel dengan huruf/angka berikutnya. |
| `detect_technologies(headers, body)` | Fingerprinting server & CMS/framework | Mengecek `Server`, `cf-ray`, `Set-Cookie`, `X-Powered-By`, `x-aspnet`, dan substring HTML body. |
| `probe_single_target(domain, timeout=4)` | Uji DNS + HTTP/HTTPS satu target | `gethostbyname` + `gethostbyname_ex` (CNAME). HTTPS dicoba duluan dengan `ssl.CERT_NONE`; fallback HTTP hanya jika koneksi gagal. Membaca max 16KB body (4KB pada `HTTPError`). |
| `run_live_prober(domain_list, max_workers=25, export_prefix="probe_results")` | Eksekusi paralel probing & ekspor | `ThreadPoolExecutor` + `as_completed`. Menangani `Ctrl+C` dengan `shutdown(wait=False, cancel_futures=True)`. Di akhir meminta input interaktif `ekspor_opsi` (`1` `.txt`, `2` `.csv`, `3` `.json`). |
| `run_passive_subdomain_harvester(target_domain)` | Tarik subdomain dari `crt.sh` | Endpoint `https://crt.sh/?q=%.{target}&output=json`, timeout 15s. Opsi lanjut: simpan `.txt`, probe, atau buat folder lazyhunter. |
| `run_discovery_feed(zone_type="go.id")` | Cari sertifikat/domain baru (`pull-new`) | Mengambil maks `data[:500]` dari `crt.sh`, membandingkan dengan `domains.json`, opsi auto-inject ke DB. |
| `add_custom_target(domain, category=None, region="nasional")` | Tambah 1 domain ke `domains.json` | Jika `category=None`, otomatis menebak dari kata `"csirt"` atau suffix `go.id`/`ac.id`/`sch.id` (fallback `"kustom"`). |
| `create_lazyhunter_folders(domains, default_dir="./target_output")` | Buat folder target per domain | Meminta path direktori secara interaktif via `prompt()`. |
| `sanitize_files(file_paths, output_file)` | Gabung, bersihkan, dan deduplikasi file | Menggabungkan banyak file ke satu file `.txt` terurut unik. |
| `interactive_loop()` | Loop menu utama TUI (`[00]`–`[11]`) | Memuat `db` sekali di awal dan reload setelah opsi `[07] add`. |
| `main()` | Parser `argparse` & dispatcher CLI | Subcommands: `probe`, `crt`, `pull-new`, `add`, `search`, `merge`, `list`, plus `-v/--version`. |

---

## 5. Keterbatasan Diketahui & Backlog Upgrade (Penting untuk Revisi Berikutnya)

Jika operator meminta **perombakan, update, atau upgrade (misal ke v1.1 / v2.0)**, berikut daftar hal konkret yang sudah teridentifikasi dari kode v1.0:

1. **CLI Non-Interaktif Terhambat Prompt di Akhir Fungsi**:
   - `reconsensei probe ...`, `reconsensei crt ...`, `reconsensei pull-new ...` memanggil `prompt()` di akhir eksekusi (`ekspor_opsi`, `aksi`). Ini kurang ramah jika dijalankan dalam *bash pipeline* atau cronjob otomatis.
   - **Ide Upgrade**: Tambah flag `--format txt|csv|json|all`, `--no-interactive` / `--yes`, dan parameter `--zone` langsung tanpa prompt ulang di `pull-new` CLI.
2. **Fallback `master_target_tambahan.txt` di TUI Menu `[04]`**:
   - Opsi `[1]` pada menu Live Prober di `interactive_loop()` menggunakan `Path.home() / "master_target_tambahan.txt"`.
   - **Ide Upgrade**: Tambahkan opsi konfigurasi via variabel environment `RECONSENSEI_EXTRA_FILE`.
3. **Keterbatasan Query `crt.sh` pada Zone Besar**:
   - Query `%.go.id` sering mengalami rate-limit, HTTP 502/503, atau JSON besar yang timeout (20 detik). Selain itu `run_discovery_feed()` memotong hasil pada `data[:500]` tanpa pengurutan tanggal sertifikat terbaru (`entry_timestamp`).
   - **Ide Upgrade**: Tambah retry/backoff, dukungan sumber CT alternatif (mis. CertSpotter API publik), dan sortir berdasarkan `id` / `entry_timestamp` terbaru.
4. **Ketidaksinkronan Data `subcategory` Pemprov**:
   - Pada `domains.json`, hanya 2 entri yang ber-`subcategory: "pemprov"`, sementara sebagian provinsi lain masuk di `pemda` atau `pusat`. Menu `[11]` opsi `1. Pemprov (38)` memfilter `r.get("subcategory") == "pemprov"`, sehingga hanya akan mengambil 2 domain itu saja sampai datanya dirapikan.
   - **Ide Upgrade**: Audit dan normalisasi tag `subcategory` pada `data/domains.json` untuk 38 provinsi Indonesia.
5. **Tech Fingerprinting Dasar & Timeout**:
   - `detect_technologies()` saat ini mendeteksi 14 signature dasar pada header dan 16KB pertama HTML. Belum mendeteksi WAF spesifik, JS frameworks modern (React/Next.js/Vue), atau HTTP redirect chain secara penuh (`urlopen` default mengikuti redirect secara internal kecuali `HTTPError` 3xx atau bisa dicek via `resp.geturl()`).
6. **File Eksternal Terkait (Di Luar Repo)**:
   - Di mesin lokal `wh4`, terdapat skill config lama di `/home/wh4/.gemini/config/skills/reconsensei/SKILL.md` yang masih menyebut `v2.5`. Jika operator ingin menyelaraskan skill tersebut dengan v1.0, update file skill tersebut secara terpisah.
7. **Belum Ada Unit Test & Modularisasi**:
   - Seluruh kode masih berada dalam 1 file (`reconsensei.py`). Untuk perombakan besar (mis. v2.0), sebaiknya dipecah menjadi paket `reconsensei/` (`cli.py`, `tui.py`, `prober.py`, `harvester.py`, `sanitizer.py`, `db.py`) dan ditambahkan `tests/` menggunakan `unittest` bawaan Python.
8. **`requirements.txt`**:
   - Saat ini berisi `python>=3.8` sebagai dokumentasi (bukan format paket PyPI valid untuk `pip install -r`). Biarkan demikian selama proyek 100% stdlib, atau ubah jika nanti memakai dependensi eksternal.

---

## 6. Prompt Handover (Copy-Paste Jika Pindah AI / Device / Akun)

Gunakan prompt di bawah ini saat memulai sesi baru dengan AI manapun:

> "Saya sedang mengembangkan tool Python CLI/TUI bernama **ReconSensei v1.0** di folder proyek ini (`/home/wh4/tools/reconsensei`). Sebelum melakukan perubahan apa pun, baca file `PROJECT_MEMORY.md`, `README.md`, dan `reconsensei.py` agar kamu memahami arsitektur, alur logika, batasan zero-dependency, skema `data/domains.json`, dan backlog upgrade yang ada. Setelah kamu paham, saya ingin melakukan: [TULIS TUJUAN UPDATE / REVISI / PEROMBAKAN DI SINI]."
