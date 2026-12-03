lorom

!RingState = $1025
!SelectionMask = $07
!HealingMask = $F8
!ActiveRing = $12CC
!RingPoints = $1296
!FirstRingFlag = $12AF
!HudDirty = $12D2

; Mode 0 only, following the native pause, transition, and player dispatch.
org $008F48
assert read4($008F48) == $00D86E22
jsl RingShortcuts

; Deactivate on the gameplay tick on which the existing drain empties RP.
org $008FC3
assert read4($008FC3) == $17D54422
jsl DepleteRing

; Import an explicit change to the native equipment menu's ring.
org $00E133
assert read3($00E133) == $08FEAD
assert read3($00E136) == $12CC8D
jsl CommitEquipmentRing
nop #2

; Start each new game and SRAM load with uninitialized, volatile selection.
org $17BE0E
assert read3($17BE0E) == $8D03A9
assert read2($17BE11) == $1FDE
jsl ResetNewRingSelection
nop

org $17B723
assert read3($17B723) == $1FD7AD
assert read3($17B726) == $1FD68D
jsl ResetLoadedRingSelection
nop #2

; Native HUD ring row starts at $3F54. Render "RP 000 0/0", with the
; selected and active ring IDs after the RP total.
org $00CF6F
assert read2($00CF6F) == $59A9
lda #$54

org $00CF79
assert read4($00CF79) == $1A9103A9
jsl ExtendRingHud
org $00CF7E
assert read3($00CF7E) == $0000A2
assert read3($00CF95) == $10158C
assert read3($00CF98) == $12D2AD
jsl DrawRingHudDigits
fillbyte $EA
fill $00CF98-pc()

org $208A00
assert read4($208A00) == 0
RingShortcuts:
    php
    rep #$20
    pha
    sep #$20
    phx
    phy
    cld
    lda $1FD3
    ora $1FD4
    ora $1FE5
    ora $1021
    ora $0E84
    ora $13AC
    ora $1A88
    ora $1258
    beq .health
    jmp .done
.health
    lda $1294
    bne .hasHealth
    jmp .done
.hasHealth

    lda #$00
    xba
    ; An old save may have a stale native ring at zero RP.
    lda !ActiveRing
    beq .selection
    jsr IsAcquired
    bcc .deactivate
    lda !RingPoints
    bne .selection
.deactivate
    stz !ActiveRing
    jsr RefreshPalette

.selection
    lda !RingState
    and #!SelectionMask
    jsr IsAcquired
    bcs .input
    lda !ActiveRing
    jsr IsAcquired
    bcs .remember
    ldx #$0000
    jsr NextAcquired
.remember
    jsr UpdateSelection

.input
    ; Engine repeat policy varies, so compute a raw controller-1 rising edge.
    lda $1261
    eor #$FF
    and $1259
    and $1269
    and #$70
    beq .done
    pha
    and #$30
    cmp #$10
    beq .next
    cmp #$20
    bne .toggle
    lda !RingState
    and #!SelectionMask
    tax
    jsr PreviousAcquired
    bra .set
.next
    lda !RingState
    and #!SelectionMask
    tax
    jsr NextAcquired
.set
    jsr UpdateSelection
.toggle
    pla
    bit #$40
    beq .done
    lda !ActiveRing
    bne .off
    lda !RingPoints
    beq .done
    lda !RingState
    and #!SelectionMask
    beq .done
    sta !ActiveRing
    bra .changed
.off
    stz !ActiveRing
.changed
    jsr RefreshPalette
.done
    ply
    plx
    rep #$20
    pla
    plp
    jml $00D86E

; A (high byte zero) is the ring ID. Carry indicates an acquired ring.
IsAcquired:
    cmp #$01
    bcc .no
    cmp #$06
    bcs .no
    tax
    lda !FirstRingFlag-1,x
    beq .no
    txa
    sec
    rts
.no
    clc
    rts

NextAcquired:
    ldy #$0005
