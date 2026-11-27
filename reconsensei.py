#!/usr/bin/env python3
"""
================================================================================
  ██████╗ ███████╗ ██████╗ ██████╗ ███╗   ██╗███████╗███████╗███╗   ██╗███████╗███████╗██╗
  ██╔══██╗██╔════╝██╔════╝██╔═══██╗████╗  ██║██╔════╝██╔════╝████╗  ██║██╔════╝██╔════╝██║
  ██████╔╝█████╗  ██║     ██║   ██║██╔██╗ ██║███████╗█████╗  ██╔██╗ ██║███████╗█████╗  ██║
  ██╔══██╗██╔══╝  ██║     ██║   ██║██║╚██╗██║╚════██║██╔══╝  ██║╚██╗██║╚════██║██╔══╝  ██║
  ██║  ██║███████╗╚██████╗╚██████╔╝██║ ╚████║███████║███████╗██║ ╚████║███████║███████╗██║
  ╚═╝  ╚═╝╚══════╝ ╚═════╝ ╚═════╝ ╚═╝  ╚═══╝╚══════╝╚══════╝╚═╝  ╚═══╝╚══════╝╚══════╝╚═╝
================================================================================
  RECONSENSEI v1.0 — ULTIMATE OSINT & ASSET INTELLIGENCE DECK
  OPERATOR : wh4
  SYSTEM   : PARROT OS / DEBIAN GNU/LINUX
  SCOPE    : LIVE PROBING, ASSET INVENTORY, CT LOG HARVESTER, TECH DETECTOR
================================================================================
"""

import os
import sys
import json
import time
import socket
import ssl
import csv
import re
import argparse
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
import urllib.request
import urllib.error

VERSION = "1.0.0"

# Global network timeout
socket.setdefaulttimeout(3.5)

# Paths
TOOL_DIR = Path(__file__).resolve().parent
DATA_PATH = TOOL_DIR / "data" / "domains.json"

# ANSI Cyberpunk Colors
RESET   = "\033[0m"
BOLD    = "\033[1m"
DIM     = "\033[2m"
ITALIC  = "\033[3m"
UNDER   = "\033[4m"

G_NEON  = "\033[38;5;46m"    # Matrix Lime
G_DARK  = "\033[38;5;34m"    # Deep Forest Green
C_CYAN  = "\033[38;5;51m"    # Cyber Blue
C_TEAL  = "\033[38;5;37m"    # Teal
P_PURP  = "\033[38;5;141m"   # Neon Violet
R_RED   = "\033[38;5;196m"   # Alert Red
R_FIRE  = "\033[38;5;208m"   # Flame Orange
Y_GOLD  = "\033[38;5;220m"   # Cyber Gold
D_GREY  = "\033[38;5;240m"   # Dim Grey
W_WHITE = "\033[38;5;255m"   # Bright White

NON_DOMAIN_EXTENSIONS = {
    ".txt", ".zip", ".pdf", ".png", ".jpg", ".jpeg", ".sh", ".py",
    ".tar", ".gz", ".json", ".csv", ".md", ".log", ".bak", ".rar"
}

def clear_screen():
    os.system("clear" if os.name == "posix" else "cls")

def watermark_header():
    ascii_art = rf"""{G_NEON}{BOLD}
   ██████╗ ███████╗ ██████╗ ██████╗ ███╗   ██╗███████╗███████╗███╗   ██╗███████╗███████╗██╗
   ██╔══██╗██╔════╝██╔════╝██╔═══██╗████╗  ██║██╔════╝██╔════╝████╗  ██║██╔════╝██╔════╝██║
   ██████╔╝█████╗  ██║     ██║   ██║██╔██╗ ██║███████╗█████╗  ██╔██╗ ██║███████╗█████╗  ██║
   ██╔══██╗██╔══╝  ██║     ██║   ██║██║╚██╗██║╚════██║██╔══╝  ██║╚██╗██║╚════██║██╔══╝  ██║
   ██║  ██║███████╗╚██████╗╚██████╔╝██║ ╚████║███████║███████╗██║ ╚████║███████║███████╗██║
   ╚═╝  ╚═╝╚══════╝ ╚═════╝ ╚═════╝ ╚═╝  ╚═══╝╚══════╝╚══════╝╚═╝  ╚═══╝╚══════╝╚══════╝╚═╝{RESET}
 {D_GREY}[─── {P_PURP}{BOLD}KILLER OSINT DECK{D_GREY} ─── {C_CYAN}{BOLD}LIVE TARGET & ASSET INTELLIGENCE{D_GREY} ─── {Y_GOLD}{BOLD}v{VERSION}{D_GREY} ───]{RESET}
 {D_GREY}├── {W_WHITE}OPERATOR  :{RESET} {G_NEON}{BOLD}wh4{RESET} {D_GREY}│ PARROT SEC / LINUX KERNEL{RESET}
 {D_GREY}├── {W_WHITE}CAPABILITY:{RESET} {C_CYAN}Passive CT-Harvester, Live Status, Tech Detector, Multi-Export{RESET}
 {D_GREY}└── {W_WHITE}DATABASE  :{RESET} {Y_GOLD}955+ Verified Domains (.go.id, .ac.id, .sch.id, CSIRT){RESET}
{D_GREY}────────────────────────────────────────────────────────────────────────────────────────{RESET}"""
    print(ascii_art)

def watermark_footer():
    print(f"\n{D_GREY}────────────────────────────────────────────────────────────────────────────────────────{RESET}")
    print(f"{D_GREY}[ {G_NEON}⚔️  RECONSENSEI v{VERSION}{D_GREY} // {C_CYAN}INTEL TERMINAL{D_GREY} // {Y_GOLD}wh4@parrot{D_GREY} // {P_PURP}ETHICAL HUNTER{D_GREY} ]{RESET}")

