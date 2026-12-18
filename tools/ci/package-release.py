#!/usr/bin/env python3
"""Package the public release; never bundle DOS, BASIC or the Laser XT's SPEED.COM.

release/Moon-Mission-game.zip holds:
  README.TXT            the player's guide (tools/ci/README.TXT)
  FLOPPY/MOON.IMG       the whole game on one 360K data disk
  MOON/                 the same files in one folder, for a hard disk, DOSBox or MAKEDISK.BAT
  source/, README.md    the BASIC sources and the developer notes
tools/gamefiles.py puts the files together. The image keeps room at the very start of the disk for the
DOS system files, so MAKEBOOT (SYS) can make it bootable even on DOS 3.x, which needs IO.SYS there.
"""
import hashlib
from pathlib import Path
import shutil
import sys
import zipfile

root = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(root / 'tools'))
import gamefiles

if not shutil.which('pcbasic'):
    raise SystemExit('pcbasic not found: the release carries tokenized programs')
release = root / 'release'
stage = root / 'build/release'
if stage.exists():
    shutil.rmtree(stage)
stage.mkdir(parents=True)
release.mkdir(exist_ok=True)
game = stage / 'MOON'
gamefiles.stage(game)
gamefiles.make_image(game, stage / 'FLOPPY/MOON.IMG')
shutil.copy2(game / 'README.TXT', stage / 'README.TXT')
shutil.copytree(root / 'src', stage / 'source')
shutil.copy2(root / 'README.md', stage / 'README.md')
archive = release / 'Moon-Mission-game.zip'
with zipfile.ZipFile(archive, 'w', zipfile.ZIP_DEFLATED) as z:
    for path in sorted(stage.rglob('*')):
        if path.is_file():
            z.write(path, path.relative_to(stage))
digest = hashlib.sha256(archive.read_bytes()).hexdigest()
(release / 'SHA256SUMS').write_text(f'{digest}  {archive.name}\n')
print(f'Created {archive}: {digest}')
