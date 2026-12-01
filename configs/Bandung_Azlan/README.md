# Peta Konfigurasi — Gedung Pusat Bandung (AS 65114)

Semua berkas di direktori ini berasal dari satu sumber tunggal:

```
konfigurasi_gedung_pusat_bandung_pt_konoha.txt
```

| Berkas | Isi | Keterangan |
|---|---|---|
| `konfigurasi_bandung.txt` | 389 baris, 12 perangkat | **Konfigurasi lengkap verbatim** (byte-identik dengan sumber, `md5 1f952c96483fa3722e6844bf714e0643`) |
| `R12_bandung_as65114.cfg` | R12 | ASBR: eBGP ke R10 (AS 65113) + redistribusi OSPF 14 dua arah |
| `R13_bandung_as65114.cfg` | R13 | Router internal OSPF area 0 |
| `R14_bandung_as65114.cfg` | R14 | ABR area 0 ↔ area 1, dua virtual-link (R15 & R16) |
| `R15_bandung_as65114.cfg` | R15 | ABR area 1 ↔ area 2 |
| `R16_bandung_as65114.cfg` | R16 | ABR area 1 ↔ area 2 |
| `MLS6_bandung_l3switch.cfg` | MLS6 | L3 switch, gateway VLAN 17 & 18 |
| `MLS7_bandung_l3switch.cfg` | MLS7 | L3 switch, gateway VLAN 19 |
| `MLS8_bandung_l3switch.cfg` | MLS8 | L3 switch, gateway VLAN 20 |
| `pc7_vlan17.cfg` … `pc10_vlan20.cfg` | PC7–PC10 | Konfigurasi VPCS (alamat + gateway + DNS) |

## Aturan format berkas per perangkat

Setiap `.cfg` = **blok komentar header** (8–16 baris berawalan `!` untuk IOS atau
`#` untuk VPCS) diikuti **isi konfigurasi verbatim** dari berkas sumber. Header
hanya berisi metadata (peran, nomor AS, loopback, daftar link) dan tidak pernah
mengubah satu baris perintah pun. Verifikasi:

```bash
python3 tools/verify_configs.py
```

Skrip tersebut memotong header komentar, membandingkan badan berkas dengan blok
yang sesuai pada `konfigurasi_bandung.txt` per perangkat, lalu melaporkan
`VERBATIM` atau menampilkan diff.

## Tabel pengalamatan

| Perangkat | Loopback0 | Interface | Alamat | Tetangga |
|---|---|---|---|---|
| R12 | 10.255.0.12 | Ethernet0/0 | 10.0.101.2/30 | R10 — 10.0.101.1 (eBGP AS 65113) |
| | | Ethernet0/1 | 10.14.0.1/30 | R13 — 10.14.0.2 |
| | | Ethernet0/2 | 10.14.0.5/30 | R14 — 10.14.0.6 |
| R13 | 10.255.0.13 | Ethernet0/0 | 10.14.0.2/30 | R12 |
| | | Ethernet0/1 | 10.14.0.9/30 | R14 — 10.14.0.10 |
| | | Ethernet0/2 | 10.14.3.1/30 | MLS6 — 10.14.3.2 |
| R14 | 10.255.0.14 | Ethernet0/0 | 10.14.0.6/30 | R12 |
| | | Ethernet0/1 | 10.14.0.10/30 | R13 |
| | | Ethernet0/2 | 10.14.1.1/30 | R15 — 10.14.1.2 |
| | | Ethernet0/3 | 10.14.1.5/30 | R16 — 10.14.1.6 |
| R15 | 10.255.0.15 | Ethernet0/0 | 10.14.1.2/30 | R14 |
| | | Ethernet0/1 | 10.14.2.1/30 | MLS7 — 10.14.2.2 |
| R16 | 10.255.0.16 | Ethernet0/0 | 10.14.1.6/30 | R14 |
| | | Ethernet0/1 | 10.14.2.5/30 | MLS8 — 10.14.2.6 |
| MLS6 | 10.255.1.6 | Ethernet0/0 | 10.14.3.2/30 | R13 |
| | | Vlan17 / Vlan18 | 192.168.17.1/24, 192.168.18.1/24 | PC7, PC8 |
| MLS7 | 10.255.1.7 | Ethernet0/0 | 10.14.2.2/30 | R15 |
| | | Vlan19 | 192.168.19.1/24 | PC9 |
| MLS8 | 10.255.1.8 | Ethernet0/0 | 10.14.2.6/30 | R16 |
| | | Vlan20 | 192.168.20.1/24 | PC10 |

## VLAN dan segmen pengguna

| VLAN | Subnet | Gateway (SVI) | Host | Berada di area |
|---|---|---|---|---|
| 17 | 192.168.17.0/24 | 192.168.17.1 (MLS6) | PC7 — 192.168.17.10 | 0 |
| 18 | 192.168.18.0/24 | 192.168.18.1 (MLS6) | PC8 — 192.168.18.10 | 0 |
| 19 | 192.168.19.0/24 | 192.168.19.1 (MLS7) | PC9 — 192.168.19.10 | 2 |
| 20 | 192.168.20.0/24 | 192.168.20.1 (MLS8) | PC10 — 192.168.20.10 | 2 |

## Catatan penting

- **Hanya R12 yang berbicara BGP.** R13–R16 dan MLS6–MLS8 murni OSPF 14; wilayah
  Bandung tidak memakai iBGP (sesuai analisis laporan, soal no. 1).
- **Redistribusi dibatasi prefix-list**, bukan `redistribute` polos: arah
  OSPF→BGP memakai `BANDUNG-VLANS` (VLAN 17–20), arah BGP→OSPF memakai
  `EXTERNAL-FROM-BGP` (default + VLAN 11–16). Ini yang mencegah route feedback.
- **Sisi eBGP memakai 10.0.101.0/30, bukan 10.0.19.0/30.** Alamat 10.0.19.2
  muncul hanya pada studi kasus kegagalan di laporan; konfigurasi kerja memakai
  10.0.101.1 (R10) ↔ 10.0.101.2 (R12).
- **Default route disebar lewat BGP**, sementara `default-information originate`
  pada R12 hanya menyuntik default ke OSPF internal bila default BGP valid.
- Area 2 **tidak** memakai `stub`/`no-summary` pada konfigurasi final; keterjangkauan
  area 0 dijaga oleh dua virtual-link di R14 menuju R15 dan R16.