.next
    inx
    cpx #$0006
    bcc .test
    ldx #$0001
.test
    lda !FirstRingFlag-1,x
    bne RingFound
    dey
    bne .next
    lda #$00
    rts

PreviousAcquired:
    ldy #$0005
.previous
    dex
    cpx #$0001
    bpl .test
    ldx #$0005
.test
    lda !FirstRingFlag-1,x
    bne RingFound
    dey
    bne .previous
    lda #$00
    rts

RingFound:
    txa
    rts

UpdateSelection:
    pha
    lda !RingState
    and #!SelectionMask
    cmp $01,s
    beq .return
    lda !RingState
    and #!HealingMask
    ora $01,s
    sta !RingState
    lda !HudDirty
    ora #$02
    sta !HudDirty
.return
    pla
    rts

DepleteRing:
    jsl $17D544
    lda !RingPoints
    bne .return
    lda !ActiveRing
    beq .return
    stz !ActiveRing
    phx
    phy
    jsr RefreshPalette
    ply
    plx
.return
    rtl

; These are the same palette inputs and DMA buffer as native $00:EAB8/$00:CD34.
; Update the live palette as well as both backing copies used by the fade logic.
RefreshPalette:
    lda #$00
    xba
    lda !ActiveRing
    asl
    asl
    asl
    asl
    asl
    tax
    ldy #$0000
.color
    lda.l $00EAF1,x
    sta $16D3,y
    sta $14D3,y
    iny
    inx
    cpy #$0020
    bne .color
    lda $12C9
    cmp #$05
    bne .queue
    ldx #$0000
.weapon
    lda.l $00EBB1,x
    sta $16EB,x
    sta $14EB,x
    inx
    cpx #$0006
    bne .weapon
.queue
    stz $420C
    stz $4320
    lda #$22
    sta $4321
    ldx #$13D3
    stx $4322
    stz $4324
    ldx #$0200
    stx $4325
    stz $13CF
    stz $13D2
    lda #$04
    sta $13D0
    lda !HudDirty
    ora #$02
    sta !HudDirty
    rts

CommitEquipmentRing:
    lda $08FE
    cmp !ActiveRing
    beq .return
    cmp #$00
    beq .active
    jsr UpdateSelection
    lda !RingPoints
    beq .active
    lda !RingState
    and #!SelectionMask
.active
    sta !ActiveRing
    lda !HudDirty
    ora #$02
    sta !HudDirty
.return
    rtl

ResetNewRingSelection:
    jsr ResetRingState
    lda #$03
    sta $1FDE
    rtl

ResetLoadedRingSelection:
    jsr ResetRingState
    lda $1FD7
    sta $1FD6
    rtl

ResetRingState:
    stz !RingState
    lda $1003
    and #$C0
    sta $1003
    rts

ExtendRingHud:
    lda #$0A
    sta ($1A),y
    iny
    lda #$13
    sta ($1A),y
    iny
    lda #$20
    sta ($1A),y
    iny
    lda #$0E
    sta ($1A),y
    iny
    lda #$20
    sta ($1A),y
    iny
    sta ($1A),y
    iny
    lda #$34
    sta ($1A),y
    rtl

DrawRingHudDigits:
    ldx #$0000
.digits
    lda $1007,x
    inc
    sta ($1A),y
    iny
    lda $1008,x
    sta ($1A),y
    iny
    inx
    inx
    cpx #$0006
    bne .digits
    lda #$20
    sta ($1A),y
    iny
    lda #$34
    sta ($1A),y
    iny
    lda !RingState
    and #!SelectionMask
    inc
    sta ($1A),y
    iny
    lda #$20
    sta ($1A),y
    iny
    lda #$10
    sta ($1A),y
    iny
    lda #$20
    sta ($1A),y
    iny
    lda !ActiveRing
    inc
    sta ($1A),y
    iny
    lda #$20
    sta ($1A),y
    iny
    sty $1015
    rtl

assert pc() <= $208D00
