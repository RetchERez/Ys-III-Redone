lorom
incsrc "ring-drain.asm"
incsrc "ring-damage.asm"
incsrc "sram-map.asm"
incsrc "contact-edges.asm"
if defined("redone_shops")
    incsrc "shop-prices.asm"
endif
if defined("redone_shortcuts")
    incsrc "ring-shortcuts.asm"
endif
if defined("redone_ex_recovery")
    incsrc "ex-garland-recovery.asm"
endif
if defined("redone_gilan")
    incsrc "gilan.asm"
endif
if defined("redone_quarry_reactions")
    incsrc "quarry-reaction.asm"
endif
