"""Original editorial illustrations drawn on a 240 × 120 SVG grid."""

INK = "#182a36"
PAPER = "#f7e9cc"
SKY = "#dfd9c6"
SEA = "#597986"
GOLD = "#dfaa60"

# Substitution keeps the same ink and paper stocks across all twelve scenes.
SCENES = (
    # Tanker in a rocky strait
    """
    <rect width="240" height="120" fill="sky"/>
    <circle cx="179" cy="29" r="19" fill="gold"/>
    <path d="M0 53 29 27 45 33 63 55 110 65H0ZM240 40 216 32 197 47 181 63H240Z" fill="accent" opacity=".72"/>
    <path d="M0 64H240V120H0Z" fill="sea"/>
    <path d="M143 58V50q8-7 16 0v8m5 0V47q9-7 18 0v11m5 0v-8q8-7 16 0v8" fill="paper"/>
    <path d="M188 49V33q0-7 10-10" fill="none" stroke="ink" stroke-width="3" opacity=".35"/>
    <path d="M32 76H213l-18 23H58Z" fill="ink"/>
    <path d="M48 89H202l-7 10H58Z" fill="accent"/>
    <path d="M57 75V59h25v16m4 0v-7h96v7" fill="paper"/>
    <path d="M64 59v-9h11v9m104 9V53m12 22V60" stroke="ink" stroke-width="4" fill="none"/>
    <path d="M7 105h43m37 4h69m36-2h42" stroke="paper" stroke-width="2" opacity=".65"/>
    """,
    # El Hierro rescue at sea
    """
    <rect width="240" height="120" fill="sky"/>
    <path d="M0 68 25 47 45 44 59 27 72 23 90 39 114 42 140 68Z" fill="ink"/>
    <path d="M0 72q27-9 50 0t50 0 50 0 50 0 40 0v48H0Z" fill="sea"/>
    <path d="M0 100q24-8 48 0t48 0 48 0 48 0 48 0m-240 13q24-8 48 0t48 0 48 0 48 0 48 0" stroke="paper" fill="none" stroke-width="3" opacity=".62"/>
    <path d="M15 78H134l-17 16H34Z" fill="#d8753e"/>
    <path d="M43 78V60h30l12 18Z" fill="paper"/>
    <path d="M48 65h22l6 8H48Z" fill="ink"/>
    <path d="M59 60V47h12m-21 40h55" stroke="ink" stroke-width="3" fill="none"/>
    <path d="M140 87h82l-13 12h-55Z" fill="ink"/>
    <path d="M145 87h73" fill="none" stroke="gold" stroke-width="3"/>
    <path d="M153 85v-7m14 7V74m14 11v-6m14 6v-9m14 9v-6" fill="none" stroke="gold" stroke-width="7" stroke-linecap="round"/>
    """,
    # Searchlights over a Ukrainian city
    """
    <rect width="240" height="120" fill="ink"/>
    <circle cx="190" cy="30" r="15" fill="gold"/>
    <path d="m48 103 46-103h20L54 103Zm136 5L96 0H73l104 108Z" fill="paper" opacity=".26"/>
    <path d="M0 91h18V77h17v19h11V70h25v14h18v16h15V78h21v15h15V65h15v14h18v19h19V73h33v20h15v27H0Z" fill="accent"/>
    <path d="M0 105H240V120H0Z" fill="ink"/>
    <path d="M54 78h8m47 9h9m31-13h5m44 8h14m-9 9h7" stroke="gold" stroke-width="3"/>
    <path d="m25 40 12 4 9-12 4 1-4 12 12 4-16 2-12 5 4-7Zm49-18 11 3 7-10 4 1-4 10 11 4-14 2-10 4 4-6Zm76 32 13-6 10-20 6-2-1 17 22-5-14 11-12 4-11 10-5-2 4-8Z" fill="paper"/>
    """,
    # Empty Brussels summit room
    """
    <rect width="240" height="120" fill="sky"/>
    <path d="M19 0h202v63H19Z" fill="accent" opacity=".72"/>
    <path d="M24 0h57v61H24Zm66 0h59v61H90Zm68 0h58v61h-58Z" fill="paper"/>
    <path d="M24 42 48 18l33 21v22H24Zm66 5 23-12 36 10v16H90Zm68-8 25-11 33 17v16h-58Z" fill="gold" opacity=".65"/>
    <path d="M0 62h240v58H0Z" fill="ink"/>
    <path d="M21 87V71h24v16m23-19V54h23v20m23-7V53h23v16m21 5V54h23v21m16 11V70h24v17" fill="none" stroke="paper" stroke-width="4"/>
    <ellipse cx="120" cy="91" rx="97" ry="24" fill="accent"/>
    <ellipse cx="120" cy="89" rx="70" ry="14" fill="ink" opacity=".58"/>
    <path d="M56 91V69m41 15V62m47 22V62m38 29V69" stroke="paper" stroke-width="2"/>
    <path d="M56 69h15v9H56m41-16h15v9H97m47-9h15v9h-15m38-2h15v9h-15" fill="gold"/>
    <path d="m65 99 13-3 8 4-14 4Zm39-3 13-3 8 4-14 4Zm36 4 13-3 8 4-14 4Z" fill="paper"/>
    """,
    # Gaza apartments after a reported strike
    """
    <rect width="240" height="120" fill="sky"/>
    <circle cx="191" cy="32" r="23" fill="gold"/>
    <path d="M4 99V54h36v45m4 0V72h24v27m105 0V55h27v44m3 0V69h30v30" fill="accent" opacity=".64"/>
    <path d="M62 110V39h44V25h61v85Z" fill="accent"/>
    <path d="M62 110V39h44v71m61 0V25l11 9v76" fill="ink" opacity=".44"/>
    <path d="M72 53h10m7 0h10m-27 13h10m7 0h10m-27 14h10m7 0h10m15-42h12m-12 16h12m21 0h12m-45 16h12m21 0h12m-45 16h12m21 0h12m-45 16h12m21 0h12" stroke="paper" stroke-width="5"/>
    <path d="m140 32 9 4 6-5 5 16-18 2-9-8Z" fill="ink"/>
    <path d="M147 37q-11-14 3-18t20-15" fill="none" stroke="ink" stroke-width="7" opacity=".34" stroke-linecap="round"/>
    <path d="M0 110h240v10H0Z" fill="ink"/>
    <path d="M17 114h36m138 0h38" stroke="paper" stroke-width="2"/>
    """,
    # A Plateau State village
    """
    <rect width="240" height="120" fill="sky"/>
    <circle cx="53" cy="29" r="18" fill="gold"/>
    <path d="M0 73q33-44 62-28t57 2q35-22 66-1t55 9v65H0Z" fill="accent" opacity=".59"/>
    <path d="M0 92q49-39 91-14 39 17 66-4 41-28 83 3v43H0Z" fill="accent"/>
    <path d="M179 72q-6-12 4-19t8-15 13-21" stroke="ink" stroke-width="6" opacity=".34" fill="none" stroke-linecap="round"/>
    <path d="M25 93h44v17H25Zm51-16h37v20H76Zm59 18h51v19h-51Zm51-12h35v17h-35Z" fill="paper"/>
    <path d="m19 96 27-23 29 23Zm53-16 22-19 23 19Zm56 18 33-27 32 27Zm53-13 22-19 24 19Z" fill="ink"/>
    <path d="M42 102h8v8h-8m48-20h8v7h-8m67 8h9v9h-9m43-21h8v7h-8" fill="accent"/>
    <path d="M76 120q32-18 60-13" stroke="gold" stroke-width="5" fill="none"/>
    """,
    # Chinese stock exchange
    """
    <rect width="240" height="120" fill="ink"/>
    <rect x="31" y="10" width="178" height="72" rx="4" fill="#293f41" stroke="paper" stroke-width="2"/>
    <path d="M35 30h170m-170 17h170m-170 17h170m-145-49v62m31-62v62m31-62v62m31-62v62m31-62v62" stroke="paper" opacity=".22"/>
    <path d="m44 69 28-8 26 3 21-17 23 3 34-28 19-5" fill="none" stroke="#9ad29a" stroke-width="4"/>
    <path d="M53 62v15m26-24v17m26-16v14m25-29v16m25-22v18m25-36v15" stroke="#9ad29a" stroke-width="2"/>
    <path d="M53 66v6m26-15v7m26-6v6m25-21v7m25-12v8m25-19v5" stroke="#9ad29a" stroke-width="7"/>
    <path d="M9 0h16v42l-8-6-8 6Zm206 0h16v42l-8-6-8 6Z" fill="accent"/>
    <path d="M3 120 19 97h202l16 23Z" fill="accent"/>
    <path d="M28 96q0-11 11-11t11 11m23 0q0-11 11-11t11 11m23 0q0-11 11-11t11 11m23 0q0-11 11-11t11 11" fill="paper"/>
    <path d="M12 103h216m-177 4h16m34 0h16m34 0h16m34 0h16" stroke="ink" stroke-width="3"/>
    """,
    # Wellington's Beehive and ballot box
    """
    <rect width="240" height="120" fill="sky"/>
    <path d="M0 83q30-35 70-19t69 4 101 4v48H0Z" fill="accent" opacity=".54"/>
    <path d="M23 111V71h17V52h14V36h18V23h26v13h18v16h14v19h17v40Z" fill="paper" stroke="ink" stroke-width="3"/>
    <path d="M43 56h84M27 75h116m-122 14h126m-126 12h126M57 41h56M76 27h19" stroke="ink" stroke-width="4"/>
    <path d="M85 22V8m0 1 18 4-18 4" fill="accent" stroke="ink" stroke-width="2"/>
    <path d="M0 112h240v8H0Z" fill="ink"/>
    <path d="m146 83 10-12h65l8 12v31h-83Z" fill="accent" stroke="ink" stroke-width="3"/>
    <path d="M146 83h83m-53-5h24" stroke="ink" stroke-width="3"/>
    <path d="m178 75-11-24 21-9 11 23Z" fill="paper" stroke="ink" stroke-width="2"/>
    <path d="m154 31-5-10 13-6 4 10Zm48 4 14-2 2 11-14 3Z" fill="paper"/>
    """,
    # Spanish election square
    """
    <rect width="240" height="120" fill="sky"/>
    <path d="M0 42h22V31h34v12h17v49H0Zm78-6h14V24h50v12h19v56H78Zm91 7h20V31h31v10h20v51h-71Z" fill="accent" opacity=".68"/>
    <path d="M19 87V62q0-14 12-14t12 14v25m57 3V59q0-16 19-16t19 16v31m54-3V62q0-14 12-14t12 14v25" fill="paper"/>
    <path d="M0 16q114 39 240-3" stroke="ink" stroke-width="2" fill="none"/>
    <path d="m24 23 14 4-10 11Zm40 9 14 2-9 11Zm43 4 14 0-7 12Zm45-1 14-2-5 13Zm43-8 14-4-3 13Z" fill="gold"/>
    <path d="M0 91h240v29H0Z" fill="ink"/>
    <path d="M9 98h222m-210 11h198" stroke="paper" opacity=".28"/>
    <path d="M103 73h30v17h-30Z" fill="accent"/>
    <path d="M110 78h17" stroke="ink" stroke-width="2"/>
    <path d="M22 94V80m30 15V79m27 16V76m77 20V80m29 14V76m32 20V82" stroke="paper" stroke-width="9" stroke-linecap="round"/>
    <path d="M22 70h.1m30-1h.1m27-3h.1m77 4h.1m29-4h.1m32 6h.1" stroke="gold" stroke-width="7" stroke-linecap="round"/>
    """,
    # Food aid on dry ground
    """
    <rect width="240" height="120" fill="sky"/>
    <circle cx="175" cy="38" r="28" fill="gold"/>
    <path d="M0 62h240v58H0Z" fill="accent"/>
    <path d="m0 95 35-15 13 14 39 10 16 16m89-57-13 15 31 6-4 19 34 8m-96-33-21 13 17 10-12 19" fill="none" stroke="ink" stroke-width="2" opacity=".54"/>
    <path d="M24 48h91v34H24Zm91 15h17l16 12v11h-33Z" fill="paper" stroke="ink" stroke-width="3"/>
    <path d="M122 68h9l9 8h-18Z" fill="sea"/>
    <circle cx="46" cy="86" r="8" fill="ink"/><circle cx="129" cy="86" r="8" fill="ink"/>
    <path d="M28 69h84m-64-16v26m20-26v26m20-26v26" stroke="ink" stroke-width="2" opacity=".46"/>
    <path d="M163 98q10-11 19 0 10-10 20 0 13-8 21 2l4 11h-70Zm10-10q10-10 20 0 13-9 22 0l4 9h-51Z" fill="paper" stroke="ink" stroke-width="2"/>
    <path d="M51 104h26q-13 17-26 0Zm38-7h20q-10 12-20 0Zm26-5h15q-7 9-15 0Z" fill="gold" stroke="ink" stroke-width="2"/>
    """,
    # A shopping-mall atrium
    """
    <rect width="240" height="120" fill="paper"/>
    <path d="M0 0h38v75H0Zm202 0h38v75h-38Z" fill="accent"/>
    <path d="M39 52h162V10l-16-9H53L39 10Z" fill="sky"/>
    <path d="M62 0v52m36-52v52m43-52v52m36-52v52m-138-27h162" stroke="sea" stroke-width="2" opacity=".49"/>
    <path d="M0 51h240v9H0Zm0 51h240v18H0Z" fill="ink"/>
    <path d="m23 85 85-35h30L50 91H23Zm101 4 73-38h27l-76 42h-24Z" fill="sea" stroke="ink" stroke-width="3"/>
    <path d="M0 94h240v10H0Z" fill="accent"/>
    <path d="M81 29h22v21l-11-6-11 6Zm62 0h22v21l-11-6-11 6Z" fill="gold"/>
    <path d="M45 97V81m60 16V79m57 18V78m58 19V81" stroke="ink" stroke-width="9" stroke-linecap="round"/>
    <path d="M45 71h.1m60-2h.1m57-1h.1m58 3h.1" stroke="ink" stroke-width="8" stroke-linecap="round"/>
    <path d="M52 84h15v16H52Zm114 2h14v14h-14Z" fill="gold"/>
    <path d="M111 79h38v19h-38Z" fill="paper" stroke="ink" stroke-width="3"/>
    <circle cx="119" cy="102" r="3" fill="paper"/><circle cx="142" cy="102" r="3" fill="paper"/>
    """,
    # Hanoi trade talks with a container ship motif
    """
    <rect width="240" height="120" fill="sky"/>
    <path d="M10 6h220v61H10Z" fill="paper" stroke="ink" stroke-width="3"/>
    <path d="M12 49h216v16H12Z" fill="sea"/>
    <path d="M38 42h154l-13 14H55Z" fill="ink"/>
    <path d="M51 34h25v8H51Zm55 0h25v8h-25Zm25-9h25v9h-25Zm25 9h25v8h-25Z" fill="accent"/>
    <path d="M78 34h26v8H78Zm27-9h25v9h-25Zm26 9h24v8h-24Z" fill="gold"/>
    <path d="M182 42V28h13v14" fill="sea"/>
    <path d="M14 61h213M82 7v57m77-57v57" stroke="ink" stroke-width="2" opacity=".55"/>
    <path d="M0 68h240v52H0Z" fill="ink"/>
    <ellipse cx="120" cy="98" rx="97" ry="18" fill="accent"/>
    <ellipse cx="120" cy="96" rx="67" ry="10" fill="ink" opacity=".48"/>
    <path d="M46 94V73m37 14V66m37 19V63m37 24V66m34 28V73" stroke="paper" stroke-width="2"/>
    <path d="M46 73h15v9H46m37-16h15v9H83m37-12h15v9h-15m37-6h15v9h-15m34-2h15v9h-15" fill="gold"/>
    <path d="M65 98h15m84 0h15m-69 6h20" stroke="paper" stroke-width="3"/>
    """,
)


def scene(index, accent):
    """Return the inline SVG fragment for the numbered lead."""
    fragment = SCENES[index - 1]
    palette = {
        "ink": INK,
        "paper": PAPER,
        "sky": SKY,
        "sea": SEA,
        "gold": GOLD,
        "accent": accent,
    }
    for name, colour in palette.items():
        fragment = fragment.replace(f'"{name}"', f'"{colour}"')
    return fragment
