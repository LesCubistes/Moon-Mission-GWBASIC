#!/usr/bin/env python3
"""Put the game together in one folder, ready for one disk: every build uses this (tools/mkdisk.sh, the release
package and the desktop launchers), so they all carry the same files.

- MOON.BAS and LANDER.BAS without their comment text (tools/stripbas.py), tokenized by pcbasic when it is
  installed (they load about 3x faster on an 8088); without pcbasic they stay plain text, which runs too.
- The big pictures and data files (PACKED) packed by tools/lz.py under the same names. The programs unpack
  them with UNPACK.BIN. The repo keeps them unpacked, so the art tools don't change.
- GO.BAT, GOTV.BAT (color on a TV or composite monitor), MAKEDISK.BAT, MAKEBOOT.BAT and README.TXT.
DOS, GW-BASIC and SPEED.COM are never added here.

usage: tools/gamefiles.py FOLDER              (the folder is emptied of old game files first)
       tools/gamefiles.py --image FOLDER IMG  (a 360K floppy image of everything in the folder)"""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import lz

PACKED = {'MOONBG.PIC', 'ROLL.DAT',                                                     # MOON.BAS
          'ORBIT.PIC', 'EASY.PIC', 'MEDIUM.PIC', 'HARD.PIC', 'WRECK.PIC', 'CRATER.PIC', # LANDER.BAS
          'COCKPIT.PIC', 'CK1.DAT', 'CK2.DAT', 'CK3.DAT', 'CKCOM.DAT',
          'BRAKE.RLE', 'BRIEF1.RLE', 'BRIEF2.RLE', 'BRIEF3.RLE', 'EASYL.RLE', 'EASYR.RLE',
          'MEDIUML.RLE', 'MEDIUMR.RLE', 'HARDL.RLE', 'HARDR.RLE'}
UNUSED = {'LANDED.PIC', 'OFL.SPR', 'OLM.SPR', 'OLMK.SPR', 'WRECK.SPR', 'CRATER.SPR',    # no program loads these
          'LASERCHK.COM'}                                                              # only useful with SPEED.COM
SCRATCH = 16384                          # the programs' scratch memory for a packed file
LABEL = 'MOONMISSION'


def stage(folder, root=ROOT):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    for name in ('MOON', 'LANDER'):
        source = root / 'src' / f'{name}.BAS'
        for line in source.read_bytes().splitlines():
            if len(line) > 250:          # GW-BASIC cuts the rest of the program off at a line over 255
                raise SystemExit(f'{source}: line {line.split()[0].decode()} exceeds 250 characters')
        with tempfile.TemporaryDirectory() as tmp:
            plain = Path(tmp) / f'{name}.BAS'
            subprocess.run([sys.executable, str(root / 'tools/stripbas.py'), str(source), str(plain)], check=True)
            if shutil.which('pcbasic'):
                subprocess.run(['pcbasic', '--convert=b', str(plain), str(folder / f'{name}.BAS')], check=True)
            else:
                shutil.copyfile(plain, folder / f'{name}.BAS')
    for asset in sorted((root / 'assets').iterdir()):
        if not asset.is_file() or asset.name.startswith('.') or asset.name in UNUSED:
            (folder / asset.name).unlink(missing_ok=True)
        elif asset.name in PACKED:
            data = lz.bload_payload(asset)
            packed = lz.pack(data)
            if lz.unpack(packed) != data or len(packed) + 16 > SCRATCH:
                raise SystemExit(f'{asset}: does not pack into {SCRATCH} bytes')
            lz.bsave(folder / asset.name, packed)
        else:
            shutil.copyfile(asset, folder / asset.name)
    (folder / 'GO.BAT').write_bytes(b'@ECHO OFF\r\nGWBASIC MOON\r\n')
    (folder / 'GOTV.BAT').write_bytes(b'@ECHO OFF\r\nSET MOONTV=1\r\nGWBASIC MOON\r\nSET MOONTV=\r\n')
    for name in ('MAKEDISK.BAT', 'MAKEBOOT.BAT', 'README.TXT'):
        text = (root / 'tools/ci' / name).read_bytes().replace(b'\r\n', b'\n').replace(b'\n', b'\r\n')
        (folder / name).write_bytes(text)


def make_image(folder, image):
    """A 360K image. Two placeholder files take the first two directory entries and the first 80K, the game
    goes after them, then they are deleted: SYS (MAKEBOOT) finds the entries and the space it needs, even DOS 3.3's."""
    def run(*args):
        subprocess.run([str(a) for a in args], check=True)
    image = Path(image)
    image.parent.mkdir(parents=True, exist_ok=True)
    with image.open('wb') as f:
        f.truncate(360 * 1024)
    run('mformat', '-i', image, '-f', '360', '::')
    with tempfile.TemporaryDirectory() as tmp:
        for name in ('IO.$$$', 'MSDOS.$$$'):
            (Path(tmp) / name).write_bytes(b'\0' * 40 * 1024)
            run('mcopy', '-i', image, Path(tmp) / name, '::/')
    run('mcopy', '-i', image, *sorted(p for p in Path(folder).iterdir() if p.is_file()), '::/')
    run('mlabel', '-i', image, f'::{LABEL}')
    run('mdel', '-i', image, '::/IO.$$$', '::/MSDOS.$$$')
    listing = subprocess.run(['mdir', '-i', str(image), '::/'], capture_output=True, text=True, check=True).stdout
    print(f'{image.name}: ' + ', '.join(' '.join(l.split()) for l in listing.splitlines() if 'bytes' in l))


if __name__ == '__main__':
    if len(sys.argv) == 4 and sys.argv[1] == '--image':
        make_image(sys.argv[2], sys.argv[3])
    elif len(sys.argv) == 2:
        stage(sys.argv[1])
    else:
        raise SystemExit(__doc__)
