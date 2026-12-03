lorom

; Room $69's serpent head and thirteen contact-only body sections.
org $119B19
assert read3($119B19) == $3241FF
assert read1($119B1E) == $22
db $C6, $3E, $1A

!gilanSegment = $119B21
while !gilanSegment <= $119BE1
    org !gilanSegment+$09
    assert read1(!gilanSegment+$09) == $41
    assert read1(!gilanSegment+$0A) == $00
    assert read1(!gilanSegment+$0D) == $23
    db $26
    !gilanSegment #= !gilanSegment+$10
endwhile

; This path interpreter is only called by role $22. Preserve its movement
; steps and dives while tightening ordinary tracking and the upper turn.
org $17828F
assert read4($17828E) == $3222C0A9
db $80

org $1782EC
assert read4($1782EB) == $07B020C9
db $38

; Extend the exposed snout to its visible overhang in room $69.
; $179874 supplied its native box. The separate contact path is unchanged.
org $1796A7
assert read4($1796A7) == $0AAD20C2
assert read1($1796AB) == $08
jsl GilanSwordBox
nop

org $208E00
assert read4($208E00) == 0
GilanSwordBox:
    phy
    lda $101C
    cmp #$69
    bne .native
    lda $101D
    bne .native
    ldy #$000D
    lda ($1A),y
    cmp #$22
    bne .native
    ldy #$000F
    lda ($1A),y
    and #$40
    bne .left
    rep #$20
    lda $080A
    clc
    adc #$0008
    sta $080A
    bra .native
.left
    rep #$20
    lda $0808
    sec
    sbc #$0008
    bcs .write
    lda #$0000
.write
    sta $0808
.native
    ply
    rep #$20
    lda $080A
    rtl
assert pc() <= $208F00
