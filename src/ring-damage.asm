lorom

; Stop the old Protection short circuit. The regular contact geometry remains.
org $179326
assert read4($179326) == $C912CCAD
nop #13
assert pc() <= $179333

; Use native base defense for every ring. Scale the resulting damage after the floor.
org $179463
assert read4($179463) == $C912CCAD
jmp $9489

org $1794B2
assert read3($1794B2) == $083C8D
assert read3($1794B5) == $1294AD
jsl Incoming
nop #2

; Remove the pre-defense Power bonus. This is the sword path after the item's
; separate entry test. The ring now only scales damage that passed defense.
org $1796F9
assert read4($1796F9) == $C912CCAD
bra BaseSwordDamage
org $17970E
BaseSwordDamage:

org $179728
assert read3($179728) == $083C8D
assert read3($17972B) == $001EA0
jsl Outgoing
nop #2

org $208000
; At both hooks A is 8 bit and X/Y are 16 bit. DBR and DP are native values.
; Save the hidden high accumulator byte before widening A for the lookup.
Incoming:
    phx
    xba
    pha
    xba
    pha
    lda $1296
    beq .unchanged
    lda $12CC
    cmp #$02
    beq .shield
    cmp #$05
    beq .protection
.unchanged
    pla
    bra .store
.shield
    pla
    rep #$20
    and #$00FF
    tax
    sep #$20
    lda.l ShieldDamage,x
    bra .store
.protection
    pla
    rep #$20
    and #$00FF
    tax
    sep #$20
    lda.l ProtectionDamage,x
.store
    sta $083C
    pla
    xba
    plx
    lda $1294
    rtl

Outgoing:
    phx
    xba
    pha
    xba
    pha
    lda $1FE8
    bne .unchanged
    lda $1296
    beq .unchanged
    lda $12CC
    cmp #$01
    bne .unchanged
    pla
    rep #$20
    and #$00FF
    tax
    sep #$20
    lda.l PowerDamage,x
    bra .store
.unchanged
    pla
.store
    sta $083C
    pla
    xba
    plx
    ldy #$001E
    rtl

ShieldDamage:
!i = 0
while !i < 256
    db ((7*!i+9)/10)
    !i #= !i+1
endwhile
ProtectionDamage:
!i = 0
while !i < 256
    db ((!i+3)/4)
    !i #= !i+1
endwhile
PowerDamage:
    db $00
!i = 1
while !i < 256
    if !i < 3
        db (!i+1)
    elseif ((27*!i)/20) > 255
        db $FF
    else
        db ((27*!i)/20)
    endif
    !i #= !i+1
endwhile
