#!/usr/bin/env python3
"""Copy a GW-BASIC program without its comment text, for the floppies (the sources keep every REM).
A line that is only a REM stays as  "n REM"  (GOTO and GOSUB may land on it); a ": REM ..." at the end of a
line goes. Text inside quotes is never touched. usage: tools/stripbas.py IN.BAS OUT.BAS"""
import sys
def strip(line):
    num, _, body = line.partition(' ')
    if body.lstrip().startswith('REM') or body.lstrip().startswith("'"): return num + ' REM'
    q = False
    for i, ch in enumerate(body):
        if ch == '"': q = not q
        elif not q and body.startswith(': REM', i): return num + ' ' + body[:i].rstrip()
        elif not q and body.startswith("'", i): return num + ' ' + body[:i].rstrip(': ')
    return line
src = open(sys.argv[1], newline='').read().replace('\r', '').split('\n')
out = [strip(l) for l in src if l.strip()]
open(sys.argv[2], 'w', newline='').write('\r\n'.join(out) + '\r\n')
