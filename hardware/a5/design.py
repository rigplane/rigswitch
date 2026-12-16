# SPDX-License-Identifier: CERN-OHL-S-2.0
"""RigSwitch A5.3. All pad centres are top-view, local millimetres, y down."""

import json
from pathlib import Path
from types import SimpleNamespace as NS

outline = json.loads(Path("outline.json").read_text())
VIA_DIAMETER, VIA_DRILL = 0.60, 0.30
parts = {}
G, V, M = "GND", "3V3", "VM"


def place(ref, val, code, x, y, side, size, pins, nets, names="", rot=0):
    names = names.split()
    nets = nets.split() if isinstance(nets, str) else nets
    assert len(pins) == len(nets) and (not names or len(names) == len(nets)), ref
    pads = []
    for i, ((dx, dy, w, h, *drill), net) in enumerate(zip(pins, nets)):
        pads.append(
            NS(
                x=round(x + dx, 5),
                y=round(y + dy, 5),
                w=w,
                h=h,
                dr=drill,
                num=str(i + 1),
                net="" if net == "-" else net,
                name=names[i] if names else str(i + 1),
            )
        )
    assert ref not in parts
    parts[ref] = NS(
        ref=ref, val=val, code=code, x=x, y=y, side=side, size=size, pads=pads, rot=rot
    )