def prompt(text=""):
    try:
        return input(f"{G_DARK}┌─[{G_NEON}wh4@reconsensei{G_DARK}]─[{C_CYAN}{text or '~'}{G_DARK}]\n{G_DARK}└──╼ {G_NEON}⚡ {RESET}").strip()
    except (KeyboardInterrupt, EOFError):
        print(f"\n{Y_GOLD}[!] Input dibatalkan.{RESET}")
        return "0"

def load_database():
    if not DATA_PATH.exists():
        print(f"{R_RED}[!] Database tidak ditemukan di {DATA_PATH}{RESET}")
        return []
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def save_database(data):
    DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(DATA_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

def clean_domain(raw):
    if not raw:
        return None
    d = raw.strip().lower()
    if not d or d.startswith("#"):
        return None
    while d.startswith("*."):
        d = d[2:]
    if "://" in d:
        d = d.split("://")[1]
    d = d.split("/")[0].split(":")[0].split("?")[0]
    if d.startswith("www."):
        d = d[4:]
    if any(d.endswith(ext) for ext in NON_DOMAIN_EXTENSIONS):
        return None
    if "." in d and not re.match(r"^\d+\.\d+\.\d+\.\d+$", d) and re.match(r"^[a-z0-9][a-z0-9.-]+\.[a-z]{2,}$", d):
        return d
    return None

def extract_all_domains_from_text(text):
    """
    Robust boundary-aware extractor that handles concatenated domains seamlessly.
    """
    text = re.sub(r"(\.(?:go|ac|sch|desa|or|my|web|co|biz)\.id)(?=[a-zA-Z0-9])", r"\1\n", text, flags=re.IGNORECASE)
    text = re.sub(r"(\.edu)(?=[a-zA-Z0-9])", r"\1\n", text, flags=re.IGNORECASE)
    
    extracted = []
    tokens = re.findall(r"([a-zA-Z0-9*](?:[a-zA-Z0-9-]*\.)+[a-zA-Z]{2,})", text)
    for t in tokens:
        cd = clean_domain(t)
        if cd:
            extracted.append(cd)
    return list(dict.fromkeys(extracted))

def detect_technologies(headers, body=""):
    techs = []
    srv = headers.get("Server", "").lower()
    all_cookies = " ".join(headers.get_all("Set-Cookie") or [headers.get("Set-Cookie", "")]).lower()
    powered = headers.get("X-Powered-By", "").lower()
    
    # Server / Infrastructure
    if "nginx" in srv: techs.append("Nginx")
    elif "apache" in srv: techs.append("Apache")
    elif "iis" in srv or "microsoft" in srv: techs.append("IIS")
    elif "cloudflare" in srv or "cf-ray" in headers: techs.append("Cloudflare")
    elif "litespeed" in srv: techs.append("LiteSpeed")
    elif "openresty" in srv: techs.append("OpenResty")
    
    # Frameworks / CMS / Stacks
    if "php" in powered: techs.append("PHP")
    if "asp.net" in powered or "x-aspnet" in headers: techs.append("ASP.NET")
    if "laravel_session" in all_cookies or "laravel" in body.lower(): techs.append("Laravel")
    if "ci_session" in all_cookies or "codeigniter" in body.lower(): techs.append("CodeIgniter")
    if "wp-content" in body.lower() or "wordpress" in body.lower(): techs.append("WordPress")
    if "joomla" in body.lower(): techs.append("Joomla")
    if "moodle" in body.lower(): techs.append("Moodle")
    if "drupal" in body.lower(): techs.append("Drupal")
    
    return list(dict.fromkeys(techs))

def save_to_file(domains, default_filename="target_list.txt"):
    if not domains:
        print(f"{Y_GOLD}[!] Tidak ada target untuk disimpan.{RESET}")
        return
    
    print(f"\n{C_CYAN}{BOLD}[+] EXPORT TARGET INVENTORY{RESET}")
    try:
        fn = input(f"{D_GREY}Nama file output [{Y_GOLD}{default_filename}{D_GREY}]: {RESET}").strip()
    except (KeyboardInterrupt, EOFError):
        print(f"\n{Y_GOLD}[!] Ekspor dibatalkan.{RESET}")
        return
        
    if not fn:
        fn = default_filename
    
    out_path = Path(fn).expanduser().resolve()
    try:
        with open(out_path, "w", encoding="utf-8") as f:
            for d in sorted(set(domains)):
                f.write(f"{d}\n")
        print(f"{G_NEON}[✓] Berhasil menyimpan {len(set(domains))} domain unik ke: {W_WHITE}{BOLD}{out_path}{RESET}")
        print(f"{C_CYAN}[i] Siap dipakai: {Y_GOLD}nano {fn}{RESET}{C_CYAN} atau dimasukkan ke target lazyhunter.{RESET}")
    except Exception as e:
        print(f"{R_RED}[✗] Gagal menulis file: {e}{RESET}")

# ------------------------------------------------------------------------------
# MULTITHREADED LIVE PROBE ENGINE 1.0
# ------------------------------------------------------------------------------
def probe_single_target(domain, timeout=4):
    target = clean_domain(domain)
    if not target:
        return None
    
    res = {
        "domain": target,
        "status": "DEAD",
        "code": 0,
        "ip": "-",
        "cname": "-",
        "title": "DNS Unresolved",
        "server": "-",
        "techs": [],
        "redirect": "-"
    }
    
    # DNS Resolution
    try:
        ip = socket.gethostbyname(target)
        res["ip"] = ip
        try:
            host_info = socket.gethostbyname_ex(target)
            if host_info and host_info[0] != target:
                res["cname"] = host_info[0]
        except Exception:
            pass
    except (socket.gaierror, socket.timeout):
        res["title"] = "NXDOMAIN / Dead Host"
        return res
    except Exception as e:
        res["title"] = f"DNS Error ({e})"
        return res
        
    res["status"] = "ALIVE"
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    
    for proto in ["https://", "http://"]:
        url = f"{proto}{target}"
        req = urllib.request.Request(
            url,
            headers={
                "User-Agent": "Mozilla/5.0 (X11; Linux x86_64; ReconSensei-v1.0) AppleWebKit/537.36 Chrome/122.0 Safari/537.36",
                "Accept": "*/*"
            }
        )
        try:
            with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
                res["code"] = resp.getcode()
                res["server"] = resp.headers.get("Server", "-")
                body = resp.read(16384).decode("utf-8", errors="ignore")
                m = re.search(r"<title[^>]*>(.*?)</title>", body, re.IGNORECASE | re.DOTALL)
                if m:
                    t = m.group(1).replace("\n", " ").replace("\r", " ").strip()
                    res["title"] = (t[:45] + "..") if len(t) > 45 else t
                else:
                    res["title"] = "No Title"
                res["techs"] = detect_technologies(resp.headers, body)
                break
        except urllib.error.HTTPError as he:
            res["code"] = he.code
            res["server"] = he.headers.get("Server", "-") if hasattr(he, "headers") else "-"
            res["redirect"] = he.headers.get("Location", "-") if hasattr(he, "headers") else "-"
            res["techs"] = detect_technologies(he.headers) if hasattr(he, "headers") else []
            res["title"] = f"HTTP {he.code}"
            try:
                err_body = he.read(4096).decode("utf-8", errors="ignore")
                m = re.search(r"<title[^>]*>(.*?)</title>", err_body, re.IGNORECASE | re.DOTALL)
                if m:
                    t = m.group(1).replace("\n", " ").replace("\r", " ").strip()
                    res["title"] = f"HTTP {he.code}: {(t[:35] + '..') if len(t) > 35 else t}"
            except Exception:
                pass
            break
        except Exception:
            continue
            
    if res["code"] == 0:
        res["status"] = "TIMEOUT"
        res["title"] = "Port 80/443 Closed / Timed Out"
        
    return res

def run_live_prober(domain_list, max_workers=25, export_prefix="probe_results"):
    total = len(domain_list)
    if total == 0:
        print(f"{Y_GOLD}[!] Tidak ada target untuk di-probe.{RESET}")
        return
        
    print(f"\n{C_CYAN}{BOLD}[⚡ LIVE PROBING & FINGERPRINTING ENGINE 1.0 ⚡]{RESET}")
    print(f"{D_GREY}├── Targets : {W_WHITE}{total} domains{RESET}")
    print(f"{D_GREY}├── Threads : {W_WHITE}{max_workers} concurrent workers{RESET}")
    print(f"{D_GREY}└── Engine  : DNS + Dual-HTTP/HTTPS + Banner + Title + Tech Stack{RESET}")
    print(f"{D_GREY}────────────────────────────────────────────────────────────────────────────────────────{RESET}\n")
    
    results = []
    alive_domains = []
    dead_domains = []
    
    start_time = time.time()
    
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = {executor.submit(probe_single_target, d): d for d in domain_list}
        done = 0
        
        try:
            for future in as_completed(futures):
                done += 1
                res = future.result()
                if not res:
                    continue
                results.append(res)
                
                code = res["code"]
                dom = res["domain"]
                title = res["title"]
                ip = res["ip"]
                techs = ",".join(res["techs"]) if res["techs"] else "-"
                
                if code in [200, 201, 204]:
                    tag = f"{G_NEON}[ 200 OK ]{RESET}"
                    alive_domains.append(dom)
                elif code in [301, 302, 307, 308]:
                    tag = f"{Y_GOLD}[ {code} MOV]{RESET}"
                    alive_domains.append(dom)
                elif code in [401, 403]:
                    tag = f"{P_PURP}[ {code} PRV]{RESET}"
                    alive_domains.append(dom)
                elif code >= 500:
                    tag = f"{R_RED}[ {code} ERR]{RESET}"
                    alive_domains.append(dom)
                elif res["status"] == "DEAD":
                    tag = f"{D_GREY}[  DEAD   ]{RESET}"
                    dead_domains.append(dom)
                else:
                    tag = f"{R_FIRE}[ TIMEOUT ]{RESET}"
                    dead_domains.append(dom)
                    
                print(f"{tag} {W_WHITE}{dom:<30}{RESET} {C_CYAN}{ip:<15}{RESET} {P_PURP}[{techs:<12}]{RESET} {D_GREY}|{RESET} {Y_GOLD}{title}{RESET}")
        except KeyboardInterrupt:
            print(f"\n{R_FIRE}[!] Probing dihentikan lebih awal oleh pengguna (Ctrl+C). Menyimpan hasil yang sudah didapat...{RESET}")
            executor.shutdown(wait=False, cancel_futures=True)
            
    elapsed = time.time() - start_time
    print(f"\n{D_GREY}────────────────────────────────────────────────────────────────────────────────────────{RESET}")
    print(f"{G_NEON}[✓] Scan Selesai dalam {elapsed:.2f}s!{RESET} {G_NEON}Alive: {len(alive_domains)}{RESET} {D_GREY}│{RESET} {R_RED}Dead/Unreachable: {len(dead_domains)}{RESET}")
    
    if alive_domains:
        print(f"\n{P_PURP}[ OPSI EKSPOR LAPORAN PROBER ]:{RESET}")
        print(f" {G_NEON}[1]{RESET} Ekspor Target ALIVE (.txt)")
        print(f" {G_NEON}[2]{RESET} Ekspor Laporan Lengkap (.csv - Excel/VDP Ready)")
        print(f" {G_NEON}[3]{RESET} Ekspor Metadata Lengkap (.json)")
        print(f" {D_GREY}[Enter]{RESET} Lewati")
        
        act = prompt("ekspor_opsi")
        if act == "1":
            out_fn = f"{export_prefix}_alive.txt"
            with open(out_fn, "w") as f:
                for d in sorted(set(alive_domains)):
                    f.write(f"{d}\n")
            print(f"{G_NEON}[✓] {len(alive_domains)} domain aktif disimpan ke: {W_WHITE}{out_fn}{RESET}")
        elif act == "2":
            out_fn = f"{export_prefix}_report.csv"
            with open(out_fn, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["Domain", "Status", "Code", "IP", "Server", "Tech Stack", "Title"])
                for r in results:
                    writer.writerow([r["domain"], r["status"], r["code"], r["ip"], r["server"], ",".join(r["techs"]), r["title"]])
            print(f"{G_NEON}[✓] Laporan CSV disimpan ke: {W_WHITE}{out_fn}{RESET}")
        elif act == "3":
            out_fn = f"{export_prefix}_report.json"
            with open(out_fn, "w", encoding="utf-8") as f:
                json.dump(results, f, indent=2)
            print(f"{G_NEON}[✓] Laporan JSON disimpan ke: {W_WHITE}{out_fn}{RESET}")

# ------------------------------------------------------------------------------
# PASSIVE SUBDOMAIN HARVESTER & AUTO-PROBE (crt.sh Engine)
# ------------------------------------------------------------------------------
def run_passive_subdomain_harvester(target_domain):
    target = clean_domain(target_domain)
    if not target:
        print(f"{R_RED}[!] Target domain tidak valid.{RESET}")
        return []
        
    print(f"\n{P_PURP}{BOLD}[🌐 PASSIVE SUBDOMAIN HARVESTER (crt.sh Engine) ]{RESET}")
    print(f"{D_GREY}Fetching Certificate Transparency Logs for: {W_WHITE}{target}{RESET}\n")
    
    url = f"https://crt.sh/?q=%.{target}&output=json"
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (X11; Linux x86_64; ReconSensei-v1.0) AppleWebKit/537.36"}
    )
    
    subdomains = set()
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8", errors="ignore"))
            for item in data:
                nv = item.get("name_value", "")
                for sub in nv.split("\n"):
                    cd = clean_domain(sub)
                    if cd and cd.endswith(target):
                        subdomains.add(cd)
                        
        subdomains = sorted(subdomains)
        print(f"{G_NEON}[✓] Berhasil menemukan {len(subdomains)} subdomain pasif untuk {W_WHITE}{target}:{RESET}")
        for i, s in enumerate(subdomains[:30], 1):
            print(f"  {G_DARK}{i:2d}.{RESET} {C_CYAN}{s}{RESET}")
        if len(subdomains) > 30:
            print(f"  {Y_GOLD}... dan {len(subdomains) - 30} subdomain lainnya.{RESET}")
            
        if subdomains:
            print(f"\n{P_PURP}[ AKSI CEPAT ]:{RESET}")
            print(f" {G_NEON}[1]{RESET} Simpan hasil ke file (.txt)")
            print(f" {G_NEON}[2]{RESET} ⚡ Live Probing Semua Subdomain Sekarang (Cek web yang aktif)")
            print(f" {G_NEON}[3]{RESET} Buat struktur folder di lazyhunter (target_output/<subdomain>)")
            print(f" {D_GREY}[Enter]{RESET} Lewati")
            
            act = prompt("aksi")
            if act == "1":
                save_to_file(subdomains, f"subs_{target}.txt")
            elif act == "2":
                run_live_prober(subdomains, max_workers=25, export_prefix=f"probe_{target}")
            elif act == "3":
                create_lazyhunter_folders(subdomains)
        return subdomains
    except urllib.error.HTTPError as he:
        print(f"{R_RED}[✗] crt.sh server busy/rate-limited (HTTP {he.code}). Coba sesaat lagi.{RESET}")
        return []
    except json.JSONDecodeError:
        print(f"{R_RED}[✗] Respon crt.sh bukan format JSON valid (server overload). Coba lagi nanti.{RESET}")
        return []
    except Exception as e:
        print(f"{R_RED}[✗] Gagal mengambil log crt.sh: {e}{RESET}")
        print(f"{D_GREY}(Pastikan jaringan terminal aktif atau coba target lain.){RESET}")
        return []

