; The USA cartridge accesses its 8 KiB of SRAM through $70:8000-$70:9FFF.
; A 2 MiB LoROM instead exposes that SRAM at $70:0000-$70:1FFF.
; Move the bus addresses while preserving every on-disk SRAM offset.
org $17B46D
assert read2($17B46D) == $7080
db $00

!address = $17B486
!index = 0
while !index < 16
    org !address
    assert read2(!address) == $7080+(!index*2)
    db (!index*2)
    !address #= !address+4
    !index #= !index+1
endwhile

!address = $17B4CE
!index = 1
while !index < 16
    org !address
    assert read2(!address) == $7080+(!index*2)
    db (!index*2)
    !address #= !address+4
    !index #= !index+1
endwhile

org $17B511
assert read2($17B511) == $7080
db $00

!address = $17B521
!index = 1
while !index < 16
    org !address
    assert read2(!address) == $7080+(!index*2)
    db (!index*2)
    !address #= !address+7
    !index #= !index+1
endwhile

org $17B763
!index = 1
while !index < 16
    assert read2(pc()) == $8000+(!index*$0200)
    dw (!index*$0200)
    !index #= !index+1
endwhile
