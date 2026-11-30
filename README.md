# BGP Practice Repository

Repositori ini berisi dokumentasi dan konfigurasi praktikum BGP yang telah saya lakukan.

## Struktur
- **configs/** : File konfigurasi BGP (iBGP, eBGP, OSPF)
- **theory/** : File teori, topologi, dan analisis

## Topologi Jaringan
Diagram ini menggambarkan **multi-AS WAN topology** yang menghubungkan empat lokasi:

1. **Cabang Banjarmasin (AS 65112)**
   - Menggunakan **OSPF Domain 12, Area 0**
   - **iBGP full mesh** di antara router **R5, R6, R7, R8**

2. **Cabang Denpasar (AS 65111)**
   - Menggunakan **routing statis**
   - **iBGP full mesh** di antara router **R1, R2, R3, R4**

3. **Cabang Semarang (AS 65113)**
   - Menggunakan **OSPF Domain 13, Area 0**
   - **iBGP** hanya antara **R9 dan R10**

4. **Gedung Pusat Bandung (AS 65114)**
   - Menggunakan **OSPF Domain 14** dengan **Area 0, 1, dan 2**
   - **Virtual Link** antara **R14↔R15/R16**
   - **Tidak memiliki iBGP peering**

## Peering dan Routing
- **eBGP (merah)**: Terhubung antar AS melalui **R1–R5, R1–R9, R5–R9, dan R10–R12**
- **Static Default Route**: **R10 → Internet (0.0.0.0/0)** melalui gateway ISP
- **VLANs**: VLAN 11–20 dengan **PC dan MLS switches**
- **ASBR (R12 di Bandung)**: Melakukan **BGP→OSPF redistribution dengan prefix filtering**

## Legenda
- **Static Route**: Garis putus-putus orange
- **OSPF**: Garis putus-putus hijau
- **iBGP**: Garis ungu
- **eBGP**: Garis merah
- **Static Default**: Garis orange
- **Physical Link**: Garis hitam

## Gambar Topologi
![Topologi Jaringan](topologi_jaringan.jpg)

## File yang Tersedia
- **theory/laporan_infrastruktur.txt**: Laporan infrastruktur jaringan Internet
- **theory/modul_3_bgp.txt**: Modul teori BGP

## Lisensi
MIT License