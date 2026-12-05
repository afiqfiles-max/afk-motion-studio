#!/usr/bin/env bash
# Uji regresi motion_kit memakai fixture video asli pemilik. Fixture itu berisi konten klien, jadi TIDAK ikut
# repo publik: di sini selalu dilewati (exit 2 = SKIP). Uji kit gaya: `ms gallery`; uji kamera 3D: cam3d_selftest.sh.
echo "KIT SKIP: fixture motion_kit tidak dibundel di repo publik"; exit 2
