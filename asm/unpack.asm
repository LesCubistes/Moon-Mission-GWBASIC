; UNPACK.BIN - unpacks a file packed by tools/lz.py (a byte-oriented LZ, like LZ4), for every program on the disks.
; Called from GW-BASIC as  CALL UA!(UQ(0))  with UA! = VARPTR(UZ(0)) and DEF SEG = BASIC's segment.
;   UQ(0) = 0 : ask DOS for UQ(2) paragraphs; the segment comes back in UQ(1) (0 if there isn't enough)
;   UQ(0) = 2 : give segment UQ(1) back to DOS
;   UQ(0) = 1 : unpack the stream at offset 0 of segment UQ(1) into offset 0 of segment UQ(2)
; The usual way: ask for a 64K scratch segment, BLOAD the packed file into it at 0, unpack it into the segment
; the program keeps, give the scratch back.
; The stream: sequences of a token (high 4 bits literals, low 4 bits match length - 4; 15 goes on in extra bytes,
; each added, 255 meaning another follows), the literals, then the match distance (a word; 0 ends the stream).
bits 16
cpu 8086
org 0

entry:
        push bp
        mov bp, sp
        mov bx, [bp+6]
        mov ax, [bx]
        cmp ax, 1
        je unpack
        cmp ax, 2
        je free
        mov ah, 48h                     ; 0: allocate UQ(2) paragraphs
        push bx
        mov bx, [bx+4]
        int 21h
        pop bx
        jnc .ok
        xor ax, ax
.ok:    mov [bx+2], ax
        jmp out
free:   push es
        mov ax, [bx+2]
        mov es, ax
        mov ah, 49h
        int 21h
        pop es
        jmp out
unpack: push es
        push ds
        push si
        push di
        cld
        mov ax, [bx+4]
        mov es, ax                      ; destination
        mov ax, [bx+2]
        mov ds, ax                      ; source
        xor si, si
        xor di, di
        xor ah, ah
seq:    lodsb
        mov dl, al                      ; keep the token
        mov cl, 4
        shr al, cl
        xor ch, ch
        mov cl, al                      ; literals
        cmp cl, 15
        jne .lit
.more:  lodsb
        add cx, ax
        cmp al, 255
        je .more
.lit:   rep movsb
        lodsw
        or ax, ax
        jz fin
        mov bx, ax                      ; the distance back
        xor ah, ah
        mov cl, dl
        and cl, 15
        cmp cl, 15
        jne .len
.more2: lodsb
        add cx, ax
        cmp al, 255
        je .more2
.len:   add cx, 4
        push si
        push ds
        mov si, di
        sub si, bx
        push es
        pop ds
        rep movsb                       ; byte by byte, so a copy may overlap itself
        pop ds
        pop si
        jmp seq
fin:    pop di
        pop si
        pop ds
        pop es
out:    pop bp
        retf 2