# ------------------------------------------------------------------------------
# LIVE DISCOVERY & FEED ENGINE (pull-new)
# ------------------------------------------------------------------------------
def run_discovery_feed(zone_type="go.id"):
    print(f"\n{Y_GOLD}{BOLD}[ 🛰️ LIVE DISCOVERY & NEW CERTIFICATE FEED ENGINE ]{RESET}")
    print(f"{D_GREY}Mencari domain/subdomain baru yang baru didaftarkan di sertifikat SSL publik.{RESET}\n")
    
    zone = prompt(f"Domain Pattern [default: {zone_type}]") or zone_type
    zone = clean_domain(zone) or zone_type
    
    print(f"{C_CYAN}[+] Querying CT Logs for pattern: {W_WHITE}%.{zone}{RESET}...")
    url = f"https://crt.sh/?q=%.{zone}&output=json"
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (X11; Linux x86_64; ReconSensei-v1.0)"}
    )
    
    discovered = set()
    db = load_database()
    known = set(r["domain"] for r in db)
    
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = json.loads(resp.read().decode("utf-8", errors="ignore"))
            for item in data[:500]:
                nv = item.get("name_value", "")
                for sub in nv.split("\n"):
                    cd = clean_domain(sub)
                    if cd and cd.endswith(zone):
                        if cd not in known:
                            discovered.add(cd)
                            
        discovered = sorted(discovered)
        print(f"\n{G_NEON}[✓] Menemukan {len(discovered)} TARGET BARU yang belum ada di database lokal!{RESET}")
        for i, d in enumerate(discovered[:35], 1):
            print(f"  {G_DARK}{i:2d}.{RESET} {G_NEON}{d}{RESET}")
        if len(discovered) > 35:
            print(f"  {Y_GOLD}... dan {len(discovered) - 35} domain baru lainnya.{RESET}")
            
        if discovered:
            print(f"\n{P_PURP}[ OPSI INTEGRASI TARGET BARU ]:{RESET}")
            print(f" {G_NEON}[1]{RESET} Auto-Inject (Masukkan semua ke database lokal)")
            print(f" {G_NEON}[2]{RESET} Simpan ke file teks (.txt)")
            print(f" {G_NEON}[3]{RESET} ⚡ Live Probing Target Baru")
            
            act = prompt("aksi")
            if act == "1":
                for d in discovered:
                    cat = "csirt" if "csirt" in d else ("pemerintah" if d.endswith("go.id") else "pendidikan")
                    db.append({
                        "domain": d,
                        "category": cat,
                        "subcategory": "discovered",
                        "region": "nasional",
                        "name": d
                    })
                save_database(db)
                print(f"{G_NEON}[✓] Database lokal berhasil diperbarui! Total domain sekarang: {len(db)}{RESET}")
            elif act == "2":
                save_to_file(discovered, f"discovered_{zone}.txt")
            elif act == "3":
                run_live_prober(discovered, max_workers=25, export_prefix=f"probe_new_{zone}")
    except Exception as e:
        print(f"{R_RED}[✗] Gagal menarik log CT: {e}{RESET}")