def two(ref, val, code, x, y, a, b, style="0603", rot=0, s=0):
    pitch, w, h = {
        "SOD523": (0.71, 0.61, 0.52),
        "0603": (0.8, 0.9, 0.95),
        "0805": (1, 1.1, 1.4),
        "1206": (1.5, 1.3, 1.8),
        "1812": (2.615, 1.78, 3.15),
        "SMB": (2.3, 2.4, 2.8),
        "L": (2.5, 2, 2.5),
        "AL": (2.4, 3.4, 1.7),
    }[style]
    dx, dy = [(pitch, 0), (0, -pitch), (-pitch, 0), (0, pitch)][rot // 90]
    if dy:
        w, h = h, w
    u, v = 2 * abs(dx) + w, 2 * abs(dy) + h
    if style == "AL":
        u, v = 8.4, 6.8
    if style == "1812":
        v = 3.5
    if style == "SMB":
        if dy:
            u = 3.9
        else:
            v = 3.9
    if style == "L":
        v = 5.5
    names = {"D": "K A", "C": "POS NEG" if style == "AL" else ""}.get(ref[0], "")
    place(
        ref,
        val,
        code,
        x,
        y,
        s,
        (u, v),
        [(-dx, -dy, w, h), (dx, dy, w, h)],
        [a, b],
        names,
        rot,
    )


def r(n, val, x, y, a, b=G, rot=0, s=0):
    code = {
        "10k": 25804,
        "1k": 21190,
        "2k": 22975,
        "4k7": 23162,
        "5k1": 23186,
        "22R": 23345,
        "2k2": 4190,
        "0R10": 2903496,
    }[val]
    two(
        "R" + str(n), val, code, x, y, a, b, "1206" if val == "0R10" else "0603", rot, s
    )


def c(n, x, y, a=V, b=G, val="100n", rot=0, s=0):
    code = {
        "100n": 14663,
        "22n": 77571,
        "2u2": 23630,
        "1u": 1592,
        "10u": 96446,
        "22u": 45783,
        "10u50": 440198,
        "1n": 100040,
        "100u35": 2836437,
    }[val]
    two(
        "C" + str(n),
        val,
        code,
        x,
        y,
        a,
        b,
        {"22u": "0805", "10u50": "0805", "100u35": "AL"}.get(val, "0603"),
        rot,
        s,
    )


def rows(n, p, d, w, h, mir=1):
    return [
        (sign * d * mir, sign * p * ((n - 1) / 2 - i), w, h)
        for sign in (-1, 1)
        for i in range(n)
    ]


for i, (x, y) in enumerate([(8.5, 54.3), (8.5, 9.3), (62, 59.2), (62, 4.4)], 1):
    place("H" + str(i), "M3", 0, x, y, 0, (8, 8), [(0, 0, 3.5, 3.5, 3.5, 3.5)], "-")
# Sensor under the axis. Pins 1 and 2 are common in 3.3 V operation.
place(
    "U1",
    "AS5600",
    499458,
    46,
    31.8,
    1,
    (7.6, 5),
    rows(4, 1.27, 2.75, 1.9, 0.6, -1),
    "3V3 3V3 - GND - SDA SCL GND",
    "VDD5 VDD3 OUT GND PGO SDA SCL DIR",
)
c(1, 51.9, 30, rot=270, s=1)
# Radio. The 3 x 3 ground matrix shares a single electrical function.
esp = rows(14, 1.27, 8.75, 1.5, 0.9) + [
    (x, y, 0.8, 0.8) for y in (-3.785, -2.535, -1.285) for x in (-2.755, -1.505, -0.255)
]
place(
    "U2",
    "C6-WROOM-1-N4",
    6034714,
    27,
    16.25,
    0,
    (19, 18.5),
    esp,
    "GND 3V3 RESET - - - - RUN_N STEP STRAP8 - - DM DP BOOT TMC_TX - TMC_RX DIAG SDA SCL - - EN_MON - RX_MON DIR GND"
    + 9 * " GND",
    "GND VCC EN IO4 IO5 IO6 IO7 IO0 IO1 IO8 IO10 IO11 IO12 IO13 IO9 IO18 IO19 IO20 IO21 IO22 IO23 NC IO15 RXD0 TXD0 IO3 IO2 GND"
    + 9 * " EP",
)
c(2, 15.8, 9.2, rot=180)
c(3, 15.8, 7.6, val="10u", rot=180)
r(1, "10k", 15.8, 10.8, "RESET", V, 180)
c(4, 15.8, 12.4, "RESET", val="1u", rot=180)
r(2, "10k", 15.5, 20.1, "STRAP8", V, 180)
r(3, "10k", 38.5, 24.4, "BOOT", V)
r(4, "10k", 15.6, 17, "RUN_N", V, 180)
r(5, "4k7", 38.5, 18.8, "SDA", V)
r(6, "4k7", 38.5, 17.2, "SCL", V)
r(7, "4k7", 39.8, 53.3, "RX_MON", "RX_OK_N")
r(29, "4k7", 46.6, 46.7, "EN_MON", "ALLOW_N")
r(8, "1k", 38.5, 22.6, "TMC_TX", "TMC_RX")
for i, net in enumerate(["GND", "RESET", "BOOT", "3V3", "TMC_RX", "SCL", "SDA"]):
    place(
        "TP" + str(i + 1),
        net,
        0,
        15 + 3 * i,
        60.6,
        0,
        (1.7, 1.7),
        [(0, 0, 1.6, 1.6)],
        net,
    )
# Motor IC. HTSSOP in horizontal orientation (pin one at lower left).
tmc = [
    (sg * (i - 6.5) * 0.65, sg * 2.9, 0.36, 1.6) for sg in (1, -1) for i in range(14)
] + [(0, 0, 6.2, 2.75)]
place(
    "U3",
    "TMC2226-SA",
    705366,
    49,
    15,
    0,
    (10, 7.5),
    tmc,
    "B1 RB VM B2 ENN GND CP0 CP1 VCP GND V5 GND - GND DIAG - GND TMC_RX 3V3 STEP VREF GND DIR GND A2 VM RA A1 GND",
    "OB1 BRB VS OB2 ENN GND CPO CPI VCP SPREAD 5VOUT MS1 NC MS2 DIAG INDEX CLK PDN_UART VCC_IO STEP VREF GND DIR STDBY OA2 VS BRA OA1 EP",
    90,
)
r(9, "0R10", 42.02, 9.62, "RA", G, 180)
r(10, "0R10", 41.9, 18.2, "RB", G, 90)
c(5, 45.8, 8.0, M, rot=90)
c(6, 45.3, 21.8, M)
c(7, 49, 20.7, "CP0", "CP1", val="22n")
c(8, 49, 22.4, "VCP", M, rot=180)
c(9, 52.5, 20.6, "V5", val="2u2")
c(10, 54.7, 10, V, rot=90)
c(11, 49.4, 8.8, "VREF", rot=90)
r(11, "10k", 55.8, 15, "VREF", "V5", 270)
r(12, "2k", 51.3, 8.8, "VREF", G, 90)
r(13, "4k7", 43, 25.9, "ENN", V)
c(12, 40.1, 17.9, M, val="100u35", rot=180, s=1)
# Sibling XH housings with different pin counts, keyed by the shrouds.
for j, x, y, nets in [(3, 48, 3.8, "B1 B2 A1 A2"), (4, 47, 59.6, "RX_EXT GND EN_EXT")]:
    count = len(nets.split())
    place(
        "J" + str(j),
        f"XH-2.50-{count}P",
        7429630 + count,
        x,
        y,
        1,
        (13 if j == 3 else 10.4, 6),
        [((i - (count - 1) / 2) * 2.5, 0, 1.85, 1.85, 1, 1) for i in range(count)],
        nets,
        rot=180,
    )
# Ceramic reservoirs on both sides of the bridge. Keep the motor loop local.
c(22, 42.6, 7.1, M, val="10u50", rot=180)
c(23, 42, 22.9, M, val="10u50", rot=180)
# J4. Positive ESD clamps precede 1k series resistors. Pull-ups are on
# the filtered side. An open contact inhibits drive with a healthy pull-up.
# A short to ground can mimic a closed contact. This is not a TX interlock.
for i, x, raw, filt, out in [
    (9, 42.6, "RX_EXT", "RX_F", "RX_OK_N"),
    (10, 51.4, "EN_EXT", "EN_F", "ALLOW_N"),
]:
    left = i == 9
    place(
        "U" + str(i),
        "LVC1G17",
        10425,
        x,
        50.9,
        1,
        (3.6, 2.3),
        rows(3, 0.65, 1.1, 1, 0.38, -1)[:4] + [(-1.1, -0.65, 1, 0.38)],
        ["-", filt, G, out, V],
        "NC A GND Y VCC",
    )
    c(15 + i, x, 48.6, s=1)
    c(17 + i, x + 2.8, 51.1, filt, val="1n", rot=270, s=1)
    two(
        "D" + str(i),
        "ESD5Z5.0",
        82044,
        44.5 if left else 49.5,
        57.1,
        raw,
        G,
        "SOD523",
        0 if left else 180,
    )
    r(i + 21, "1k", x + 1.1, 54.1, raw, filt, 90, 1)
    r(i + 5, "10k", x + 2.8, 54.1, filt, V, 270, 1)
for i, x, n in [
    (7, 43, "RUN_N RX_OK_N GND STOP_N 3V3"),
    (8, 48, "STOP_N ALLOW_N GND ENN 3V3"),
]:
    place(
        "U" + str(i),
        "LVC1G32",
        7840,
        x,
        51,
        0,
        (3.6, 2.3),
        rows(3, 0.65, 1.1, 1, 0.38)[:4] + [(1.1, -0.65, 1, 0.38)],
        n,
        "A B GND Y VCC",
    )
    c(i + 6, x, 48.6, rot=180)

# Front panel. TCA9555 resets to inputs. Preload LED latches before enabling outputs.
place(
    "U4",
    "TCA9555PWR",
    465732,
    32,
    40,
    1,
    (8, 8),
    rows(12, 0.65, 2.94, 1.55, 0.38, -1),
    "- GND GND K1 K2 K3 K4 K5 K6 - - GND L1 L2 L3 L4 L5 L6 - - GND SCL SDA 3V3",
    "INT A1 A2 P00 P01 P02 P03 P04 P05 P06 P07 GND P10 P11 P12 P13 P14 P15 P16 P17 A0 SCL SDA VCC",
)
c(15, 26, 36.5, s=1, rot=180)
for i, (x, y) in enumerate(
    [(8, 32.8), (20, 32.8), (32, 32.8), (44, 32.8), (56, 32.8), (56, 49.8)], 1
):
    place(
        "SW" + str(i),
        "6x6x7",
        2837533,
        x,
        y,
        0,
        (10.6, 6.5),
        [(dx, dy, 1.45, 1.0) for dy in (-2.25, 2.25) for dx in (-3.975, 3.975)],
        [f"K{i}", f"K{i}", G, G],
    )
    # KT-0603R drawing p.2 numbers the anode 1, cathode 2. K faces left.
    place(
        f"D{i}",
        "RED",
        2286,
        x,
        y + 5.7,
        0,
        (2.1, 0.9),
        [(0.7, 0, 0.7, 0.7), (-0.7, 0, 0.7, 0.7)],
        [f"LED{i}", f"L{i}"],
        "A K",
        90,
    )
    r(20 + i, "1k", x + 3.5, y + 5.7 - (1.3 if i == 6 else 0), f"LED{i}", V)
# Service port, mirrored from the manufacturer's front-side land pattern.
usb = [
    (-y, -x, h, w, *dr)
    for x, y, w, h, *dr in [
        (x, -2.474, 0.3 if abs(x) < 2 else 0.6, 1.3)
        for x in (
            -3.2,
            -2.4,
            -1.75,
            -1.25,
            -0.75,
            -0.25,
            0.25,
            0.75,
            1.25,
            1.75,
            2.4,
            3.2,
        )
    ]
    + [
        (x, y, 1.3, h, d, 0.75)
        for x in (-4.325, 4.325)
        for y, h, d in [(-1.706, 2.2, 1.7), (2.474, 1.96, 1.5)]
    ]
    + [(x, -1.206, 0.65, 0.65, 0.65, 0.65) for x in (-2.9, 2.9)]
]
place(
    "J2",
    "TYPE-C-31-M-12",
    165948,
    4.1,
    44.85,
    1,
    (8, 10),
    usb,
    "GND VBUS - CC1 USBM USBP USBM USBP - CC2 VBUS GND GND GND GND GND - -",
    "A1B12 A4B9 B8 A5 B7 A6 A7 B6 A8 B5 B4A9 B1A12 SH1 SH2 SH3 SH4 PEG PEG",
    270,
)
r(16, "5k1", 9.8, 48.1, "CC1", G, 0, 1)
r(17, "5k1", 9.8, 41.4, "CC2", G, 0, 1)
place(
    "U6",
    "USBLC6-2SC6",
    7519,
    11.4,
    44.8,
    1,
    (4, 3.1),
    rows(3, 0.95, 1.3, 1.2, 0.6, -1),
    "USBP GND USBM USBM VBUS USBP",
    "IO1 GND IO2 IO2 VBUS IO1",
)
r(18, "22R", 16.4, 27.7, "DM", "USBM", 270)
r(19, "22R", 18.2, 27.7, "DP", "USBP", 270)
c(16, 8.9, 38.2, "VBUS", s=1)
# Centre positive barrel, bottom. Third terminal is the unused switched contact.
place(
    "J1",
    "PJ-102A",
    20518877,
    6.2,
    19.8,
    1,
    (14.4, 9.5),
    [
        (6.5, 0, 1.9, 2.55, 1, 2.0),
        (0.5, 0, 1.9, 2.55, 1, 2.0),
        (3.5, -4.7, 2.55, 1.9, 2.0, 1),
    ],
    "RAW GND -",
    "TIP SLEEVE NC",
    180,
)
two("F1", "2A PTC", 18198343, 10.6, 25.2, "RAW", "FUSED", "1812", 180)
two("D7", "SS54B", 32513, 4.3, 24.95, M, "FUSED", "SMB", 90)
two("D8", "SMBJ15A", 113988, 3.0, 17.0, M, G, "SMB", 270)
# 3.3 V buck. EN has an internal pull-up. Feedback 10k over 2k2.
place(
    "U5",
    "TPS54302",
    311983,
    27,
    50,
    0,
    (3.9, 3.1),
    rows(3, 0.95, 1.3, 1.2, 0.6),
    "GND SW VM FB - BST",
    "GND SW VIN FB EN BOOT",
)
c(17, 23.5, 50, M, val="10u50", rot=90)
c(18, 21.5, 50, M, rot=90)
c(19, 27, 47.5, "SW", "BST")
two("L1", "10uH", 181721, 20.4, 44.7, "SW", V, "L", 180)
c(20, 15, 45, val="22u", rot=270)
c(21, 12.6, 45, val="22u", rot=270)
r(27, "10k", 28.5, 53, "FB", V)
r(28, "2k2", 30.8, 50.8, "FB")

# Remove laminate under the antenna. Preserve the post notches of the A5 gauge.
from math import pi, cos, sin

assert outline[9][1] == outline[10][1] == 0
slot = [(39.4, 0)]
for x, a in [(38.4, 0), (15.6, pi / 2)]:
    for j in range(9):
        slot.append((x + cos(a + j * pi / 16), 5.6 + sin(a + j * pi / 16)))
outline[10:10] = slot + [(14.6, 0)]


# VIPPO. Require epoxy filled and copper capped holes at the factory.
thermal_vias = [(49 + dx, 15 + dy) for dx in (-1.5, 0, 1.5) for dy in (-0.65, 0.65)]
