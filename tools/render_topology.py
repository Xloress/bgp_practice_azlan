#!/usr/bin/env python3
"""Render assets/topology/topologi_jaringan.png — topologi Gedung Pusat Bandung (AS 65114).

Semua alamat IP, interface, dan area OSPF diambil dari
configs/konfigurasi_bandung.txt (konfigurasi verbatim perangkat), sehingga
diagram dapat diregenerasi dan diverifikasi terhadap konfigurasi.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 2200, 1340
BG = (13, 17, 23)
FG = (226, 232, 240)
MUTED = (148, 163, 184)
DIM = (100, 116, 139)
ACCENT = (56, 189, 248)   # area 0
PURPLE = (167, 139, 250)  # transit area 1
GREEN = (74, 222, 128)    # area 2
AMBER = (251, 191, 36)    # eBGP
BOX = (22, 30, 41)

F = "/usr/share/fonts/truetype/dejavu/"
def fnt(name, size):
    return ImageFont.truetype(F + name, size)

f_title = fnt("DejaVuSans-Bold.ttf", 34)
f_sub = fnt("DejaVuSans.ttf", 19)
f_dev = fnt("DejaVuSans-Bold.ttf", 21)
f_mono = fnt("DejaVuSansMono.ttf", 14)
f_link = fnt("DejaVuSansMono.ttf", 13)
f_tag = fnt("DejaVuSans-Bold.ttf", 14)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

boxes = {}

def dev(key, x, y, w, title, lines, col):
    h = 54 + 18 * len(lines)
    boxes[key] = (x, y, x + w, y + h)
    d.rounded_rectangle([x, y, x + w, y + h], 12, fill=BOX, outline=col, width=2)
    d.text((x + 14, y + 8), title, font=f_dev, fill=col)
    for i, ln in enumerate(lines):
        d.text((x + 14, y + 36 + 18 * i), ln, font=f_mono, fill=MUTED)
    return key

# ---------------- perangkat ----------------
dev("R12", 400, 300, 250, "R12  (ASBR)", [
    "Lo0   10.255.0.12/32",
    "E0/0  10.0.101.2/30 -> R10",
    "E0/1  10.14.0.1/30  -> R13",
    "E0/2  10.14.0.5/30  -> R14",
], ACCENT)

dev("R10", 860, 300, 250, "R10  (AS 65113)", [
    "10.0.101.1/30  eBGP",
    "ASBR Semarang",
    "origin default route",
], AMBER)

dev("R13", 200, 560, 250, "R13", [
    "Lo0   10.255.0.13/32",
    "E0/0  10.14.0.2/30  -> R12",
    "E0/1  10.14.0.9/30  -> R14",
    "E0/2  10.14.3.1/30  -> MLS6",
], ACCENT)

dev("R14", 620, 520, 250, "R14  (ABR + VL)", [
    "Lo0   10.255.0.14/32",
    "E0/0  10.14.0.6/30  -> R12",
    "E0/1  10.14.0.10/30 -> R13",
    "E0/2  10.14.1.1/30  -> R15",
    "E0/3  10.14.1.5/30  -> R16",
], ACCENT)

dev("MLS6", 60, 780, 250, "MLS6  (L3 switch)", [
    "Lo0   10.255.1.6/32",
    "E0/0  10.14.3.2/30  -> R13",
    "VLAN17 192.168.17.1/24",
    "VLAN18 192.168.18.1/24",
], ACCENT)

dev("R15", 620, 780, 230, "R15  (ABR)", [
    "Lo0   10.255.0.15/32",
    "E0/0  10.14.1.2/30  -> R14",
    "E0/1  10.14.2.1/30  -> MLS7",
], PURPLE)

dev("R16", 960, 900, 230, "R16  (ABR)", [
    "Lo0   10.255.0.16/32",
    "E0/0  10.14.1.6/30  -> R14",
    "E0/1  10.14.2.5/30  -> MLS8",
], PURPLE)

dev("MLS7", 1290, 780, 240, "MLS7  (L3 switch)", [
    "Lo0   10.255.1.7/32",
    "E0/0  10.14.2.2/30  -> R15",
    "VLAN19 192.168.19.1/24",
], GREEN)

dev("MLS8", 1290, 990, 240, "MLS8  (L3 switch)", [
    "Lo0   10.255.1.8/32",
    "E0/0  10.14.2.6/30  -> R16",
    "VLAN20 192.168.20.1/24",
], GREEN)

dev("PC7", 430, 780, 175, "PC7", ["192.168.17.10", "gw 192.168.17.1"], DIM)
dev("PC8", 430, 890, 175, "PC8", ["192.168.18.10", "gw 192.168.18.1"], DIM)
dev("PC9", 1600, 780, 175, "PC9", ["192.168.19.10", "gw 192.168.19.1"], DIM)
dev("PC10", 1600, 990, 175, "PC10", ["192.168.20.10", "gw 192.168.20.1"], DIM)

# ---------------- jalur ----------------
def poly(points, col, label=None, dash=False, lab_at=0.5, lab_dy=-10, width=3):
    for i in range(len(points) - 1):
        (x1, y1), (x2, y2) = points[i], points[i + 1]
        if dash:
            n = max(6, int(((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5 / 9))
            for k in range(0, n, 2):
                a = k / n
                b = min(1.0, (k + 1) / n)
                d.line([x1 + (x2 - x1) * a, y1 + (y2 - y1) * a,
                        x1 + (x2 - x1) * b, y1 + (y2 - y1) * b], fill=col, width=width)
        else:
            d.line([x1, y1, x2, y2], fill=col, width=width)
    if label:
        # posisi label di sepanjang polyline
        segs = []
        total = 0.0
        for i in range(len(points) - 1):
            (x1, y1), (x2, y2) = points[i], points[i + 1]
            L = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
            segs.append((total, total + L, (x1, y1), (x2, y2)))
            total += L
        target = total * lab_at
        for s0, s1, (x1, y1), (x2, y2) in segs:
            if s0 <= target <= s1 and s1 > s0:
                t = (target - s0) / (s1 - s0)
                mx, my = x1 + (x2 - x1) * t, y1 + (y2 - y1) * t + lab_dy
                tw = d.textlength(label, font=f_link)
                d.rectangle([mx - tw / 2 - 5, my - 10, mx + tw / 2 + 5, my + 10], fill=BG)
                d.text((mx - tw / 2, my - 8), label, font=f_link, fill=col)
                break

# area 0
poly([(650, 340), (860, 340)], AMBER, "eBGP 10.0.101.0/30", lab_dy=0)
poly([(505, 426), (330, 560)], ACCENT, "10.14.0.0/30", lab_dy=-4)
poly([(650, 400), (720, 520)], ACCENT, "10.14.0.4/30", lab_at=0.45)
poly([(450, 612), (620, 590)], ACCENT, "10.14.0.8/30", lab_dy=-12)
poly([(300, 672), (175, 780)], ACCENT, "10.14.3.0/30", lab_at=0.4, lab_dy=-6)

# area 1 (transit)
poly([(700, 664), (700, 780)], PURPLE, "10.14.1.0/30", lab_at=0.62, lab_dy=-10)
poly([(870, 600), (1075, 600), (1075, 900)], PURPLE, "10.14.1.4/30", lab_at=0.12, lab_dy=-12)

# area 2
poly([(850, 820), (1290, 820)], GREEN, "10.14.2.0/30  area 2", lab_at=0.35)
poly([(1190, 965), (1290, 1015)], GREEN, "10.14.2.4/30", lab_at=0.5, lab_dy=-12)

# akses VLAN
poly([(310, 820), (430, 820)], DIM, "VLAN 17", dash=True, lab_dy=-12)
poly([(310, 880), (370, 880), (370, 935), (430, 935)], DIM, "VLAN 18", dash=True, lab_at=0.8, lab_dy=-12)
poly([(1530, 815), (1600, 815)], DIM, "VLAN 19", dash=True, lab_dy=-12)
poly([(1530, 1025), (1600, 1025)], DIM, "VLAN 20", dash=True, lab_dy=-12)

# ---------------- virtual link ----------------
poly([(655, 663), (655, 800)], (248, 113, 113), None, dash=True, width=3)
poly([(880, 663), (880, 740), (900, 740), (900, 900)], (248, 113, 113), None, dash=True, width=3)
d.text((470, 706), "virtual-link area 1 -> 10.255.0.15", font=f_link, fill=(248, 113, 113))
d.text((806, 700), "virtual-link", font=f_link, fill=(248, 113, 113))
d.text((806, 718), "area 1 -> 10.255.0.16", font=f_link, fill=(248, 113, 113))

# ---------------- judul ----------------
d.text((60, 40), "Topologi Gedung Pusat Bandung - AS 65114", font=f_title, fill=FG)
d.text((60, 88), "Praktikum BGP, iBGP & eBGP Antar-AS - Politeknik Negeri Bandung - Kelompok 2 / 3A-TNK",
       font=f_sub, fill=MUTED)
d.text((60, 116), "Satu-satunya titik eBGP Bandung ada di R12 (ke R10, AS 65113); R13-R16 dan MLS6-MLS8 murni OSPF 14.",
       font=f_sub, fill=MUTED)

# ---------------- legenda ----------------
items = [
    (ACCENT, "OSPF area 0 / segmen VLAN 17-18"),
    (PURPLE, "Transit area 1 (R14-R15-R16)"),
    (GREEN, "OSPF area 2 / segmen VLAN 19-20"),
    (AMBER, "eBGP AS 65114 <-> AS 65113"),
    ((248, 113, 113), "virtual-link melintasi area 1"),
    (DIM, "akses VLAN (switchport access)"),
]
x, y = 560, 1100
d.text((x, y - 30), "Keterangan", font=f_tag, fill=FG)
for col, txt in items:
    d.line([x, y + 8, x + 34, y + 8], fill=col, width=4)
    d.text((x + 46, y), txt, font=f_mono, fill=MUTED)
    y += 26

d.text((60, 1290), "Diregenerasi deterministik dari configs/konfigurasi_bandung.txt "
                   "(script: tools/render_topology.py)", font=f_link, fill=DIM)

img.save("/home/ubuntu/bgp_practice_repo/assets/topology/topologi_jaringan.png", optimize=True)
print("ok", img.size)