# ------------------------------------------------------------------------------
# TARGET INJECTOR (Manual Add)
# ------------------------------------------------------------------------------
def add_custom_target(domain, category=None, region="nasional"):
    target = clean_domain(domain)
    if not target:
        print(f"{R_RED}[!] Domain tidak valid.{RESET}")
        return
        
    db = load_database()
    existing = [r["domain"] for r in db]
    if target in existing:
        print(f"{Y_GOLD}[!] Domain {target} sudah ada di database.{RESET}")
        return
        
    if not category:
        if "csirt" in target:
            category = "csirt"
            subcategory = "csirt"
        elif target.endswith("go.id"):
            category = "pemerintah"
            subcategory = "pemda"
        elif target.endswith("ac.id"):
            category = "pendidikan"
            subcategory = "pts"
        elif target.endswith("sch.id"):
            category = "sekolah"
            subcategory = "sekolah"
        else:
            category = "kustom"
            subcategory = "kustom"
    else:
        subcategory = "kustom"
        
    db.append({
        "domain": target,
        "category": category,
        "subcategory": subcategory,
        "region": region,
        "name": target
    })
    save_database(db)
    print(f"{G_NEON}[✓] Berhasil menambahkan {W_WHITE}{target}{G_NEON} ke database! (Kategori: {category}){RESET}")

