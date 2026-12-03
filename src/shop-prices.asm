; Include with LoROM mapping on the verified USA cartridge.
; The VM compares gold with opcode $17 and debits gold with opcode $18.
; Dialogue opcode $01 uses a separate, literal shop quote in bank $05.
macro shop_price(address, failureText, old, price)
    assert read3(<address>) == (<failureText><<8)|$01
    assert read1(<address>+3) == $17
    assert read2(<address>+4) == <old>
    assert read1(<address>+8) == $18
    assert read2(<address>+9) == <old>
    org <address>+4
    dw <price>
    org <address>+9
    dw <price>
endmacro

; Broad Sword, Chain Mail, Banded Armor, Large Shield, Banded Shield.
%shop_price($17E1B7, $E353, 8000, 5500)
%shop_price($17E23D, $E353, 1500, 1200)
%shop_price($17E271, $E353, 12000, 8000)
%shop_price($17E2F7, $E353, 6000, 4000)
%shop_price($17E32B, $E353, 10000, 7000)

; Brocia's Secret Medicine, Mirror of Illusion, Amulet.
%shop_price($17E460, $E55C, 1000, 750)
%shop_price($17E4BA, $E55C, 500, 350)
%shop_price($17E4F6, $E55C, 1000, 600)

; The dialogue uses $35-$3E for 1-9 and 0, and $42 for a comma.
; When the replacement is shorter, blank cells after the sentence preserve
; the existing message boundaries and layout.
org $05B7F1
assert read4($05B7F1) == $3E3E423C
db $39,$42,$39,$3E,$3E                         ; 5,500

org $05B86E
assert read4($05B86E) == $3E394235
db $35,$42,$36,$3E,$3E                         ; 1,200

org $05B898
assert read4($05B898) == $3E423635
assert read4($05B89C) == $21003E3E
db $3C,$42,$3E,$3E,$3E,$00,$21,$29,$26,$1E,$41,$00 ; 8,000 gold.

org $05B8ED
assert read4($05B8ED) == $3E3E423A
db $38,$42,$3E,$3E,$3E                         ; 4,000

org $05B918
assert read4($05B918) == $3E423E35
assert read4($05B91C) == $21003E3E
db $3B,$42,$3E,$3E,$3E,$00,$21,$29,$26,$1E,$41,$00 ; 7,000 gold.

org $05BBBD
assert read4($05BBBD) == $3E3E4235
assert read4($05BBC1) == $2921003E
db $3B,$39,$3E,$00,$21,$29,$26,$1E,$41,$00,$00 ; 750 gold.

org $05BBF0
assert read3($05BBF0) == $3E3E39
db $37,$39,$3E                                 ; 350

org $05BC14
assert read4($05BC14) == $3E3E4235
assert read4($05BC18) == $2921003E
db $3A,$3E,$3E,$00,$21,$29,$26,$1E,$41,$00,$00 ; 600 gold.
