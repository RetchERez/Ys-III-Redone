; Keep the frame phase in bits 6 and 7 and the RP fraction in bits 0 to 5.
; This preserves title animation cadence and decouples Time from the RP drain.
org $0080DF
assert read3($0080DF) == $1003EE
assert read3($0080E2) == $1004EE
jsl AdvanceRingPhase
nop #2

org $008AD0
assert read1($008AD0) == $03
db $C0

; The native Time flag gates object updates. The contact routine runs separately.
org $00D66A
assert read4($00D66A) == $0DD00129
cmp #$C0
bcs TimeSuspend
org $00D67B
TimeSuspend:

; $1003 carries unpaid fractions of one ring point in sixtieths.
; The original gameplay caller gates entry during pause and scripted scenes.
org $17D544
assert read4($17D544) == $F01296AD
RingTick:
    lda $1296
    beq .return
    lda $12CC
    beq .return
    cmp #$06
    bcs .return
    cmp #$04
    beq .healing
    cmp #$01
    beq .power
    cmp #$02
    beq .shield
    cmp #$03
    beq .time
    lda #$08
    bra .tick
.power
    lda #$03
    bra .tick
.shield
    lda #$02
    bra .tick
.time
    lda #$04
.tick
    jsr .addFraction
    cmp #$3C
    bcc .save
    sbc #$3C
    jsr .storeFraction
    dec $1296
    lda $12D2
    ora #$02
    sta $12D2
    rtl
.healing
    lda $1296
    cmp #$02
    bcc .return
    lda $1294
    beq .return
    cmp $1295
    bcs .return
    ; The upper five bits of $1025 count eligible Healing ticks.
    ; The lower three bits are reserved for the selected ring ID.
    lda $1025
    clc
    adc #$08
    cmp #$F0
    bcc .saveHealing
    and #$07
    sta $1025
    inc $1294
    dec $1296
    dec $1296
    lda $12D2
    ora #$03
    sta $12D2
    rtl
.saveHealing
    sta $1025
    rtl
.save
    jsr .storeFraction
.return
    rtl

.addFraction
    pha
    lda $1003
    and #$3F
    clc
    adc $01,s
    sta $01,s
    pla
    rts

.storeFraction
    pha
    lda $1003
    and #$C0
    ora $01,s
    sta $1003
    pla
    rts

assert pc() <= $17D5E9
fillbyte $EA
fill $17D5E9-pc()

; Advance the original modulo-four frame clock in the top bits.
org $208400
AdvanceRingPhase:
    php
    cld
    lda $1003
    clc
    adc #$40
    sta $1003
    plp
    inc $1004
    rtl
