#!/usr/bin/env python3
"""Verifikasi bahwa setiap .cfg berisi konfigurasi verbatim dari sumbernya.

Setiap berkas per perangkat = header komentar (metadata) + badan konfigurasi.
Skrip ini membuang header komentar, mengambil blok perangkat yang sesuai dari
configs/konfigurasi_bandung.txt, lalu membandingkan baris demi baris.

Keluaran: satu baris per berkas + ringkasan. Exit code 1 bila ada yang menyimpang.
"""
import difflib
import hashlib
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONFIGS = ROOT / "configs"
SOURCE = CONFIGS / "konfigurasi_bandung.txt"
EXPECTED_MD5 = "1f952c96483fa3722e6844bf714e0643"

# berkas .cfg -> nama perangkat pada banner sumber
MAPPING = {
    "R12_bandung_as65114.cfg": "R12",
    "R13_bandung_as65114.cfg": "R13",
    "R14_bandung_as65114.cfg": "R14",
    "R15_bandung_as65114.cfg": "R15",
    "R16_bandung_as65114.cfg": "R16",
    "MLS6_bandung_l3switch.cfg": "MLS6",
    "MLS7_bandung_l3switch.cfg": "MLS7",
    "MLS8_bandung_l3switch.cfg": "MLS8",
    "pc7_vlan17.cfg": "PC7",
    "pc8_vlan18.cfg": "PC8",
    "pc9_vlan19.cfg": "PC9",
    "pc10_vlan20.cfg": "PC10",
}


def parse_source(text: str) -> dict:
    """Pecah sumber menjadi {perangkat: [baris konfigurasi]}."""
    blocks, cur, body = {}, None, []
    for line in text.splitlines():
        m = re.match(r"^[!#] (R\d+|MLS\d+|PC\d+) \(", line)
        if m:
            if cur:
                blocks[cur] = body
            cur, body = m.group(1), []
            continue
        if cur is not None:
            if re.match(r"^[!#] ={10,}$", line):
                continue
            body.append(line)
    if cur:
        blocks[cur] = body
    return {k: trim(v) for k, v in blocks.items()}


def trim(lines):
    lines = list(lines)
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    return lines


def body_of(path: pathlib.Path):
    """Buang blok komentar header (baris '!' atau '#' di awal berkas)."""
    lines = path.read_text().splitlines()
    i = 0
    while i < len(lines) and (lines[i].startswith(("!", "#")) or not lines[i].strip()):
        i += 1
    return trim(lines[i:])


def main() -> int:
    if not SOURCE.exists():
        print(f"GAGAL: sumber tidak ada: {SOURCE}")
        return 1

    digest = hashlib.md5(SOURCE.read_bytes()).hexdigest()
    status = "OK" if digest == EXPECTED_MD5 else "BERBEDA"
    print(f"sumber  : {SOURCE.name}")
    print(f"md5     : {digest}  [{status} terhadap berkas asli]")
    if digest != EXPECTED_MD5:
        print("         (sumber pernah diubah — periksa ulang isinya)")
    print()

    blocks = parse_source(SOURCE.read_text())
    failures = 0
    for fname, dev in MAPPING.items():
        path = CONFIGS / fname
        if not path.exists():
            print(f"  HILANG  {fname}")
            failures += 1
            continue
        if dev not in blocks:
            print(f"  ?       {fname}: blok {dev} tidak ditemukan di sumber")
            failures += 1
            continue
        got, want = body_of(path), blocks[dev]
        if got == want:
            print(f"  VERBATIM {fname:28s} {dev:5s} {len(want):3d} baris")
        else:
            failures += 1
            print(f"  MENYIMPANG {fname} ({dev})")
            for line in difflib.unified_diff(
                want, got, f"sumber:{dev}", f"berkas:{fname}", lineterm=""
            ):
                print("      " + line)

    print()
    total = len(MAPPING)
    if failures:
        print(f"HASIL: {total - failures}/{total} berkas verbatim, {failures} bermasalah")
        return 1
    print(f"HASIL: {total}/{total} berkas verbatim terhadap konfigurasi_bandung.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
