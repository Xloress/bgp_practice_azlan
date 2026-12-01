# Praktikum BGP, iBGP & eBGP Antar-AS — Gedung Pusat Bandung (AS 65114)

[![BGP](https://img.shields.io/badge/BGP-iBGP%20%2F%20eBGP-1f6feb)](https://www.rfc-editor.org/rfc/rfc4271)
[![OSPF](https://img.shields.io/badge/OSPF-Multi--Area-2ea043)]()
[![Cisco](https://img.shields.io/badge/Cisco-IOS%20%2F%20IOU-1BA0D7?logo=cisco&logoColor=white)]()
[![PNETLab](https://img.shields.io/badge/Lab-PNETLab-orange)]()
[![Autonomous System](https://img.shields.io/badge/AS-65114-blueviolet)]()
[![Docs](https://img.shields.io/badge/Dokumen-PDF-red)]()
[![License](https://img.shields.io/badge/License-MIT-yellow)](LICENSE)

Dokumentasi dan konfigurasi praktikum **BGP / iBGP / eBGP antar-AS** dan **OSPF
multi-area** pada topologi jaringan empat lokasi Politeknik Negeri Bandung.
Repositori ini memuat bagian **Gedung Pusat Bandung (AS 65114)** secara lengkap —
konfigurasi verbatim seluruh perangkat, laporan praktikum, modul teori, dan bukti
verifikasi laboratorium.

Praktikum ini disusun oleh **Kelompok 2 / Kelas 3A-TNK** — Andrean Noviansyah
(241344004), **Azlan Abdurahman (241344006)**, Jihan Nabila Nurhidayat (241344013),
dan Keysa Kalam Setiadi (241344014) — di bawah bimbingan:
* **Taufik Irfan, S.ST., M.T**
* **M. Soebagja, S.T., M.T**
* *Program Studi D4 Teknik Telekomunikasi, Jurusan Teknik Elektro, Politeknik Negeri Bandung (POLBAN)*.

Penanggung jawab wilayah Bandung: **Azlan Abdurahman (241344006)**.

---

## 📌 Abstrak & Alur Proyek

Praktikum membangun jaringan enterprise multi-AS di PNETLab: empat lokasi
(Banjarmasin AS 65112, Denpasar AS 65111, Semarang AS 65113, Bandung AS 65114)
yang saling bertukar prefix VLAN melalui eBGP, dengan distribusi rute internal
memakai OSPF multi-area. Setiap lokasi menanggung sepuluh segmen VLAN dari
192.168.11.0/24 sampai 192.168.20.0/24.

Wilayah **Bandung** menempati VLAN 17–20 dan merupakan AS tepi: satu router,
R12, menjadi ASBR yang ber-eBGP ke R10 (AS 65113), sementara seluruh perangkat
lain di belakangnya (R13–R16, MLS6–MLS8) hanya menjalankan OSPF. Karena area 2
tidak tersambung fisik ke backbone, keterjangkauan dijaga oleh **dua virtual-link**
di R14 menembus transit area 1.

Alur kerja:

1. **Perancangan** — penomoran alamat, pembagian area OSPF, dan kebijakan rute.
2. **Implementasi** — konfigurasi interface, OSPF, BGP, prefix-list, route-map,
   SVI VLAN pada L3 switch, dan host VPCS.
3. **Verifikasi** — adjacency OSPF, sesi BGP, tabel rute, redistribusi dua arah,
   virtual-link, PAT, dan uji konektivitas PC1–PC10.

---

## 🔬 Spesifikasi Teknis

| Parameter | Nilai |
|:---|:---|
| Protokol routing | eBGP antar-AS + OSPF multi-area (process 14) |
| Kebijakan rute | Redistribusi dua arah dengan `prefix-list` + `route-map` |
| Nomor AS | 65114 (Bandung) ↔ 65113 (Semarang) |
| Area OSPF | Area 0 backbone, transit area 1 (R14–R15–R16), area 2 |
| Virtual-link | 2 sesi dari R14 ke 10.255.0.15 dan 10.255.0.16 |
| Perangkat | R12 (ASBR), R13, R14/R15/R16 (ABR), MLS6–MLS8 (L3 switch), PC7–PC10 |
| Segmen pengguna | VLAN 17 & 18 (MLS6), VLAN 19 (MLS7), VLAN 20 (MLS8) |
| Alamat eBGP | `10.0.101.2/30` (R12) ↔ `10.0.101.1/30` (R10) |
| Platform | Cisco IOS / IOU pada PNETLab, VPCS untuk host |

---

## 🗺️ Diagram Topologi

![Topologi multi-AS: domain dan peering](assets/topology/topologi_jaringan.jpg)
*Topologi acuan praktikum — seluruh empat AS beserta domain routing dan peering-nya.
Keterangan garis: eBGP (merah), iBGP (ungu), OSPF (hijau), static route / static
default (oranye), dan link fisik (hitam).*

Isi diagram, per lokasi:

- **Denpasar (AS 65111)** — domain *static route* R1–R4 + MLS1–MLS2, segmen VLAN 11
  (PC1) dan VLAN 12 (PC2). Sesi iBGP *full mesh* R1, R2, R3, R4: 6 sesi,
  3 peer per router; loopback dijangkau lewat static route.
- **Banjarmasin (AS 65112)** — domain OSPF 12 area 0, R5–R8 + MLS3–MLS4, segmen VLAN 13
  (PC3) dan VLAN 14 (PC4). iBGP *full mesh* R5, R6, R7, R8: 6 sesi, 3 peer per router;
  loopback dijangkau lewat OSPF 12.
- **Semarang (AS 65113)** — domain OSPF 13 area 0, R9–R11 + MLS5, segmen VLAN 15 (PC5)
  dan VLAN 16 (PC6). iBGP R9 ↔ R10 dengan transport OSPF 13, dan **static default
  `0.0.0.0/0` menuju gateway ISP (Internet)**.
- **Gedung Pusat Bandung (AS 65114)** — *tanpa iBGP*. Domain OSPF 14 dengan
  **area 0 backbone** (R12, R13, R14, MLS6 — VLAN 17/PC7 dan VLAN 18/PC8),
  **transit area 1** (R14–R15–R16, non-stub, dijangkau lewat dua virtual-link yang
  dikonfigurasi pada kedua ujung), dan **area 2** (R15, R16, MLS7, MLS8 — VLAN 19/PC9
  dan VLAN 20/PC10). R12 berperan sebagai **ASBR** yang menjembatani BGP ↔ OSPF
  dengan penyaringan prefix; R14, R15, R16 sebagai **ABR**.

Peering antar-AS: **R1–R5**, **R1–R9**, **R5–R9**, dan **R10–R12**. Dengan begitu
Bandung hanya memiliki satu titik eBGP, yaitu R12 ke R10 (AS 65113).

Ringkasan jalur di sisi Bandung:

- **eBGP**: R12 `10.0.101.2/30` — R10 `10.0.101.1/30` (AS 65113).
- **Area 0**: R12–R13 (`10.14.0.0/30`), R12–R14 (`10.14.0.4/30`),
  R13–R14 (`10.14.0.8/30`), R13–MLS6 (`10.14.3.0/30`).
- **Transit area 1**: R14–R15 (`10.14.1.0/30`), R14–R16 (`10.14.1.4/30`).
- **Area 2**: R15–MLS7 (`10.14.2.0/30`), R16–MLS8 (`10.14.2.4/30`).
- **Virtual-link**: R14 → `10.255.0.15` dan `10.255.0.16` melalui area 1.

---

## 📂 Struktur Repositori

```
├── docs/
│   ├── laporan_infrastruktur.pdf   # Laporan praktikum (96 hlm, termasuk bagian Bandung)
│   └── modul_3_bgp.pdf             # Modul teori BGP, iBGP & eBGP (45 hlm)
├── configs/
│   ├── konfigurasi_bandung.txt     # Konfigurasi lengkap 12 perangkat (verbatim sumber)
│   ├── R12..R16_bandung_as65114.cfg
│   ├── MLS6..MLS8_bandung_l3switch.cfg
│   ├── pc7..pc10_vlan*.cfg
│   └── README.md                   # Peta berkas + tabel pengalamatan lengkap
├── assets/
│   ├── topology/topologi_jaringan.jpg  # Topologi acuan multi-AS (4 AS, domain & peering)
│   └── verification/*.png          # Bukti verifikasi laboratorium
├── tools/
│   └── verify_configs.py           # Uji verbatim 12 berkas konfigurasi
├── docs/
│   └── laporan_infrastruktur.txt   # Teks hasil ekstraksi PDF (untuk pencarian/grep)
├── README.md
└── LICENSE
```

---

## 🛠️ Konfigurasi Kunci

**R12 — ASBR Bandung.** Satu-satunya neighbor BGP, redistribusi OSPF dibatasi
`BANDUNG-VLANS` agar hanya VLAN lokal Bandung yang diiklankan:

```
router bgp 65114
 bgp router-id 10.255.0.12
 redistribute ospf 14 route-map OSPF-TO-BGP
 neighbor 10.0.101.1 remote-as 65113
 neighbor 10.0.101.1 prefix-list BGP-ALLOWED in
 neighbor 10.0.101.1 prefix-list BGP-ALLOWED out
```

**R12 — redistribusi balik ke OSPF.** Hanya default route dan VLAN 11–16 yang
masuk, sehingga prefix Bandung tidak berbalik menjadi route feedback:

```
router ospf 14
 router-id 10.255.0.12
 redistribute bgp 65114 subnets route-map BGP-TO-OSPF
 default-information originate
```

**R14 — ABR dengan dua virtual-link** (area 2 tidak tersambung fisik ke area 0):

```
router ospf 14
 router-id 10.255.0.14
 network 10.14.1.0 0.0.0.3 area 1
 network 10.14.1.4 0.0.0.3 area 1
 area 1 virtual-link 10.255.0.15
 area 1 virtual-link 10.255.0.16
```

**MLS6 — gateway VLAN 17 & 18** pada L3 switch:

```
interface Vlan17
 ip address 192.168.17.1 255.255.255.0
interface Vlan18
 ip address 192.168.18.1 255.255.255.0
```

Berkas lengkap per perangkat ada di [`configs/`](configs/), peta dan tabel
pengalamatan di [`configs/README.md`](configs/README.md).

---

## ✅ Verifikasi Laboratorium

| Perangkat | Perintah verifikasi | Hasil |
|:---|:---|:---|
| R12 (ASBR) | `show ip bgp summary` | 1 neighbor eBGP `10.0.101.1` **Established**, 7 prefix diterima (default + VLAN 11–16) |
| R12 (ASBR) | `show ip bgp` | 11 entri: VLAN 17–20 locally originated (Weight 32768), VLAN 11–16 + default via AS-PATH 65113 |
| R13, MLS7 | `show ip route ospf` | VLAN 11–16 masuk sebagai `O E2`, default `O*E2` |
| R14 | `show ip ospf virtual-links` | Dua virtual-link **up**, adjacency **FULL** |
| R12–R16 | `show ip ospf neighbor` | Adjacency FULL pada area 0, 1, dan 2 |
| R10 | `show ip nat translations`, `show access-lists` | Dari empat VLAN Bandung, VLAN 19 & 20 ditranslasikan PAT; VLAN 17 & 18 diblokir `ACL-INET-FILTER` |
| PC1–PC10 | `ping` antar-VLAN | 100% reply di seluruh cabang |

Bukti tangkapan layar tersedia di [`assets/verification/`](assets/verification/):

- `r12_show_ip_bgp_summary.png` — sesi eBGP R12 ke R10 Established beserta jumlah prefix.
- `r12_bgp_routing_table.png` — tabel BGP R12: prefix VLAN lokal vs prefix dari AS 65113.
- `ospf_route_area2_after_restore.png` — rute area 2 pulih setelah virtual-link aktif.
- `r10_pat_translation.png` — tabel translasi PAT di R10 untuk VLAN yang diizinkan.
- `acl_inet_filter_block.png` — counter ACL yang memblokir VLAN terlarang.

Catatan: seluruh berkas verifikasi diambil di sisi AS 65113 (R10) dan R12 karena
kebijakan NAT/ACL internet dipusatkan di R10, bukan di perangkat Bandung.

---

## 🛠️ Panduan Instalasi dan Menjalankan Ulang

### 1. Persiapan Lingkungan (Environment Setup)

Pastikan Git, Python 3.8+, dan emulator jaringan sudah terpasang:

```bash
# Clone repositori
git clone git@github.com:Xloress/bgp_practice_azlan.git
cd bgp_practice_azlan

# Prasyarat skrip verifikasi (hanya modul standar Python)
python3 --version
```

### 2. Menyiapkan Topologi di PNETLab

- Tambahkan **5 router IOS** (R12–R16), **3 L3 switch** (MLS6–MLS8), **4 VPCS**
  (PC7–PC10), dan satu link keluar menuju **R10 (AS 65113)**.
- Sambungkan kabel sesuai tabel pengalamatan di
  [`configs/README.md`](configs/README.md) — alamat /30, nomor interface, dan
  VLAN perangkat sudah tercantum di sana.
- Nyalakan perangkat, tunggu hingga IOS selesai boot, lalu buka console.

### 3. Menerapkan Konfigurasi Per Bagian

Urutan penerapan berpengaruh pada terbentuknya adjacency; ikuti urutan berikut:

```bash
# 1. ASBR lebih dulu, lalu router backbone area 0
#    (tempel isi berkas ke console perangkat, per blok)
configs/R12_bandung_as65114.cfg
configs/R13_bandung_as65114.cfg
configs/R14_bandung_as65114.cfg

# 2. Router area 1 / area 2, lalu L3 switch gateway VLAN
configs/R15_bandung_as65114.cfg
configs/R16_bandung_as65114.cfg
configs/MLS6_bandung_l3switch.cfg
configs/MLS7_bandung_l3switch.cfg
configs/MLS8_bandung_l3switch.cfg

# 3. Host VPCS
configs/pc7_vlan17.cfg  … configs/pc10_vlan20.cfg
```

Catatan: virtual-link baru terbentuk setelah kedua ujung transit area 1
(R14–R15 dan R14–R16) mencapai adjacency FULL.

### 4. Verifikasi Konfigurasi yang Tersimpan

```bash
# Uji bahwa 12 berkas .cfg benar-benar verbatim terhadap konfigurasi sumber
python3 tools/verify_configs.py
# HASIL: 12/12 berkas verbatim terhadap konfigurasi_bandung.txt
```

### 5. Verifikasi di Perangkat

```bash
show ip ospf neighbor            # adjacency area 0, 1, 2
show ip ospf virtual-links       # dua virtual-link up / FULL
show ip bgp summary              # neighbor eBGP Established
show ip bgp                      # prefix lokal vs prefix AS 65113
show ip route ospf               # rute O E2 hasil redistribusi
```

---

## 📚 Dokumen Pendukung

- **Laporan Praktikum Infrastruktur & Layanan Jaringan Internet** —
  [docs/laporan_infrastruktur.pdf](docs/laporan_infrastruktur.pdf) (96 halaman,
  bagian Bandung: R12–R16, MLS6–MLS8, PC7–PC10, analisis soal 1–5).
- **Modul 3 — BGP, iBGP, dan eBGP** —
  [docs/modul_3_bgp.pdf](docs/modul_3_bgp.pdf) (45 halaman).

---

## 📸 Galeri Hasil

**Topologi acuan multi-AS (domain dan peering).** Seluruh empat AS beserta domain
routing, sesi iBGP *full mesh*, dan peering eBGP antar-lokasi.

![Topologi acuan multi-AS](assets/topology/topologi_jaringan.jpg)

**Bukti verifikasi laboratorium** — diambil dari R12 (sisi BGP/OSPF Bandung) dan
R10 (sisi kebijakan NAT/ACL internet):

![Sesi eBGP R12 ke R10 Established](assets/verification/r12_show_ip_bgp_summary.png)
*`show ip bgp summary` pada R12: satu neighbor eBGP `10.0.101.1` berstatus Established.*

![Tabel BGP R12](assets/verification/r12_bgp_routing_table.png)
*`show ip bgp` pada R12: prefix VLAN 17–20 locally originated, prefix VLAN 11–16 dari AS 65113.*

![Rute area 2 setelah virtual-link aktif](assets/verification/ospf_route_area2_after_restore.png)
*Rute area 2 pulih setelah kedua virtual-link R14 mencapai adjacency FULL.*

![Translasi PAT di R10](assets/verification/r10_pat_translation.png)
*`show ip nat translations` pada R10: hanya VLAN yang diizinkan yang ditranslasikan PAT.*

![ACL memblokir VLAN terlarang](assets/verification/acl_inet_filter_block.png)
*Counter `ACL-INET-FILTER` pada R10: VLAN yang tidak diizinkan berhasil diblokir.*

---

## 📝 Catatan Koreksi

Versi sebelumnya pada repositori ini memuat konfigurasi contoh yang tidak sesuai
dengan hasil praktikum. Perbaikan yang dilakukan:

1. **Sumber konfigurasi dipulihkan.** `configs/konfigurasi_bandung.txt` diganti
   dengan berkas konfigurasi lengkap 12 perangkat (389 baris, md5
   `1f952c96483fa3722e6844bf714e0643`), lalu dipecah menjadi berkas per perangkat
   yang isinya **verbatim** — diverifikasi otomatis, bukan diketik ulang.
2. **Alamat eBGP dikoreksi** menjadi `10.0.101.0/30` (R12 `10.0.101.2` ↔ R10
   `10.0.101.1`). Alamat `10.0.19.2` hanya muncul pada studi kasus kegagalan di
   laporan, bukan pada konfigurasi yang dipakai.
3. **Klaim konfigurasi dihapus**: `ebgp-multihop`, `update-source Loopback0`,
   `address-family ipv4`, dan `area 2 stub no-summary` tidak ada pada konfigurasi
   final Bandung, sehingga tidak lagi ditampilkan sebagai konfigurasi berjalan.
4. **Diagram topologi diganti dengan gambar asli.** Sebelumnya
   `topologi_jaringan.jpg` berisi teks rujukan (bukan gambar), lalu sempat
   diisikan diagram buatan. Kini diganti memakai **gambar topologi acuan
   praktikum** (`md5 bd04bdf16a063c0b25e7be660624e710`, 1068×606) yang memuat
   keempat AS beserta domain routing dan peering-nya, dan seluruh rujukan gambar
   di README diarahkan ke berkas tersebut.
5. **Dokumen dalam PDF.** Laporan (96 hlm) dan modul (45 hlm) tersedia sebagai PDF
   di `docs/`, dan `*.pdf` tidak lagi dikecualikan oleh `.gitignore`.

---

## Referensi

- [Cisco — BGP Configuration Guide (IOS XE)](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/iproute_bgp/configuration/xe-3s/irg-xe-3s-book/irg-bgp.html)
- [Cisco — OSPF Configuration Guide (IOS XE)](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/iproute_ospf/configuration/xe-3s/iro-xe-3s-book/iro-ospf-xe-3s-book.html)
- [Cisco — OSPF Virtual Link](https://www.cisco.com/c/en/us/support/docs/ip/open-shortest-path-first-ospf/47868-ospfdb9.html)
- [RFC 4271 — Border Gateway Protocol 4](https://www.rfc-editor.org/rfc/rfc4271)
- [PNETLab](https://pnetlab.com/)

---

## Lisensi

MIT — lihat [LICENSE](LICENSE).
