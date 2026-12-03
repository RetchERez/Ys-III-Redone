lorom

; Native EX Garland victory commits the persisted encounter-clear flag here.
; An existing clear skips recovery, even if a script invokes this routine again.
org $17D401
assert read3($17D401) == $8D01A9
assert read2($17D404) == $0E79
jsl RestoreAfterExGarland
nop

org $208D00
assert read4($208D00) == 0
RestoreAfterExGarland:
    lda $0E79
    bne .commit
    lda $1294
    beq .commit
    lda $1295
    sta $1294
    lda $12D2
    ora #$01
    sta $12D2
.commit
    lda #$01
    sta $0E79
    rtl
