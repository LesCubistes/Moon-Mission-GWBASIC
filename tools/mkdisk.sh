#!/bin/bash
# Build the Moon Mission disk. The whole game fits on one 360K floppy with GW-BASIC on it.
# Needs mtools and pcbasic (pip install pcbasic). Put your own GWBASIC.EXE in dos/ (not committed).
#   disks/MOON/     every file for the disk, loose: copy this folder to a DOS PC and run
#                   MAKEDISK there to make the floppy
#   disks/MOON.IMG  the same files as a 360K floppy image, for an emulator or an image writer
# A data disk: boot DOS from its own disk, then A: and GO. High scores (LANDHS.DAT) are saved on it.
# With the Laser XT's SPEED.COM in dos/ too, it and LASERCHK.COM go along, for MAKEBOOT.
# usage: tools/mkdisk.sh [MOON.IMG] [FOLDER]
set -e
R=$(cd "$(dirname "$0")/.." && pwd)
IMG=${1:-$R/disks/MOON.IMG}
OUT=${2:-$R/disks/MOON}
command -v pcbasic >/dev/null || { echo "pcbasic not found (pip install pcbasic)"; exit 1; }
python3 "$R/tools/gamefiles.py" "$OUT"
if [ -f "$R/dos/GWBASIC.EXE" ]; then cp "$R/dos/GWBASIC.EXE" "$OUT/"
else echo "Note: no dos/GWBASIC.EXE, so GW-BASIC is not on the disk. Add your own copy."; fi
if [ -f "$R/dos/SPEED.COM" ]; then cp "$R/dos/SPEED.COM" "$R/assets/LASERCHK.COM" "$OUT/"; fi
python3 "$R/tools/gamefiles.py" --image "$OUT" "$IMG"
