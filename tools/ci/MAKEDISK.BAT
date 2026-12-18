@ECHO OFF
REM MAKEDISK - make the Moon Mission floppy from this folder.
REM Usage: MAKEDISK drive:          a 360K 5.25" disk, for example  MAKEDISK B:
REM        MAKEDISK drive: /F:720   a 720K 3.5" disk
IF "%1"=="A:" GOTO DRIVEOK
IF "%1"=="a:" GOTO DRIVEOK
IF "%1"=="B:" GOTO DRIVEOK
IF "%1"=="b:" GOTO DRIVEOK
GOTO HELP
:DRIVEOK
IF NOT EXIST MOON.BAS GOTO NOTHERE
IF NOT EXIST LANDER.BAS GOTO NOTHERE
IF NOT EXIST GWBASIC.EXE GOTO NOBASIC
ECHO This formats the disk in %1 and ERASES everything on it.
ECHO For a 5.25" disk the Laser XT can read, use a blank double density
ECHO disk that was never formatted in a 360K drive.
PAUSE
IF "%2"=="" FORMAT %1 /F:360
IF NOT "%2"=="" FORMAT %1 %2
IF ERRORLEVEL 1 GOTO FAILED
ECHO Copying the game to %1 ...
COPY *.* %1 /V
IF NOT EXIST %1MOON.BAS GOTO FAILED
IF NOT EXIST %1LANDER.BAS GOTO FAILED
IF NOT EXIST %1GWBASIC.EXE GOTO FAILED
IF NOT EXIST %1UNPACK.BIN GOTO FAILED
IF NOT EXIST %1WRECK.PIC GOTO FAILED
ECHO.
ECHO Done. To play: put the disk in A:, type A: and then GO.
GOTO END
:NOTHERE
ECHO Run MAKEDISK from the folder that holds the Moon Mission files.
GOTO END
:NOBASIC
ECHO GWBASIC.EXE is not in this folder. Copy your own GWBASIC.EXE here first.
GOTO END
:FAILED
ECHO The disk was NOT made. Check the messages above and try another disk.
GOTO END
:HELP
ECHO Makes the Moon Mission floppy from the files in this folder.
ECHO.
ECHO    MAKEDISK B:          a 360K 5.25" disk in drive B:
ECHO    MAKEDISK A: /F:720   a 720K 3.5" disk in drive A:
ECHO.
ECHO The drive must be A: or B:. The disk is formatted first.
:END
