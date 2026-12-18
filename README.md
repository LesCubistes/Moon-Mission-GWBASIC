# Moon Mission (GW-BASIC)

By Ryan Barrineau. A space game written in GW-BASIC for a VTech Laser XT (8088, CGA), played from one floppy.

![Title sequence](earthrise_preview.gif)

The first mission is **Moon Landing**: pick a landing site from orbit, then fly the lunar module down onto a landing pad. Every screen of the level is shown in [`docs/screens.png`](docs/screens.png).

## Download and play
Get **Moon-Mission-game.zip** from [Releases](https://github.com/LesCubistes/Moon-Mission-GWBASIC/releases) and read `README.TXT` inside. It has the game as one 360K floppy image (`FLOPPY/MOON.IMG`) and the same files in a `MOON` folder, for a hard disk, DOSBox or making your own floppy.

(One disk and `GOTV` start with v1.1.0. The older v1.0.0 is the two-disk game, START and LUNAR LANDING; if you have that one, follow the `README.TXT` in its ZIP.)

**What you need:** an IBM PC/XT/AT or compatible with CGA graphics (a Tandy 1000 works too) or DOSBox; 512K of memory (with less, the title Moon stands still and the touchdown replay is skipped); DOS 3.0 or later; and **your own GW-BASIC** (3.22 tested, Tandy BASIC 2.02 also runs it). DOS and GW-BASIC are not included.

- **Floppy:** copy your GWBASIC.EXE onto the disk, boot DOS, put the disk in A: and type `A:` then `GO`. One drive is all you need and there is nothing to swap.
- **Boot straight into the game:** from DOS, run `B:MAKEBOOT B: C:\DOS\GWBASIC.EXE` (the game disk's drive, then your GWBASIC.EXE). It runs `SYS` and copies COMMAND.COM and GW-BASIC onto the disk with an AUTOEXEC.BAT. The image keeps the start of the disk free so `SYS` works even on DOS 3.3. Use DOS 3.x: the system files of DOS 5 and later are too big to share a 360K disk with the game and GW-BASIC.
- **Hard disk or DOSBox:** copy the `MOON` folder, put GWBASIC.EXE in it, then `CD \MOON` and `GO`.

## The disk
The whole game, title to high scores, is on one 360K disk with GW-BASIC. `tools/mkdisk.sh` builds it two ways:

| Output | What it's for |
|---|---|
| `disks/MOON/` | Every file for the disk, loose. `MAKEDISK` makes the floppy from this folder on a DOS PC |
| `disks/MOON.IMG` (label MOONMISSION) | The same files as a 360K image, for an image writer or a floppy emulator |

It used to take two disks (START and LUNAR LANDING). The pictures, the cockpit scenery and the title's rolling ground are now packed (`tools/lz.py`), which took the game from about 440K to 220K, GW-BASIC included. It is a data disk: boot DOS from its own disk first, or run MAKEBOOT. High scores are saved on it as `LANDHS.DAT`, so leave the write-protect tab off.

### Making the floppy in DOS
Copy the `MOON` folder to a DOS PC with GWBASIC.EXE in it, then, with the floppy drive as B::

```
CD \MOON
MAKEDISK B:
```

`MAKEDISK` formats the floppy to 360K (this erases it) and copies the game. It only accepts A: or B:.

**Use 360K, not 720K, for a 5.25" disk.** An XT's 5.25" drive has 40 tracks. A 5.25" disk written as 720K uses 80, and that drive can't read it. (A 720K **3.5"** disk is fine in a 720K drive: `MAKEDISK A: /F:720`.)

**Use a blank double density disk that has never been formatted in a 360K drive**, or one wiped with a bulk eraser. A 1.2MB drive writes a thinner track than a 360K drive, so on a used disk the old wide track shows through and the XT gets read errors. High density (1.2MB) disks don't work for this.

## Playing
Boot DOS (on a Laser XT, run `SPEED F` for fast mode), put the Moon Mission disk in A:, then type `A:` and `GO`. Leave the disk in while you play: the game loads each part as it needs it. If the disk is missing when a program loads, the game asks for it back.

**On a TV or composite monitor** (the RCA output of a CGA card or the Laser XT), type `GOTV` instead of `GO`. The game's normal CGA palette (cyan, red, grey) turns off the color signal, so a TV shows it in shades of grey. `GOTV` turns the color signal on and uses cyan, magenta and white. Composite mixes colors that sit side by side, so the shades won't match an RGB monitor, and fine dots can pick up a tint. Use `GO` on a CGA or VGA monitor.

On a Tandy 1000 the game sets the Tandy's own palette registers so the colors match the CGA (cyan, red, grey).

The title plays an Earthrise to *Also sprach Zarathustra*: the Moon's surface rolls toward you while the Earth climbs over the horizon, then MOON MISSION and "by Ryan Barrineau" appear. The ground keeps rolling under the menu. After the music it shows the high scores. Any key goes to the mission menu.

Anything slow shows LOADING... (starting up, loading the mission, the braking burn, a new landing site, going back to the title), and keys pressed during a load are thrown away, so a stray press can't skip the braking burn, fire a thruster or pick a menu item.

**Mission briefing.** Starting Moon Landing shows three pages before the landing site screen: the goal and the keyboard, the gamepad and how to read the gauges, then a safe landing, scoring and the three sites. Any key turns the page; Esc skips the rest. It shows each time the mission is started from the menu.

**Orbit (choose a site).** The Moon's horizon is split into three zones: Tranquility (Easy), Fra Mauro (Medium), Hadley Rille (Hard). 4/6 or the arrow keys drift left and right (no fuel used, no points). 2, down arrow or Enter fires the descent. Esc returns to the menu.

**Braking burn.** A short hands-off cutscene: zoomed far out, the small lander flies over the Moon engine-first to slow down (POWERED DESCENT), swings upright (PITCHOVER) and heads for the site marked on the limb (APPROACH PHASE). No fuel used. Any key skips it (keys pressed while it loads don't count).

**Landing (keypad, NumLock on).**

| Key | Action |
|---|---|
| 8 / 5 (or grey + / -) | Main engine throttle up / down, 10% a press |
| 0 or Space | Main engine off |
| 4 6 | Push left / right |
| 7 9 | Lift up-left / up-right |
| 1 2 3 | Push down |
| Esc | Back to orbit |

The arrow keys and the keypad with NumLock off work the same as the number keys.

**The gauges.** The top line shows the fuel bar, LANDER n/3 and the mission time. Under it: **ALT** height above the ground, **H** sideways speed (+1.5 means moving right), **V** up/down speed (-3.2 means moving down) and **THR** engine power in percent.

No walls at the top or sides. Climb off the top and the lander hides while a marker on the top edge shows where it is (the HUD keeps the altitude); gravity brings it back, and fuel limits how far you can go. Fly off the left or right edge and the screen flips to danger ground on that side: boulders, crevasses and steep slopes with nowhere safe to land, ending in a natural wall (a crater rim, a ridge, Mount Hadley's flank). Fly back to return to the site.

Land on a flat patch slowly and nearly level: V no faster than -4.0, H within 2.0, and both feet on level ground. Touching down too fast, drifting, landing on a slope or flying into terrain all crash, in five different ways (hard landing, impact, tipping over, sliding off a rim, and a rare runaway thruster).

## Scoring
Each level gives 3 landers. A crash with landers left shows a short report and the next lander starts. Losing all three ends the level with a picture: the wreck (last one crashed) or a crater (last one exploded).

**Touchdown, from the cockpit.** A safe landing replays the last 10 seconds of your own descent out of the commander's window: helmet visor at the edges, glove on the throttle, a glass panel counting down altitude and speeds. The horizon rises as you sink toward the surface, the land slides past in the direction you were drifting (near ground faster than far), engine dust streaks across the bottom, then the touchdown jolt, CONTACT and ENGINE STOP. The score comes up on the panel. Each site has its own view: the flat dark mare at Tranquility, Cone crater's rim and the boulder field at Fra Mauro, Mount Hadley and the rille at Hadley. Any key skips to the score.

**Score = (soft landing + time bonus) x pad x lander used**
- Soft landing: up to 500, less for vertical speed and drift at touchdown
- Time bonus: 2000, minus 50 per second
- Pad: each site has three pads. Black is the easiest and pays least, dark grey is the middle, solid grey is the narrowest and pays most
- Lander used: 1st 100%, 2nd 50%, 3rd 25%

| Site | Fuel | Pads (black / dark grey / grey) |
|---|---|---|
| Tranquility Base (Easy) | 800 | x2 / x3 / x5 |
| Fra Mauro (Medium) | 700 | x3 / x5 / x7 |
| Hadley Rille (Hard) | 650 | x4 / x7 / x10 |

A fast pilot does best on the far, high-paying pad; a slower one often scores more on a closer pad. The top 10 (initials, score, site) are saved on the disk. The table starts empty and fills as you play.

## Files
| File | What it is |
|---|---|
| `src/MOON.BAS` | Title (Earthrise over a rolling moonscape, music, twinkling stars, shooting stars), high scores, mission menu, gamepad setup |
| `src/LANDER.BAS` | Moon Landing: mission briefing, orbit site selection, braking burn, landing physics, crashes, scoring, high score entry, end pictures |
| `src/MOONPAL.BAS` | CGA palette test scene (not on the disks) |
| `assets/*.PIC` | `BLOAD` images of CGA video RAM: title moon, orbit, the three landing sites, landed / wreck / crater pictures |
| `assets/*.MAP` | Collision maps for each site: ground height per column, and the highest ground under the lander's footprint |
| `assets/*.SPR` | `GET`/`PUT` sprites: lander and mask, engine flames, thruster puffs, crash poses, dust plumes, Earth, title, the "by Ryan Barrineau" credit (`CREDIT.SPR`) |
| `assets/ROLL.DAT`, `assets/ROLL.BIN` | The title's rolling moonscape: the pre-drawn ground in 10 depth bands, the skyline masks and the Earth (`ROLL.DAT`, 54K), and the routine that draws each frame (`ROLL.BIN`) |
| `assets/BRIEF1.RLE` .. `BRIEF3.RLE` | The three mission briefing pages |
| `assets/fonts/` | Dancing Script (SIL Open Font License, `OFL.txt`), the script used for the credit |
| `asm/laserchk.asm` | `LASERCHK.COM`: exits with ERRORLEVEL 1 on a Laser XT (looks for "Central Point" in the BIOS ROM) |
| `tools/mkdisk.sh` | Builds the disk: the `disks/MOON/` folder and `disks/MOON.IMG` (put your own GWBASIC.EXE in `dos/`) |
| `tools/gamefiles.py` | Puts the game's files together for every build (disk, release, desktop launchers): tokenizes the programs, packs the big files, leaves out the unused ones |
| `tools/lz.py`, `asm/unpack.asm` | The packer, and `UNPACK.BIN`, the 8086 routine both programs `CALL` to unpack a file |
| `tools/stripbas.py` | Takes the comment text out of the programs that go on the disk (the sources keep it) |
| `tools/ci/MAKEDISK.BAT`, `tools/ci/MAKEBOOT.BAT` | On the disk: make the floppy from the folder; make the floppy bootable |
| `tools/mkart.py`, `tools/earth.py` | Title art: cratered moon with a gently curved horizon, starfield, title, the "by Ryan Barrineau" credit, the lit Earth from real coastline data (`pip install global-land-mask`) |
| `tools/mkrollmoon.py` | The rolling moonscape: `ROLL.DAT` and `ROLL.BIN` (assembles `asm/roll.asm` with NASM). Given a GIF name it also writes a preview drawn by a Python copy of the machine code |
| `asm/roll.asm` | `ROLL.BIN`, the 8086 routine MOON `CALL`s once per clock tick: moves the ground one step toward the viewer, draws the rising Earth, keeps the stars and leaves the menu box and pad hints alone |
| `tools/mkbrief.py` | The mission briefing pages, drawn with the CGA font (from PC-BASIC) and the game's own lander sprites |
| `tools/mklevel.py`, `tools/mksites.py` | Tranquility, and Fra Mauro / Hadley Rille terrain, pads and collision maps; lander, flame and crash sprites |
| `tools/mkorbit.py` | The orbit screen |
| `tools/mkbrake.py` | The braking burn cutscene: `BRAKE.RLE` (scene) and `BRAKE.SPR` (small lander in four poses, each with mask and flame) |
| `tools/mkdanger.py` | The danger screens left and right of each site: `EASYL.RLE`, `EASYR.RLE`, ... and their `.MAP` collision maps |
| `tools/mklanded.py` | The landed, wreck and crater pictures (based on an Apollo surface photo, drawn in our lander's style). LANDED.PIC is kept for the surface mission and isn't on the disk |
| `tools/mkckpit.py` | The cockpit ending: `COCKPIT.PIC`, each site's scenery (`CK1.DAT`..`CK3.DAT`: a ground strip and a rim strip that wrap around, plus horizon tables), the shared `CKCOM.DAT` (window shape, slide speeds, dust) and `CKPIT.BIN`. Also writes preview GIFs drawn by a Python copy of the machine code |
| `tools/mkcockpit.py` | The cockpit picture and site scenery shared with `mkckpit.py`; run on its own it makes the design mockups |
| `asm/ckpit.asm` | `CKPIT.BIN`, the small 8086 routine LANDER `CALL`s for jobs BASIC is too slow or can't do: drawing the cockpit window view each frame, unpacking RLE screens, flipping to a stored screen and its map, and copying sprites between arrays |
| `tools/mkdust.py`, `tools/mkstars.py` | Engine dust sprites; picks the stars that twinkle |
| `tools/flytest.py` | Boots a disk image in DOSBox-X at XT speed, plays a timed key script and saves screenshots (needs a bootable image: see MAKEBOOT) |
| `tools/mml2wav.py` | Renders the `PLAY` music to a WAV preview |
| `docs/design/` | Design mockups made along the way |

## Building
Needs Python 3 (numpy, Pillow), mtools, PC-BASIC (`pip install pcbasic`, used to tokenize the programs and for the briefing font) and NASM to rebuild `asm/ckpit.asm` (`nasm -f bin asm/ckpit.asm -o build/ckpit.bin`, then `tools/mkckpit.py assets build/ckpit.bin`; add `--preview` for GIFs of each site). After changing the title art, rebuild the rolling ground with `tools/mkrollmoon.py assets` (add a GIF name for a preview). After changing the lander sprites or the briefing text, run `tools/mkbrief.py assets assets`. Put your own `GWBASIC.EXE` in `dos/`, then run `tools/mkdisk.sh`. The folder and the image land in `disks/`. With the Laser XT's `SPEED.COM` in `dos/` too, it goes on the disk with `LASERCHK.COM`, and MAKEBOOT then switches a Laser XT to fast mode at boot. Other PCs skip that, since SPEED writes to a port that is the hard disk controller on AT-class machines. After changing `asm/unpack.asm`, rebuild it with NASM and wrap it as `assets/UNPACK.BIN` (`tools/lz.py` has `bsave`).

## Conventions
- Graphics: `SCREEN 1`, palette cyan / red / grey (`OUT &H3D8,&HE : OUT &H3D9,0`). `GOTV.BAT` sets the variable `MOONTV`, and both programs then set `BW = 0` (it is 4 otherwise): color burst on, palette cyan / magenta / white (`OUT &H3D8,&HA : OUT &H3D9,32`). Use `BW` in any new `OUT &H3D8`: `&HA + BW` for display on, `2 + BW` for display off.
- Source files are ASCII with CRLF line endings (enforced by `.gitattributes`).
- GW-BASIC lines must stay under 255 characters. A longer line silently cuts off the rest of the program when it's tokenized, so `mkdisk.sh` refuses to build if one appears.
- The disk carries tokenized programs without their comments: they load about 3x faster on an 8088 than plain text.
- The big files (the list is `PACKED` in `tools/gamefiles.py`) are packed on the disk under their own names, and the repo keeps them unpacked. The programs expect them packed, so run the game from a folder that `gamefiles.py` made, not from `assets/`. To unpack, a program `BLOAD`s the file into a 16K scratch block from DOS and `UNPACK.BIN` writes it where it belongs: the screen, the site store or the cockpit scenery (MOON line 8700, LANDER line 8750). The scratch block is handed back before `CHAIN`.
- The landing is a separate program, started from the menu with `CHAIN`. `COMMON` passes `SK%` (skip the intro on return), `LS%` (landing site chosen, for the future surface mission) and the gamepad settings. LANDER creates them at its start too, so they exist even when it is run on its own.
- Create every simple variable before any `BLOAD ... VARPTR`, so arrays don't move under a load. This matters even more for `CKPIT.BIN`: it lives in an array, and if a new variable appears later the array moves and `CALL` jumps into the wrong place.
- Before `CHAIN`, LANDER erases its arrays (newest first). Otherwise `CHAIN` drops each non-COMMON variable one at a time, shifting every array each time, which took minutes on an XT.
- GW-BASIC looks variables up in the order they were created, so the ones a tight loop uses are created first (line 55 for the cockpit replay).
- Two 64K blocks are asked from DOS (`CKPIT.BIN` mode 0) and handed back before `CHAIN` (mode 3): one for the cockpit scenery, one holding the site and its two danger screens with their maps (slots at 0000h, 4000h, 8000h; maps at C000h + slot x 500h; RLE screens land at D000h). The site's screens load once; a lander after a crash starts from memory, and the side flips are instant.
- Danger screens and the cutscene are RLE-packed (`FEh n v` = n copies of v). Dithered ground packs to about 3K a screen.
- GW-BASIC's `PUT` and `GET` take only a whole array, never `A(n)`, so sprites stored together in one array are copied out with `CKPIT.BIN` mode 8 before drawing.
- Every line that can be fallen into needs a `GOTO` before the next block (line 1096): new subroutines dropped in after a block run by accident otherwise. If DOS has no 64K to spare, the score still shows on the cockpit panel, just without the replay.
- The flight recorder keeps 25 samples (every HUD update, 0.4 s) of altitude, position, speeds and throttle for the replay.
- Time things with `TIMER`, never `FOR` delay loops: the real XT is far slower than emulators.
- Every BASIC statement costs real time at 4.77 MHz (an extra line checked each frame is noticeable). Per-frame work stays minimal; ambient effects run on a one-second tick.
- Moving things are drawn so they never smear the scene: the lander saves and restores the area under it with `GET`/`PUT`; dust is `PUT ... XOR` (drawing twice restores the ground); the module overhead and the shadow keep a copy of what they cover.
- Load screens with the display switched off (`OUT &H3D8,&H6`) and turn it back on when drawn.
- Anything that takes more than a moment shows LOADING... first, and the keyboard is emptied after it (`IF INKEY$ <> "" THEN` the same line), so keys pressed during the load don't act.
- MOON asks DOS for one 64K block for the rolling ground (`ROLL.BIN` mode 0) and gives it back before `CHAIN` and on exit (mode 3), so LANDER still gets its two blocks. Without the memory the title Moon just stands still.
- `TIMER` counts seconds since midnight (up to 86400). Check a `TIMER` difference is small before multiplying it into an integer variable, or it overflows.
- Feed background music with small `PLAY` chunks; a full queue makes `PLAY` block.

MS-DOS, GW-BASIC and SPEED.COM are not included.


## Desktop development workspace

Open `Moon-Mission.code-workspace` in VS Code. Run `tools/desktop-play.sh` for CGA or `tools/desktop-play.sh tandy` for Tandy emulation; matching tasks are available in VS Code. DOSBox Staging is supplied by the desktop Flatpak. The Steam library entry is **Moon Mission (GW-BASIC)** and currently selects Tandy emulation.

The launcher stages editable sources and art into an ignored `build/desktop/moon` directory, mounted as A:. Scores remain there between launches. It requires `dos/GWBASIC.EXE`; this desktop uses the existing `BASIC.EXE` from `superterran/tandy1000ex`, `img/Tandy System Disk 1 - DOS 2.1.img`, locally renamed to match the original game scripts. No runtime is committed here.

The baseline floppy build uses PC-BASIC 2.0.8 for tokenization (`build/venv`). Run `PATH="$PWD/build/venv/bin:$PATH" bash tools/mkdisk.sh`.

The two-disk version (v1.0.0) has been played on a real Laser XT and a Tandy 1000 (two drives, one drive, the gamepad). The one-disk version (v1.1.0) has been tested in DOSBox and played on a real DOS PC; its run on the Laser XT is still to come. DOSBox emulation is an initial check, not proof of hardware compatibility.

## Automated compatibility checks and releases

Pull requests and pushes to main run `.github/workflows/compatibility.yml`. The matrix exercises DOSBox's CGA, Tandy and PCjr machine profiles at 300 cycles, plus CGA at 1200 cycles to catch timing assumptions. **CGA is a Laser XT proxy**, not an emulation of its exact motherboard, BIOS or speed utility. The DOS fixture is the existing Tandy system disk in `superterran/tandy1000ex`, pinned by Git revision and SHA-256. Emulator gameplay jobs use generic GW-BASIC 3.22 from a separately checksum-pinned archive fixture; `prepare-runtime.py --basic tandy` retains the original Tandy interpreter for OEM comparisons. The Tandy OEM interpreter produced unusable joystick calibration readings in the classic DOSBox profiles, so native-input tests identify the generic runtime explicitly. These checks do not cover every OEM/version.

Each job builds the floppy image, checks the 8086 cockpit, rolling-moonscape and unpack assembly against the committed BLOAD payloads, and extracts the built image into an isolated floppy-directory mount for keyboard input plus screenshot/OCR assertions for title, mission menu, the mission briefing (two pages, then Esc skips the third), orbit, descent, unpowered crash, retry, return to orbit/menu and exit. Screenshots, OCR text, emulator logs and a JSON list of reached checkpoints are uploaded even after failure. OCR timeouts fail the job; merely starting DOSBox does not pass it. To run a profile locally:

```sh
docker build --network=host -t moon-ci -f tools/ci/Dockerfile .
docker run --init --rm -v "$PWD:/workspace" moon-ci bash -euc '
  python3 tools/ci/prepare-runtime.py
  bash tools/mkdisk.sh
  xvfb-run -a -s "-screen 0 1024x768x24" python3 tools/ci/emulator-test.py --machine tandy --cycles 300
'
```

The emulated journey is a functional smoke test of the image contents. It does not boot DOS or validate a BIOS floppy controller. Direct image mounts in the classic Ubuntu DOSBox runner truncated mission reads in testing; a directory mount of the exact extracted files avoids that emulator path. Real disk-image boot/read tests remain separate. Successful soft landing/cockpit replay, all three terrain routes, high-score persistence, PCjr/Tandy memory limits, exact palettes and audio quality still need dedicated tests and real-hardware sign-off.

Ryan (`LesCubistes`) triggers **Ryan prepares a release** manually in Actions and supplies a version such as `v1.0.0`. The workflow reruns the whole matrix, then creates a **draft** release for him to review and publish. There is no automatic release on pushes or tags. `tools/ci/package-release.py` builds `Moon-Mission-game.zip`: the player's guide (`tools/ci/README.TXT`), the 360K data image `MOON.IMG` (with `GO.BAT`, `GOTV.BAT`, `MAKEDISK.BAT`, `MAKEBOOT.BAT` and the guide; it keeps the first directory entries and 80K free for `SYS`), the same files in the `MOON` folder, the BASIC sources and this README. DOS, the BASIC interpreter, SPEED.COM and LASERCHK.COM are left out. The data image does not boot by itself until MAKEBOOT is run.

GW-BASIC is interpreted: tokenization and disk packaging are sufficient for the current distribution. `asm/ckpit.asm` is already compiled 8086 code and can be rebuilt with NASM. A conversion to an EXE/COM compiler would need its own compatibility work around `CHAIN`/`COMMON`, floating-point physics, graphics and the `VARPTR`/`CALL` interface; it is not a prerequisite for releasing this version.

## DualSense through Steam Input

The desktop shortcut has a saved DualSense keyboard layout. `config/steam/dualsense.vdf` preserves the native layout for review/sharing; `tools/setup-steam-input.py --appid YOUR_SHORTCUT_ID` applies it to a connected DualSense using the local Steam CEF endpoint (`127.0.0.1:8080`). That endpoint must already be enabled; the script does not expose it or change global controller settings. It backs up the previous configuration under ignored `build/steam-input`, saves the native Steam configuration and verifies each binding by reading it back. Other installations need to install/import the layout once; this does not silently install a global default on other people's Steam accounts.

| Control | Mapping |
| --- | --- |
| Left stick left/right | 4/6, lateral thrust |
| Left stick up/down | 8/5, increase/decrease main throttle |
| D-pad | Arrow keys for menus and orbit |
| Cross | Enter, confirm/descent/next lander |
| Circle / Options | Escape, return/back |
| Square | Space, engine off |
| Triangle | 2, downward thruster |
| R2 / R1 | 8, increase main throttle |
| L2 / L1 | 5, decrease main throttle |
| Create | Enter |

Mappings send plain number keys, so NumLock is not required. This is a digital keyboard layout, not proportional analog control or a new DOS joystick driver. Binding readback is automated; physical controller response and flight feel still need a play check. Fine diagonal thrusters remain available on the original keyboard.


## Native Gravis / standard gameport controls

Press **J** at the mission menu for opt-in three-point calibration: release the direction pad, then hold up-left, then down-right, pressing Enter at each prompt. The last question is **Hold A to burn? (Y/N)**. With Y, the engine fires only while A is held, at a power you set with up/down on the D-pad (or 8/5 on the keyboard); it starts at 60% and THR shows the setting. With N, each A press adds 10% like the keyboard. The bottom-left corner of the title shows PAD OFF, PAD ON or PAD HOLD. Calibration is kept through mission/menu CHAIN calls for this session. Press **K** for keyboard-only controls. The keyboard is always available; gameport polling is skipped while disabled and capped at roughly 7 reads/second while enabled. All joystick scalars are created before the existing VARPTR/BLOAD operations.

| Control | Menus/orbit | Flight |
| --- | --- | --- |
| D-pad | Navigate/select site | Existing keypad directions; up/down adjust main throttle (hold mode: set the burn power) |
| Red A | Confirm/descent/next | Increase main throttle (hold mode: burn while held) |
| Blue B | Back | Decrease main throttle |
| Yellow C | Space | Engine off |
| Green D | Back | Return to orbit |

Use the Gravis standard four-button mode to expose C/D as joystick B's buttons. A two-button port still permits A/B and directions; use the keyboard for the extra actions. GrIP-only modes are outside this implementation. High-score initials still use the keyboard. Calibration rejection displays the raw readings to help diagnose unsupported ports/runtimes. A DA-15 connector alone does not verify that the Laser XT's interface supports standard PC gameport input.

The test-only SDL shim drives DOSBox's emulated gameport without creating host input devices. Generic GW-BASIC 3.22 calibration (answering N to Hold A to burn), native confirmation, descent, retry and back navigation have been exercised in CGA emulation; physical Gravis/Tandy/Laser hardware verification remains required. This does not resolve the separately reported 256 KB freeze.

## Shared development library

`tools/install-shared-library.py --library /path/to/shared-games/moon-mission --runtime /path/to/GWBASIC.EXE --appid LOCAL_STEAM_SHORTCUT_ID` installs the portable shared launcher and can update an existing local Steam shortcut. The desktop instance is at `/mnt/fast/shared-games/moon-mission`. Omit `--appid` to install only the files and add `desktop-play.sh` through Steam's non-Steam-game UI. Steam IDs and controller bindings remain local. **An install from before the one-disk change must run this again:** the old launcher stages two folders and can't run the packed files.

Each launch fetches **Ryan's main branch** into a separate per-machine Git cache, checksums a complete version in the Syncthing share, then stages it into local emulator state. It does not reset, merge or modify the IDE checkout. An unavailable update falls back to the last complete installed version; this is not a claim that every new development commit is already tested. Scores are retained in the shared game's `saves/` directory across updates. Close the game before playing the same save on another machine so normal Syncthing conflict handling can finish. Only one local session can run at a time.

Requirements are Python 3.12+, Git, DOSBox Staging Flatpak (or native DOSBox), and the user's own compatible BASIC runtime. `current.json` identifies the exact upstream commit. Artwork is copied from upstream `artwork/` and applied on launch when the local Steam CEF endpoint is available; otherwise artwork refresh is deferred and play continues. The existing per-title Steam artwork sync handles cross-machine IDs. This developer channel is separate from Ryan's manually reviewed release packages.
