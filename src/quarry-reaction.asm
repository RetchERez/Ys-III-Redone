lorom

; Preserve the native per-target cooldown for all other object roles.
org $179733
assert read4($179733) == $1A9110A9
jsl StartQuarryReaction

org $0D8038
assert read4($0D8038) == $B1000DA0
assert read1($0D803C) == $1A
jml QuarryEnemyDispatch
nop

org $208F00
assert read4($208F00) == 0
StartQuarryReaction:
    ldy #$000D
    lda ($1A),y
    cmp #$08
    beq .checkPending
    cmp #$09
    bne .start
.checkPending
    ldy #$001F
    lda ($1A),y
    bne .return
.start
    ldy #$001F
    lda #$10
    sta ($1A),y
.return
    rtl

; Only suspend the sample quarry roles during the leading six cooldown ticks.
; The native collision, flash and rendering code still runs for the object.
QuarryEnemyDispatch:
    ldy #$000D
    lda ($1A),y
    cmp #$08
    beq .inspectTimer
    cmp #$09
    bne .resume
.inspectTimer
    ldy #$001F
    lda ($1A),y
    cmp #$0B
    bcc .native
    cmp #$11
    bcs .native
    ldy #$0000
    rep #$20
    lda ($1A),y
    sec
    sbc $12D8
    cmp #$0100
    sep #$20
    bcs .native
    jml $0D81CD
.native
    ldy #$000D
    lda ($1A),y
.resume
    jml $0D803D

assert pc() <= $209000
