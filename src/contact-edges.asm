; The rectangle endpoints are exclusive here. The sword path keeps its own
; comparisons so this only removes damage from zero-area contact.
org $179405
assert read4($179405) == $CD080AAD
assert read3($179432) == $95094C

    lda $0800
    cmp $080A
    bcs RejectEdge
    lda $0808
    cmp $0802
    bcs RejectEdge
    lda $0804
    cmp $080E
    bcs RejectEdge
    lda $080C
    cmp $0806
    bcs RejectEdge
    bra AcceptContact
RejectEdge:
    jmp $9509
assert pc() <= $179435
fillbyte $EA
fill $179435-pc()

org $179435
AcceptContact:
