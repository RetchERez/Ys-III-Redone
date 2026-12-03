# Timer static observations

Clean ROM identity is in the project README. These are static bytes, not execution traces.

- PC 0B9435 / LoROM 17:9435: E2 20 A9 14 8D FC 1A. Interpreted from this alignment: SEP #$20; LDA #$14; STA $1AFC. The supplied IPS changes the immediate to $28. Data bank register must be established dynamically.
- PC 0B9319 / LoROM 17:9319: C2 10 E2 20 AD FC 1A F0 04 CE FC 1A 6B. Interpreted as REP #$10; SEP #$20; LDA $1AFC; BEQ return; DEC $1AFC; RTL. This routine changes processor flags; preserve those effects if hooking it.
- PC 000F5E / LoROM 00:8F5E: 22 19 93 17, a JSL to 17:9319, appears after a conditional branch and a call to 17:9531. Exact-byte search found this one direct call in the ROM, but indirect calls, alternate mappings and data false positives are not ruled out. Whether it runs once per displayed frame is unknown.
- PC 002D18 has a candidate read and PC 00546A and 0BD4FE have candidate writes to $1AFC. Byte-pattern matches are not proof of execution or exhaustive references.

Next: breakpoint on 17:9319 and write-watch 7E:1AFC, confirm DBR, call count per rendered frame and interactions with pause, contact, projectile, transitions and death. Record an input movie and trace to establish actual timing before altering combat.

## Runtime probe, 2026-12-03

BizHawk ran a workspace copy of the clean ROM; a scripted run created a test savestate in opening-town gameplay. From that state the probe wrote 40 directly to WRAM offset $1AFC and sampled once per emulator frame. At sample 120 the value was 40, at 121 it was 39, and at 160 it reached 0. This is an artificial RAM injection, not a hit test. HP remained 20 in the sampled interval.

A second injection at sample 900 remained 40 through 960. A screenshot at sample 800 showed a town dialogue, but no screenshot exactly at the second injection was collected; the precise reason the timer did not change has not been established. This test does not prove post-hit protection, flashing, a particular CPU address, or behavior for pause, all dialogues, enemies, transitions or other states. The clean-ROM run also does not exercise the uploaded IPS's initialization value.

Raw samples: ../traces/town-timer-injection.csv. The preceding execution-hook experiment returned zero and is not reliable evidence: the controller script repeatedly toggled pause, and hook operation was not independently established.

## Actual quarry contact comparison

A deterministic BizHawk input sequence loaded the same town savestate, went right to the quarry and continued moving. Both runs used the same initial state and controller sequence; the patched run checked CARTROM byte $0B9438 after loading the state and read decimal 40 ($28). Timing samples are script loop/frame indices, not independent video recordings.

First observed hit occurred at sample 2775 in both runs, HP 20 -> 14. Clean timer became 20; patched timer became 40. Timer samples then decremented by one on successive sampled frames. The next observed damage was at sample 2799 in the clean run (HP 14 -> 8), but at 2952 in the patched run (HP 14 -> 8). Subsequent damage diverged because protection changed game state. These observations support the existing patch in this one contact scenario; they do not verify every damage type, flashing, pause, or boss mechanics.

Raw logs: ../traces/quarry-clean.csv and ../traces/quarry-iframe-patched.csv. The ROM and save state are not distributed in this project.
