#!/usr/bin/env bash
set -euo pipefail
root=$(cd "$(dirname "$0")/.." && pwd)
machine=${1:-cga}
case "$machine" in cga|tandy) ;; *) echo 'Use cga or tandy' >&2; exit 2;; esac
game="$root/build/desktop/moon"
PATH="$root/build/venv/bin:$PATH" python3 "$root/tools/gamefiles.py" "$game"
if [[ -f "$root/dos/GWBASIC.EXE" ]]; then
    cp "$root/dos/GWBASIC.EXE" "$game/"
fi
config="$root/build/desktop/$machine.conf"
cat > "$config" <<CFG
[sdl]
fullscreen = true
[dosbox]
machine = $machine
memsize = 1
[cpu]
core = normal
cputype = 8086
cpu_cycles = 300
[sblaster]
sbtype = none
[autoexec]
mount a "$game" -t floppy
a:
CFG
if [[ -f "$game/GWBASIC.EXE" ]]; then
    printf 'GWBASIC MOON\nexit\n' >> "$config"
else
    cat >> "$config" <<CFG
@echo off
cls
echo MOON MISSION - desktop workspace ready
echo.
echo Missing GWBASIC.EXE from your original disks.
echo Copy it into the repository dos folder, then relaunch.
echo.
echo A: Moon Mission   Machine: $machine
echo Type EXIT to close.
CFG
fi
exec env -u LD_PRELOAD flatpak run --filesystem="$root" io.github.dosbox-staging --noprimaryconf --conf "$config"
