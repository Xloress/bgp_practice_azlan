# Praktikum BGP Multi-AS dan OSPF Multi-Area

Repositori ini berisi dokumentasi dan konfigurasi praktikum BGP (iBGP/eBGP) dan OSPF multi-area yang dilakukan di Polban, dengan fokus pada topologi jaringan enterprise.

---

## 📌 Abstrak & Alur Proyek

Proyek ini mengimplementasikan **protokol BGP (iBGP/eBGP)** dan **OSPF multi-area** dalam lingkungan jaringan enterprise yang disimulasikan. Proyek dibagi menjadi tiga tahap:

1. **Perancangan Topologi**: Merancang struktur jaringan dengan empat lokasi (Banjarmasin, Denpasar, Semarang, Bandung).
2. **Implementasi Konfigurasi**: Mengonfigurasi router dan switch menggunakan Cisco IOS.
3. **Verifikasi Hasil**: Melakukan pengujian konektivitas, redundansi, dan mekanisme failover.

---

## 🔬 Spesifikasi Teknis

- **Protokol yang Digunakan**: BGP (iBGP, eBGP), OSPF (Multi-Area)
- **Perangkat yang Terlibat**: Router Cisco (R1-R16), Switch (MLS1-MLS8)
- **Topologi**: Multi-AS dengan empat lokasi (Banjarmasin AS 65112, Denpasar AS 65111, Semarang AS 65113, Bandung AS 65114)
- **Fitur Utama**: Virtual Link OSPF, redistribusi BGP, segmentasi VLAN

---

## 🗺️ Diagram Topologi Jaringan

![Topologi Jaringan](assets/topology/topologi_jaringan.jpg)
*Diagram topologi multi-AS dengan OSPF multi-area dan peering BGP.*

---

## 📂 Struktur Repositori

```
├── docs/                  # Dokumen resmi (laporan praktikum, modul teori)
│   ├── laporan_infrastruktur.pdf  # Laporan infrastruktur jaringan
│   └── modul_3_bgp.pdf           # Modul teori BGP
├── configs/               # File konfigurasi perangkat (router, switch)
│   └── konfigurasi_bandung.txt  # Konfigurasi router untuk lokasi Bandung
├── assets/                # Gambar, grafik, dan media pendukung
│   ├── topology/          # Diagram topologi
│   │   └── topologi_jaringan.jpg  # Gambar topologi jaringan
│   └── verification/       # Bukti verifikasi laboratorium
├── README.md              # Dokumentasi utama repositori
└── LICENSE               # Lisensi MIT
```

---

## 🛠️ Konfigurasi Utama

### Konfigurasi Router R12 (ASBR) di Bandung (AS 65114)

```
! Konfigurasi BGP pada Router R12
router bgp 65114
 neighbor 10.0.19.2 remote-as 65113
 neighbor 10.0.19.2 ebgp-multihop 2
 neighbor 10.0.19.2 update-source Loopback0
 address-family ipv4
  neighbor 10.0.19.2 activate
  redistribute ospf 14 match internal external 1 external 2
 exit-address-family

! Konfigurasi OSPF pada Router R14 (ABR)
router ospf 14
 router-id 192.168.0.14
 log-adjacency-changes
 network 192.168.17.0 0.0.0.255 area 0
 network 192.168.18.0 0.0.0.255 area 0
 area 1 virtual-link 10.255.0.15
 area 1 virtual-link 10.255.0.16
 area 2 stub no-summary
 network 192.168.19.0 0.0.0.255 area 2
 network 192.168.20.0 0.0.0.255 area 2
```

---

## 📖 Panduan Replikasi

Untuk mereplikasi proyek ini:
1. Siapkan lingkungan laboratorium router/switch atau gunakan simulator seperti PNETLab.
2. Konfigurasi router dan switch sesuai dengan file konfigurasi yang tersedia.
3. Verifikasi adjacency OSPF dan peering BGP menggunakan perintah berikut:
   ```
   show ip ospf neighbor
   show ip bgp summary
   ```

---

## 📚 Dokumen Pendukung

- **Laporan Infrastruktur Jaringan**: [laporan_infrastruktur.pdf](docs/laporan_infrastruktur.pdf)
- **Modul Teori BGP**: [modul_3_bgp.pdf](docs/modul_3_bgp.pdf)

---

## 📸 Galeri Gambar

![Topologi Jaringan](assets/topology/topologi_jaringan.jpg)
*Diagram topologi jaringan dengan OSPF multi-area dan peering BGP.*

---

## Referensi

- [Dokumentasi OSPF Cisco](https://www.cisco.com/c/en/us/td/docs/ios/ios-xe/iproute_ospf/configuration/xe-3s/iro-xe-3s-book/iro-bgp.html)
- [Best Practices BGP](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/iproute_bgp/configuration/xe-3s/irg-xe-3s-book/irg-bgp.html)
- [PNETLab Simulation Guide](https://pnetlab.com/)
