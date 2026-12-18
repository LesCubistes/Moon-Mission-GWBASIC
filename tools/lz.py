#!/usr/bin/env python3
"""Pack a file for UNPACK.BIN (asm/unpack.asm): a byte-oriented LZ (like LZ4), so the floppies hold more and the
XT reads fewer bytes (reading the disk is the slow part; unpacking in machine code is quick).

The stream is a list of sequences. Each starts with a token byte: the high 4 bits count literal bytes, the low 4
bits a match length minus 4. A count of 15 goes on in extra bytes (each added; 255 means another follows). Then
the literal bytes, then the match's distance back (a word). A distance of 0 ends the stream (no match).

usage: tools/lz.py IN OUT   (OUT is a BLOAD file: BLOAD it at offset 0 of a scratch segment, then UNPACK.BIN
unpacks it into its own segment). As a module: pack(data) -> bytes, unpack(bytes) -> data."""
import struct, sys
MINM = 4

def _count(out, n):
    while n >= 255: out.append(255); n -= 255
    out.append(n)

def pack(data):
    data = bytes(data); n = len(data); out = bytearray()
    heads = {}; prev = [-1] * n
    def insert(i):
        if i + MINM <= n:
            k = data[i:i + MINM]; prev[i] = heads.get(k, -1); heads[k] = i
    def best(i):
        if i + MINM > n: return 0, 0
        j = heads.get(data[i:i + MINM], -1); bl = 0; bd = 0; tries = 0
        while j >= 0 and i - j <= 65535 and tries < 256:
            l = MINM
            while i + l < n and data[j + l] == data[i + l] and l < 65000: l += 1
            if l > bl: bl, bd = l, i - j
            j = prev[j]; tries += 1
        return bl, bd
    i = 0; lit = 0
    while i < n:
        l, d = best(i)
        if l >= MINM:
            l2, _ = best(i + 1) if i + 1 < n else (0, 0)        # a lazy look: is a longer match one byte on?
            if l2 > l + 1: insert(i); i += 1; continue
            lits = data[lit:i]
            tok = (min(15, len(lits)) << 4) | min(15, l - MINM)
            out.append(tok)
            if len(lits) >= 15: _count(out, len(lits) - 15)
            out += lits; out += struct.pack('<H', d)
            if l - MINM >= 15: _count(out, l - MINM - 15)
            for k in range(i, i + l): insert(k)
            i += l; lit = i
        else:
            insert(i); i += 1
    lits = data[lit:]
    out.append(min(15, len(lits)) << 4)
    if len(lits) >= 15: _count(out, len(lits) - 15)
    out += lits; out += b'\0\0'
    return bytes(out)

def unpack(s):
    out = bytearray(); i = 0
    while True:
        tok = s[i]; i += 1; n = tok >> 4
        if n == 15:
            while True:
                b = s[i]; i += 1; n += b
                if b != 255: break
        out += s[i:i + n]; i += n
        d = s[i] | s[i + 1] << 8; i += 2
        if d == 0: return bytes(out)
        m = (tok & 15)
        if m == 15:
            while True:
                b = s[i]; i += 1; m += b
                if b != 255: break
        m += MINM; st = len(out) - d
        for k in range(m): out.append(out[st + k])

def bload_payload(path):
    d = open(path, 'rb').read()
    if d[:1] == b'\xfd':
        ln = struct.unpack_from('<H', d, 5)[0]; return d[7:7 + ln]
    return d

def bsave(path, data, seg=0):
    with open(path, 'wb') as f:
        f.write(bytes([0xFD]) + struct.pack('<HHH', seg, 0, len(data)) + data + b'\x1a')

if __name__ == '__main__':
    src = bload_payload(sys.argv[1]); p = pack(src)
    assert unpack(p) == src
    assert len(p) <= 32768, 'a packed file must fit the 32K scratch segment'
    bsave(sys.argv[2], p)
    print('%s: %d -> %d bytes' % (sys.argv[1], len(src), len(p)))