# ------------------------------------------------------------------------------
# LAZYHUNTER FOLDER CREATOR
# ------------------------------------------------------------------------------
def create_lazyhunter_folders(domains, default_dir="./target_output"):
    base_input = prompt(f"target_output dir [default: {default_dir}]")
    base_dir = Path(base_input or default_dir).expanduser().resolve()
    try:
        base_dir.mkdir(parents=True, exist_ok=True)
    except OSError as e:
        print(f"{R_RED}[!] Gagal membuat direktori: {e}{RESET}")
        return
        
    created = 0
    for d in sorted(set(domains)):
        td = base_dir / d
        if not td.exists():
            try:
                td.mkdir(exist_ok=True)
                created += 1
            except OSError:
                pass
            
    print(f"{G_NEON}[✓] Berhasil membuat {created} direktori target di: {W_WHITE}{BOLD}{base_dir}{RESET}")

# ------------------------------------------------------------------------------
# SANITIZER & DEDUPLICATOR (ROBUST)
# ------------------------------------------------------------------------------
def sanitize_files(file_paths, output_file="master_sanitized_targets.txt"):
    cleaned = set()
    total_lines = 0
    
    for fn in file_paths:
        p = Path(fn).expanduser().resolve()
        if not p.exists():
            print(f"{R_RED}[!] File tidak ditemukan: {p}{RESET}")
            continue
        try:
            with open(p, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read()
                total_lines += len(content.splitlines())
                found_domains = extract_all_domains_from_text(content)
                for fd in found_domains:
                    cleaned.add(fd)
        except Exception as e:
            print(f"{R_RED}[!] Gagal membaca {p}: {e}{RESET}")
            
    out_p = Path(output_file).expanduser().resolve()
    with open(out_p, "w", encoding="utf-8") as f:
        for d in sorted(cleaned):
            f.write(f"{d}\n")
            
    print(f"\n{G_NEON}[✓] Sanitasi Selesai!{RESET}")
    print(f"{D_GREY}├── Total Baris Input : {W_WHITE}{total_lines}{RESET}")
    print(f"{D_GREY}├── Target Unik Bersih: {G_NEON}{len(cleaned)}{RESET}")
    print(f"{D_GREY}└── Disimpan ke       : {W_WHITE}{out_p}{RESET}")

# ------------------------------------------------------------------------------
# INTERACTIVE TERMINAL UI
# ------------------------------------------------------------------------------
def interactive_loop():
    db = load_database()
    while True:
        clear_screen()
        watermark_header()
        print(f"{C_CYAN}{BOLD}┌──[ DEK OPERASI INTELIJEN & ENUMERASI TARGET ]─────────────────────────────────────────┐{RESET}")
        print(f"{C_CYAN}│{RESET}  {G_NEON}[01]{RESET} 🏛️  Katalog Domain Pemerintah (.go.id) — 38 Provinsi & Seluruh Kab/Kota    {C_CYAN}│{RESET}")
        print(f"{C_CYAN}│{RESET}  {G_NEON}[02]{RESET} 🎓  Katalog Perguruan Tinggi (.ac.id) — PTN, PTS & Poltekkes Kemenkes       {C_CYAN}│{RESET}")
        print(f"{C_CYAN}│{RESET}  {G_NEON}[03]{RESET} 🛡️  Katalog Subdomain CSIRT Resmi (csirt.*.go.id)                         {C_CYAN}│{RESET}")
        print(f"{C_CYAN}│{RESET}  {Y_GOLD}[04]{RESET} ⚡  {BOLD}Live Probing & Tech Fingerprint Engine 1.0{RESET} {G_NEON}[KILLER]{RESET}                 {C_CYAN}│{RESET}")
        print(f"{C_CYAN}│{RESET}  {P_PURP}[05]{RESET} 🌐  {BOLD}Passive Subdomain Harvester{RESET} (crt.sh Certificate Engine) {G_NEON}[PRO]{RESET}       {C_CYAN}│{RESET}")
        print(f"{C_CYAN}│{RESET}  {G_NEON}[06]{RESET} 🛰️  {BOLD}Live Discovery & New Cert Feed (pull-new){RESET} {G_NEON}[AUTO-UPGRADE]{RESET}             {C_CYAN}│{RESET}")
        print(f"{C_CYAN}│{RESET}  {G_NEON}[07]{RESET} ➕  Inject Custom Target ke Database Lokal (reconsensei add)               {C_CYAN}│{RESET}")
        print(f"{C_CYAN}│{RESET}  {G_NEON}[08]{RESET} 🔍  Pencarian Cepat Domain (Search Keyword / Regex)                        {C_CYAN}│{RESET}")
        print(f"{C_CYAN}│{RESET}  {G_NEON}[09]{RESET} 🧹  Smart Deduplicator & Normalizer (Memperbaiki File Tergabung/Corrupt)   {C_CYAN}│{RESET}")
        print(f"{C_CYAN}│{RESET}  {G_NEON}[10]{RESET} 🎯  Google Dorks Generator (Advanced Passive Intelligence)                 {C_CYAN}│{RESET}")
        print(f"{C_CYAN}│{RESET}  {G_NEON}[11]{RESET} 📁  Export Struktur Target Folder (Lazyhunter / Target Output)             {C_CYAN}│{RESET}")
        print(f"{C_CYAN}│{RESET}  {R_RED}[00]{RESET} 🚪  Terminate Session / Keluar                                            {C_CYAN}│{RESET}")
        print(f"{C_CYAN}└──────────────────────────────────────────────────────────────────────────────────────┘{RESET}")
        
        choice = prompt("operasi_utama")
        if choice in ["1", "01"]:
            regions = {
                "1": ("kalimantan", "Kalimantan (5 Provinsi)"),
                "2": ("sumatera", "Sumatera (10 Provinsi)"),
                "3": ("jawa", "Jawa (6 Provinsi)"),
                "4": ("sulawesi", "Sulawesi (6 Provinsi)"),
                "5": ("bali_nusa_tenggara", "Bali & Nusa Tenggara"),
                "6": ("maluku", "Kepulauan Maluku"),
                "7": ("papua", "Tanah Papua (6 Provinsi)"),
                "8": ("pusat_dan_kementerian", "Kementerian & Lembaga Pusat"),
                "9": ("semua", "Semua Pemerintah (.go.id)")
            }
            print(f"\n{C_CYAN}[ PILIH WILAYAH PEMERINTAH ]:{RESET}")
            for k, v in regions.items():
                print(f" {G_NEON}[{k}]{RESET} {v[1]}")
            print(f" {R_RED}[0]{RESET} Kembali")
            reg_opt = prompt("wilayah")
            if reg_opt in regions:
                k = regions[reg_opt][0]
                targets = [r["domain"] for r in db if r["category"] == "pemerintah"] if k == "semua" else [r["domain"] for r in db if r["category"] == "pemerintah" and r["region"] == k]
                targets = sorted(set(targets))
                print(f"\n{G_NEON}[+] Loaded {len(targets)} domain ({regions[reg_opt][1]}):{RESET}")
                for i, d in enumerate(targets[:20], 1):
                    print(f"  {G_DARK}{i:2d}.{RESET} {W_WHITE}{d}{RESET}")
                print(f"\n{P_PURP}[1]{RESET} Simpan .txt │ {P_PURP}[2]{RESET} ⚡ Live Probe Sekarang │ {D_GREY}[Enter]{RESET} Batal")
                a = prompt("aksi")
                if a == "1": save_to_file(targets, f"goid_{k}.txt")
                elif a == "2": run_live_prober(targets, max_workers=25, export_prefix=f"probe_{k}")
                
        elif choice in ["2", "02"]:
            cats = {
                "1": ("ptn", "PTN (Universitas Negeri & Institut)"),
                "2": ("pts", "PTS (Perguruan Tinggi Swasta Unggulan)"),
                "3": ("politeknik_poltekkes", "Politeknik Negeri & Poltekkes Kemenkes"),
                "4": ("semua", "Semua Kampus (.ac.id)")
            }
            print(f"\n{P_PURP}[ PILIH KATEGORI KAMPUS ]:{RESET}")
            for k, v in cats.items():
                print(f" {G_NEON}[{k}]{RESET} {v[1]}")
            print(f" {R_RED}[0]{RESET} Kembali")
            c_opt = prompt("kampus")
            if c_opt in cats:
                k = cats[c_opt][0]
                targets = [r["domain"] for r in db if r["category"] == "pendidikan"] if k == "semua" else [r["domain"] for r in db if r["category"] == "pendidikan" and r["subcategory"] == k]
                targets = sorted(set(targets))
                print(f"\n{G_NEON}[+] Loaded {len(targets)} domain ({cats[c_opt][1]}):{RESET}")
                for i, d in enumerate(targets[:20], 1):
                    print(f"  {G_DARK}{i:2d}.{RESET} {W_WHITE}{d}{RESET}")
                print(f"\n{P_PURP}[1]{RESET} Simpan .txt │ {P_PURP}[2]{RESET} ⚡ Live Probe Sekarang │ {D_GREY}[Enter]{RESET} Batal")
                a = prompt("aksi")
                if a == "1": save_to_file(targets, f"acid_{k}.txt")
                elif a == "2": run_live_prober(targets, max_workers=25, export_prefix=f"probe_{k}")
                
        elif choice in ["3", "03"]:
            csirts = sorted(set(r["domain"] for r in db if r["category"] == "csirt" or "csirt" in r["domain"]))
            print(f"\n{R_FIRE}[+] Loaded {len(csirts)} Subdomain CSIRT Resmi:{RESET}")
            for i, d in enumerate(csirts[:25], 1):
                print(f"  {G_DARK}{i:2d}.{RESET} {C_CYAN}{d}{RESET}")
            print(f"\n{P_PURP}[1]{RESET} Simpan .txt │ {P_PURP}[2]{RESET} ⚡ Live Probe CSIRT │ {D_GREY}[Enter]{RESET} Batal")
            a = prompt("aksi")
            if a == "1": save_to_file(csirts, "csirt_indonesia.txt")
            elif a == "2": run_live_prober(csirts, max_workers=25, export_prefix="probe_csirt")
            
        elif choice in ["4", "04"]:
            extra_file = Path.home() / "master_target_tambahan.txt"
            print(f"\n{C_CYAN}[ SUMBER TARGET PROBE ]:{RESET}")
            print(f" {G_NEON}[1]{RESET} File Master Tambahan ({extra_file})")
            print(f" {G_NEON}[2]{RESET} File teks lain (.txt)")
            print(f" {G_NEON}[3]{RESET} Input domain langsung")
            print(f" {R_RED}[0]{RESET} Kembali")
            s = prompt("sumber")
            t_list = []
            if s == "1":
                if extra_file.exists():
                    with open(extra_file) as f: t_list = extract_all_domains_from_text(f.read())
                else:
                    print(f"{R_RED}[!] File tidak ditemukan: {extra_file}{RESET}")
            elif s == "2":
                fn = prompt("path_file")
                p = Path(fn).expanduser().resolve()
                if p.exists():
                    with open(p) as f: t_list = extract_all_domains_from_text(f.read())
                else:
                    print(f"{R_RED}[!] File tidak ditemukan: {p}{RESET}")
            elif s == "3":
                raw = prompt("domain (pisahkan koma/spasi)")
                t_list = extract_all_domains_from_text(raw)
            if t_list:
                run_live_prober(t_list, max_workers=25)
                
        elif choice in ["5", "05"]:
            target = prompt("domain_target (contoh: itb.ac.id / jabarprov.go.id)")
            if target and target != "0":
                run_passive_subdomain_harvester(target)
                
        elif choice in ["6", "06"]:
            run_discovery_feed("go.id")
            
        elif choice in ["7", "07"]:
            dom = prompt("masukkan_domain_baru")
            if dom and dom != "0":
                add_custom_target(dom)
                db = load_database()
                
        elif choice in ["8", "08"]:
            q = prompt("search_keyword")
            if q and q != "0":
                matches = sorted(set(r["domain"] for r in db if q.lower() in r["domain"] or q.lower() in r.get("name","").lower()))
                if matches:
                    print(f"\n{G_NEON}[✓] Menemukan {len(matches)} domain:{RESET}")
                    for i, d in enumerate(matches[:30], 1):
                        print(f"  {G_DARK}{i:2d}.{RESET} {C_CYAN}{d}{RESET}")
                    a = prompt("Simpan hasil ke file? (y/N)")
                    if a.lower() == "y": save_to_file(matches, f"search_{q}.txt")
                else:
                    print(f"{Y_GOLD}[!] Tidak ditemukan domain dengan kata kunci '{q}'.{RESET}")
                    
        elif choice in ["9", "09"]:
            fps = prompt("path_files (pisahkan spasi)")
            if fps and fps != "0":
                out_fn = prompt("nama_output [default: master_sanitized_targets.txt]") or "master_sanitized_targets.txt"
                sanitize_files(fps.split(), output_file=out_fn)
                
        elif choice in ["10"]:
            t = prompt("target_domain [default: *.go.id]") or "*.go.id"
            if t != "0":
                dorks = [
                    ("Sensitive Docs", f'site:{t} filetype:pdf OR filetype:xls OR filetype:xlsx "anggaran" OR "sk"'),
                    ("Admin Portals", f'site:{t} inurl:login OR inurl:admin OR inurl:portal OR inurl:sso'),
                    ("Open Directories", f'site:{t} intitle:"index of" "backup" OR ".sql" OR ".env"'),
                    ("CSIRT Contacts", f'site:{t} inurl:csirt OR inurl:security OR "RFC 2350"')
                ]
                for title, d in dorks:
                    print(f"\n{C_CYAN}[+] {title}:{RESET} {W_WHITE}{BOLD}{d}{RESET}")
                
        elif choice in ["11"]:
            print(f"Pilih kategori untuk folder target:")
            print(f" 1. Pemprov (38) │ 2. CSIRT │ 3. Dari file .txt │ 0. Batal")
            c = prompt("opsi")
            if c == "1":
                create_lazyhunter_folders([r["domain"] for r in db if r.get("subcategory") == "pemprov"])
            elif c == "2":
                create_lazyhunter_folders([r["domain"] for r in db if r.get("category") == "csirt"])
            elif c == "3":
                fl = prompt("path_txt")
                p = Path(fl).expanduser().resolve()
                if p.exists():
                    with open(p) as f: create_lazyhunter_folders(extract_all_domains_from_text(f.read()))
                else:
                    print(f"{R_RED}[!] File tidak ditemukan: {p}{RESET}")
                    
        elif choice in ["0", "00", "exit", "quit"]:
            clear_screen()
            watermark_header()
            print(f"\n{G_NEON}[✓] Session terminated safely. Happy Hunting, Operator wh4! ⚔️ 👋{RESET}\n")
            watermark_footer()
            break
            
        input(f"\n{D_GREY}Tekan Enter untuk kembali ke dek...{RESET}")

def main():
    parser = argparse.ArgumentParser(description=f"ReconSensei v{VERSION} — Cyber Intelligence & Target Engine")
    parser.add_argument("-v", "--version", action="version", version=f"ReconSensei v{VERSION}")
    subparsers = parser.add_subparsers(dest="command", help="CLI Subcommands")
    
    # Subcommand: probe
    p_probe = subparsers.add_parser("probe", help="Live probe DNS, HTTP status, and Tech Stack")
    p_probe.add_argument("-f", "--file", help="Input domain list file (.txt)")
    p_probe.add_argument("-t", "--target", help="Target domain (single or comma-separated)")
    p_probe.add_argument("-w", "--workers", type=int, default=25, help="Thread count (default: 25)")
    p_probe.add_argument("-o", "--output", default="probe_results", help="Output prefix name")
    
    # Subcommand: crt
    p_crt = subparsers.add_parser("crt", help="Passive subdomain harvester via Certificate Transparency")
    p_crt.add_argument("domain", help="Root target domain (e.g. jabarprov.go.id)")
    
    # Subcommand: pull-new
    p_pull = subparsers.add_parser("pull-new", help="Discover newly registered certificates for a TLD/domain")
    p_pull.add_argument("zone", nargs="?", default="go.id", help="Zone to discover (default: go.id)")
    
    # Subcommand: add
    p_add = subparsers.add_parser("add", help="Add custom target to local database")
    p_add.add_argument("domain", help="Domain to add")
    p_add.add_argument("-c", "--category", help="Category: pemerintah, pendidikan, csirt, sekolah")
    
    # Subcommand: search
    p_search = subparsers.add_parser("search", help="Search local database by keyword")
    p_search.add_argument("query", help="Keyword")
    p_search.add_argument("-o", "--output", help="Output file")
    
    # Subcommand: merge
    p_merge = subparsers.add_parser("merge", help="Sanitize, deduplicate, and fix concatenated files")
    p_merge.add_argument("files", nargs="+", help="Files to merge")
    p_merge.add_argument("-o", "--output", required=True, help="Clean output file")
    
    # Subcommand: list
    p_list = subparsers.add_parser("list", help="List database domains")
    p_list.add_argument("--category", choices=["pemerintah", "pendidikan", "csirt", "sekolah", "all"], default="pemerintah")
    p_list.add_argument("--region", help="Region filter")
    p_list.add_argument("-o", "--output", help="Output file")
    
    args = parser.parse_args()
    
    if args.command == "probe":
        targets = []
        if args.target:
            targets = [clean_domain(x) for x in re.split(r"[,\s]+", args.target) if clean_domain(x)]
        elif args.file:
            p = Path(args.file).expanduser().resolve()
            if p.exists():
                with open(p) as f:
                    targets = extract_all_domains_from_text(f.read())
            else:
                print(f"[!] File target tidak ditemukan: {p}", file=sys.stderr)
                sys.exit(1)
        if targets:
            run_live_prober(targets, max_workers=args.workers, export_prefix=args.output)
        else:
            print("[!] Harap tentukan target dengan -t <domain> atau -f <file.txt>", file=sys.stderr)
            sys.exit(1)
            
    elif args.command == "crt":
        run_passive_subdomain_harvester(args.domain)
        
    elif args.command == "pull-new":
        run_discovery_feed(args.zone)
        
    elif args.command == "add":
        add_custom_target(args.domain, category=args.category)
        
    elif args.command == "search":
        db = load_database()
        q = args.query.lower()
        matches = sorted(set(r["domain"] for r in db if q in r["domain"] or q in r.get("name","").lower()))
        if matches:
            for d in matches: print(d)
            if args.output:
                with open(args.output, "w") as f:
                    for d in matches: f.write(f"{d}\n")
        else:
            print(f"[!] Tidak ada domain yang cocok dengan '{args.query}'", file=sys.stderr)
                
    elif args.command == "merge":
        sanitize_files(args.files, output_file=args.output)
        
    elif args.command == "list":
        db = load_database()
        results = [r["domain"] for r in db if (args.category == "all" or r["category"] == args.category) and (not args.region or r.get("region") == args.region)]
        for d in sorted(set(results)): print(d)
        if args.output:
            with open(args.output, "w") as f:
                for d in sorted(set(results)): f.write(f"{d}\n")
                
    else:
        interactive_loop()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n{G_NEON}[✓] Sesi dihentikan dengan aman. Selamat berburu aset, Operator wh4! ⚔️ 👋{RESET}\n")
        sys.exit(0)
