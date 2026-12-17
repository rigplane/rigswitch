# SPDX-License-Identifier: CERN-OHL-S-2.0
"""Run from the design directory. Rebuilds the PCB, schematic and local libraries."""

from design import *
import uuid, math, csv


def uid(key):
    return str(uuid.uuid5(uuid.NAMESPACE_URL, "rigplane/rigswitch/a5/" + key))


def num(x):
    return f"{x:.5f}".rstrip("0").rstrip(".") if abs(x) > 0.000001 else "0"


def xy(x, y):
    return f"{num(x)} {num(y)}"


def at(x, y):
    return xy(x + 100, y + 65)


def save(ext, s):
    Path("RigSwitch" + ext).write_text(
        "\n".join(row.rstrip() for row in s.splitlines()) + "\n"
    )


def font(h=0.9):
    return f"(font (size {h} {h}) (thickness {round(h * 0.16, 3)}))"


import re

plane = ["F", "B"]
nets = sorted({p.net for a in parts.values() for p in a.pads if p.net})


def net(n):
    return f'(net {nets.index(n) + 1} "{n}")' if n else ""


for a in parts.values():
    for p in a.pads:
        if not p.net and p.name != "PEG" and a.ref[0] != "H":
            p.net = f"unconnected-({a.ref}-{p.name}-Pad{p.num})"
            nets.append(p.net)
root = uid("sheet")
title = '(title_block (title "RigSwitch   /   A5   •   ENGINEERING SAMPLE") (company "RigPlane") (rev "A5.8") (date "2026-12-17"))'


def fp(a):
    ref = a.ref
    side = plane[a.side]
    name = "RigSwitch:" + ref
    a.fp = name
    layers = lambda l: f'(layer "{side}.{l}")'
    st = f'(footprint "{name}" {layers("Cu")} (uuid "{uid("fp" + ref)}") (at {at(a.x, a.y)}) (path "/{uid(ref)}")'
    for prop, v, y in [
        ("Reference", ref, -a.size[1] / 2 - 1),
        ("Value", a.val, a.size[1] / 2 + 1),
    ]:
        st += (
            f'\n(property "{prop}" "{v}" (at 0 {y}) {layers("Fab")} (effects {font(0.65)}'
            + (" (justify mirror)" if a.side else "")
            + "))"
        )
    if a.code:
        st += f'(property "LCSC" "C{a.code}" (at 0 0) {layers("Fab")} (hide yes) (effects {font()}))'
    if a.code:
        st += f'(property "Datasheet" "https://jlcpcb.com/partdetail/C{a.code}" (at 0 0) {layers("Fab")} (hide yes) (effects {font()}))'
    st += (
        "(attr "
        + ("through_hole" if any(p.dr for p in a.pads) else "smd")
        + (" exclude_from_pos_files exclude_from_bom" if not a.code else "")
        + ")"
    )
    w, h = [i / 2 for i in a.size]
    if ref == "U2":
        h1 = 13.1
        h = 6.9
    else:
        h1 = h
    for l, d in [("Fab", 0), ("CrtYd", 0.25 if ref == "U2" else 0.06)]:
        st += f"(fp_rect (start {xy(-w - d, -h1 - d)}) (end {xy(w + d, h + d)}) (stroke (width 0.05) (type solid)) (fill none) {layers(l)})"
    for p in a.pads:
        hole = bool(p.dr)
        mech = hole and not p.net and (ref.startswith("H") or p.name == "PEG")
        typ = "np_thru_hole" if mech else "thru_hole" if hole else "smd"
        shape = (
            ("circle" if p.w == p.h else "oval")
            if hole and (p.num != "1" or mech or ref in ["J1", "J2"])
            else "rect"
        )
        drill = ""
        if hole:
            drill = (
                "(drill "
                + (num(p.dr[0]) if p.dr[0] == p.dr[1] else "oval " + xy(*p.dr))
                + ")"
            )
        ls = '"*.Cu" "*.Mask"' if hole else f'"{side}.Cu" "{side}.Mask"'
        if (
            not hole
            and not ref.startswith("TP")
            and not (ref == "U3" and p.num == "29")
        ):
            ls += f' "{side}.Paste"'
        pn = "" if mech else p.num
        st += f'\n(pad "{pn}" {typ} {shape} (at {xy(p.x - a.x, p.y - a.y)}) (size {xy(p.w, p.h)}) {drill} (layers {ls}) {net(p.net)})'
    if ref == "U3":
        for x in [-1.26, 0, 1.26]:
            for y in [-1.26, 0, 1.26]:
                st += f'(pad "" smd rect (at {x} {y}) (size 0.87 0.87) (layers "F.Paste"))'
    savefp(a, st + ")")
    return st + ")"


def savefp(a, s):
    s = s.replace("RigSwitch:" + a.ref, a.ref).replace(
        f'(uuid "{uid("fp" + a.ref)}") (at {at(a.x, a.y)}) (path "/{uid(a.ref)}")', ""
    )
    s = s.replace(
        f'(footprint "{a.ref}"',
        f'(footprint "{a.ref}" (version 20240108) (generator "pcbnew")',
    )
    s = re.sub(r'[(]net [0-9]+ "[^"]+"[)]', "", s)
    if a.side:
        s = s.replace('"B.', '"F.').replace(" (justify mirror)", "")
        s = re.sub(
            r"[(](at|start|end) ([-.0-9]+) ([-.0-9]+)[)]",
            lambda m: "(" + m[1] + " " + m[2] + " " + num(-float(m[3])) + ")",
            s,
        )
    Path("RigSwitch.pretty").mkdir(exist_ok=True)
    Path("RigSwitch.pretty/" + a.ref + ".kicad_mod").write_text(
        "\n".join(row.rstrip() for row in s.splitlines()) + "\n"
    )


poly = " ".join(f"(xy {at(x, y)})" for x, y in outline)


def pcb():
    st = f"""(kicad_pcb (version 20240108) (generator "pcbnew") (general (thickness 1.6)) (paper "A4") {title}
(layers (0 "F.Cu" signal) (1 "In1.Cu" power) (2 "In2.Cu" power) (31 "B.Cu" signal)
(34 "B.Paste" user "b.paste") (35 "F.Paste" user "f.paste") (36 "B.SilkS" user "b.silkscreen") (37 "F.SilkS" user "f.silkscreen")
(38 "B.Mask" user) (39 "F.Mask" user) (44 "Edge.Cuts" user) (46 "B.CrtYd" user) (47 "F.CrtYd" user) (48 "B.Fab" user) (49 "F.Fab" user))
(setup
 (stackup
  (layer "F.SilkS" (type "Top Silk Screen") (color "White"))
  (layer "F.Paste" (type "Top Solder Paste"))
  (layer "F.Mask" (type "Top Solder Mask") (color "Green") (thickness 0.01))
  (layer "F.Cu" (type "copper") (thickness 0.035))
  (layer "dielectric 1" (type "prepreg") (thickness 0.2104) (material "FR4 7628"))
  (layer "In1.Cu" (type "copper") (thickness 0.0152))
  (layer "dielectric 2" (type "core") (thickness 1.065) (material "FR4"))
  (layer "In2.Cu" (type "copper") (thickness 0.0152))
  (layer "dielectric 3" (type "prepreg") (thickness 0.2104) (material "FR4 7628"))
  (layer "B.Cu" (type "copper") (thickness 0.035))
  (layer "B.Mask" (type "Bottom Solder Mask") (color "Green") (thickness 0.01))
  (layer "B.Paste" (type "Bottom Solder Paste"))
  (layer "B.SilkS" (type "Bottom Silk Screen") (color "White"))
  (copper_finish "ENIG")
  (dielectric_constraints no))
 (pad_to_mask_clearance 0) (aux_axis_origin 100 128.6))
"""
    st += "\n".join(map(net, nets)) + "\n"
    for a in parts.values():
        st += fp(a) + "\n"
    for p, q in zip(outline, outline[1:] + outline[:1]):
        st += f'(gr_line (start {at(*p)}) (end {at(*q)}) (stroke (width .05) (type solid)) (layer "Edge.Cuts"))\n'
    for line in Path("copper.txt").read_text().splitlines():
        n, l, *r = line.split()
        x, y = [int(i) / 10 for i in r[:2]]
        nid = nets.index(n) + 1
        if l == "v":
            st += f'(via (at {at(x, y)}) (size {VIA_DIAMETER}) (drill {VIA_DRILL}) (layers "F.Cu" "B.Cu") (net {nid}))\n'
        else:
            t, u = [int(i) / 10 for i in r[2:4]]
            st += f'(segment (start {at(x, y)}) (end {at(t, u)}) (width {r[4]}) (layer "{plane[int(l)]}.Cu") (net {nid}))\n'
    # VIPPO required. Drill centres between paste columns, lands overlap paste.
    for x, y in thermal_vias:
        st += f'(via (at {at(x, y)}) (size {VIA_DIAMETER}) (drill {VIA_DRILL}) (layers "F.Cu" "B.Cu") (capping yes) (filling yes) (net {nets.index(G) + 1}))\n'
    for n, l in [("GND", "In1"), ("3V3", "In2"), ("GND", "F"), ("GND", "B")]:
        st += f'(zone (net {nets.index(n) + 1}) (net_name "{n}") (layer "{l}.Cu") (hatch edge .5) (connect_pads yes (clearance .21)) (min_thickness .16) (fill yes (thermal_gap .25) (thermal_bridge_width .25)) (polygon (pts {poly})))\n'
    # GND reference under the B.Cu USB trunk and ESD launches.
    ref = " ".join(f"(xy {at(x, y)})" for x, y in [
        (13.85, 27.85), (16.00, 27.85), (16.00, 46.5),
        (5.3, 46.5), (5.3, 42.35), (13.85, 42.35)
    ])
    st += f'(zone (net {nets.index(G) + 1}) (net_name "GND") (layer "In2.Cu") (priority 2) (hatch edge .5) (connect_pads yes (clearance .21)) (min_thickness .16) (fill yes (thermal_gap .25) (thermal_bridge_width .25)) (polygon (pts {ref})))\n'
    keep = " ".join(
        f"(xy {at(x, y)})" for x, y in [(14.5, 0), (39.5, 0), (39.5, 7), (14.5, 7)]
    )
    st += f'(zone (net 0) (net_name "") (layers "*.Cu") (hatch edge .5) (keepout (tracks not_allowed) (vias not_allowed) (pads not_allowed) (copperpour not_allowed) (footprints allowed)) (polygon (pts {keep})))'

    from silk import front, back, mark, gear

    def silk(x, y, t, h=1, b=0, rot=0):
        thick = max(0.16, h * 0.16)
        return (
            f'(gr_text "{t}" (at {at(x, y)} {rot}) (layer "{plane[b]}.SilkS") (effects (font (size {num(h)} {num(h * 0.82)}) (thickness {num(thick)}))'
            + (" (justify mirror)" if b else "")
            + "))"
        )

    for b, items in enumerate((front, back)):
        for ref, x, y, *rot in items:
            st += silk(x, y, ref, 1, b, rot[0] if rot else 0)
    assert {k[0] for k in front + back} == {a.ref for a in parts.values() if a.code}

    def polygon(pts):
        return (
            "(gr_poly (pts "
            + " ".join(f"(xy {at(x, y)})" for x, y in pts)
            + ') (stroke (width 0.16) (type solid)) (fill yes) (layer "B.SilkS"))'
        )

    st += polygon([(16 - x * 1.17, 30 + y * 1.17) for x, y in gear])
    for u, v, w, h in mark:
        st += polygon(
            [
                (36 - (px - 32) * 0.14, 30 + (py - 32) * 0.14)
                for px, py in ((u, v), (u + w, v), (u + w, v + h), (u, v + h))
            ]
        )
    st += silk(26, 29.35, "RIGPLANE", 1.47, 1)
    st += silk(26, 31.8, "RIGSWITCH  A5.8", 1, 1)
    st += silk(27.8, 57, "RIGSWITCH   /   A5.8", 1.32)
    st += silk(48, 8.05, "A2  A1  B2  B1", 1, 1)
    st += silk(22, 19.9, "12V DC  + TIP", 1.18, 1)
    # On the bottom view the negative-X edge is on the right.
    st += silk(6.4, 13.1, "J1  OUT >", 1, 1)
    st += silk(39, 58.5, "UART0   3V3", 1)
    st += silk(20, 42, "USB DATA", 1.15, 1)
    st += silk(48, 10.15, "MOTOR", 1.2, 1)
    for x, label in [(39.3,"S"),(41.8,"E"),(44.6,"G")]:
        st += silk(37.6 if label == "S" else x, 28.1 if label == "S" else 29.68, label)
    st += silk(10.4, 28.5, "VM")
    st += silk(56, 43.4, "CAL", 1.15)
    for i, t in enumerate(["G", "RST", "BT", "3V", "MR", "CL", "DA", "RX", "TX", "G"]):
        st += silk(15 + 3 * i, 62.45, t)
    for x, y, b in [
        (19.45, 8.0, 0),
        (46.75, 17.7, 0),
        (49.7, 29.15, 1),
        (36.35, 36.4, 1),
        (24.65, 49.1, 0),
        (14, 43.8, 1),
        (12.8, 22.25, 1),
    ]:
        st += f'(gr_circle (center {at(x, y)}) (end {at(x + 0.09, y)}) (stroke (width .16) (type solid)) (fill yes) (layer "{plane[b]}.SilkS"))'
    for i, x in enumerate([8, 20, 32, 44, 56, 56]):
        st += silk(x - 1.97, 38.5 if i < 5 else 55.5, "K")
    for x, y, t, b in [
        (45.0, 14.7, "+", 1),
        (2.1, 29.35, "K", 0),
        (3, 12.45, "K", 0),
    ]:
        st += silk(x, y, t, 1, b)
    save(".kicad_pcb", st + ")")
    save(
        ".kicad_pro",
        json.dumps(
            dict(
                board={
                    "design_settings": {
                        "rules": {
                            "min_clearance": 0.15,
                            "min_track_width": 0.15,
                            "min_via_diameter": VIA_DIAMETER,
                            "min_through_hole_diameter": VIA_DRILL,
                            "min_via_annular_width": 0.15,
                            "min_copper_edge_clearance": 0.3,
                            "min_hole_clearance": 0.2,
                            "min_hole_to_hole": 0.25,
                            "min_silk_clearance": 0.15,
                            "min_text_height": 1.0,
                            "min_text_thickness": 0.15,
                        }
                    }
                },
                meta={"filename": "RigSwitch.kicad_pro", "version": 1},
                net_settings={
                    "classes": [
                        dict(
                            name="Default",
                            clearance=0.15,
                            track_width=0.18,
                            via_diameter=VIA_DIAMETER,
                            via_drill=VIA_DRILL,
                        )
                    ],
                    "meta": {"version": 3},
                },
            ),
            indent=2,
        ),
    )


pcb()


def schematic():
    def effects(h=1.1, pos="", hide=False):
        return (
            f"(effects (font (size {h} {h})) "
            + (f"(justify {pos})" if pos else "")
            + (" (hide yes)" if hide else "")
            + ")"
        )

    def prop(k, v, x, y, hide=False):
        return f'(property "{k}" "{v}" (at {xy(x, y)} 0) {effects(1.15, hide=hide)})'

    sheets = []
    symbols = []
    used = set()

    def note(x, y, t, h=1.4):
        sheets.append(
            f'(text "{t}" (exclude_from_sim no) (at {xy(x, y)} 0) {effects(h, "left")} (uuid "{uid(t)}"))'
        )

    def draw(ref, x, y):
        assert ref not in used, ref
        used.add(ref)
        a = parts[ref]
        pins = [p for p in a.pads if p.name != "PEG" and ref[0] != "H"]
        m = (len(pins) + 1) // 2
        wide = len(pins) > 4
        w = 11.43 if wide else 5.08
        h = max(2.54, 1.27 * m)
        intobom = "yes" if a.code else "no"
        sy = "RigSwitch:" + ref

        def props(x, y):
            return (
                prop("Reference", ref, x, y - h - 2.54)
                + prop("Value", a.val, x, y + h + 2.54)
                + prop("Footprint", a.fp, x, y, True)
                + prop(
                    "Datasheet",
                    "https://jlcpcb.com/partdetail/C" + str(a.code) if a.code else "",
                    x,
                    y,
                    True,
                )
                + (prop("LCSC", "C" + str(a.code), x, y, True) if a.code else "")
            )

        u = (
            f'(symbol "{sy}" (pin_names (offset .75)) (exclude_from_sim no) (in_bom {intobom}) (on_board yes) '
            + props(0, 0)
        )
        u += f'(symbol "{ref}_0_1" (rectangle (start {xy(-w, h)}) (end {xy(w, -h)}) (stroke (width .254) (type default)) (fill (type background))))'
        u += f'(symbol "{ref}_1_1"'
        ids = ""
        for i, p in enumerate(pins):
            right = i >= m
            sign = 1 if right else -1
            dx = sign * (w + 3.81)
            dy = h - 1.27 - 2.54 * (i % m)
            ang = 180 if right else 0
            kind = "passive"
            if p.net and ref.startswith("U"):
                if p.name in [
                    "VDD5",
                    "VDD3",
                    "GND",
                    "EP",
                    "VCC",
                    "VCC_IO",
                    "VIN",
                    "VS",
                ]:
                    kind = "power_in"
                if p.name in [
                    "DIAG",
                    "Y",
                    "5VOUT",
                    "OB1",
                    "OB2",
                    "OA1",
                    "OA2",
                    "CPO",
                    "SW",
                ]:
                    kind = "output"
                if p.name in [
                    "ENN",
                    "STEP",
                    "DIR",
                    "FB",
                    "CPI",
                    "STDBY",
                    "CLK",
                    "A",
                    "B",
                    "A0",
                    "A1",
                    "A2",
                    "MS1",
                    "MS2",
                    "SPREAD",
                    "EN",
                ]:
                    kind = "input"
                if p.name in ["SDA", "SCL", "PDN_UART"] or p.name.startswith(
                    ("IO", "P0", "P1")
                ):
                    kind = "bidirectional"
            if ref == "U4" and p.name == "INT":
                kind = "open_collector"
            if ref in ("D7", "U5") and p.name in ("K", "SW"):
                kind = "power_out"
            if p.net == G and ref == "J1":
                kind = "power_out"
            if p.net == V and ref == "L1":
                kind = "power_out"
            pn = p.name if p.name != p.num else "~"
            u += f'\n(pin {kind} line (at {xy(dx, dy)} {ang}) (length 3.81) (name "{pn}" {effects(0.95)}) (number "{p.num}" {effects(0.9)}))'
            ids += f'(pin "{p.num}" (uuid "{uid(ref + "." + p.num)}"))'
            ax, ay = x + dx, y - dy
            if not p.net or p.net.startswith("unconnected-"):
                sheets.append(
                    f'(no_connect (at {xy(ax, ay)}) (uuid "{uid(ref + "nc" + p.num)}"))'
                )
            else:
                bx = ax + sign * 3.81
                sheets.append(
                    f'(wire (pts (xy {xy(ax, ay)}) (xy {xy(bx, ay)})) (stroke (width 0) (type default)) (uuid "{uid(ref + "w" + p.num)}"))'
                )
                sheets.append(
                    f'(global_label "{p.net}" (shape bidirectional) (at {xy(bx, ay)} {180 - ang}) {effects(0.95, "left" if right else "right")} (uuid "{uid(ref + "l" + p.num)}"))'
                )
        symbols.append(u + "))")
        sheets.append(
            f'(symbol (lib_id "{sy}") (at {xy(x, y)} 0) (unit 1) (exclude_from_sim no) (in_bom {intobom}) (on_board yes) (uuid "{uid(ref)}") '
            + props(x, y)
            + ids
            + f'(instances (project "RigSwitch" (path "/{root}" (reference "{ref}") (unit 1)))))'
        )

    note(17.78, 22.86, "RIGSWITCH     /     A5.8      +      ANTENNA SELECTOR", 3.8)
    note(
        17.78,
        31.75,
        "12–13.8 V DC     •     3.3 V logic     •     AS5600   0x36     •     TCA9555   0x20     •     Engineering review only",
        1.7,
    )

    def block(col, row, name, groups):
        x = 15.24 + col * 190.5
        y = 40.64 + row * 113.03
        note(x, y + 4, name, 1.9)
        sheets.append(
            f'(polyline (pts (xy {xy(x, y + 8)}) (xy {xy(x + 180, y + 8)})) (stroke (width .45) (type default)) (fill (type none)) (uuid "{uid(name)}"))'
        )
        for k, s in enumerate(groups):
            cursor = y + 11.43
            for ref in s.split():
                height = max(15.24, 2.54 * math.ceil(len(parts[ref].pads) / 2) + 10.16)
                draw(ref, x + 30.48 + k * 59.69, cursor + height / 2)
                cursor += height
            assert cursor - y <= 114, (name, cursor - y)

    block(
        0,
        0,
        "01    Supply and input protection",
        ["J1 F1 D7 D8 C17 C18", "U5 C19 L1 C20 C21", "R27 R28 C22 C23 C28"],
    )
    block(
        1,
        0,
        "02    ESP32-C3   /   boot and radio",
        ["U2 C2 C3", "R1 C4 R2 R3 R4", "R5 R6 R8 R29 R30 C29"],
    )
    block(
        2,
        0,
        "03    Motor driver   /   UART",
        ["U3 J3 R13", "R9 R10 C5 C6 C7 C8", "C9 C10 C11 C12 R11 R12"],
    )
    block(
        0,
        1,
        "04    Service interface   /   USB data only",
        ["J2 R16 R17", "U6 C16 R18 R19", "TP1 TP2 TP3 TP4 TP5 TP6"],
    )
    block(1, 1, "05    Encoder and panel bus", ["U1 C1 TP7", "U4 C15", "H1 H2 H3 H4"])
    block(
        2,
        1,
        "06    UART0 3V3 and production probes",
        ["TP8 TP11", "TP9 TP12", "TP10 TP13 TP14"],
    )
    for i in range(3):
        a, b = 2 * i + 1, 2 * i + 2
        block(
            i,
            2,
            f"0{7 + i}    Key and indicator   /   {a} + "
            + (str(b) if b != 6 else "CAL"),
            [f"SW{a} SW{b}", f"D{a} D{b}", f"R{20 + a} R{20 + b}"],
        )
    note(
        16,
        344,
        "TCA9555 at 0x20. Set 03=FF before 07=C0. Keys active low. GPIO0 controls ENN. R13 holds ENN high at reset.",
        1.65,
    )
    note(
        16,
        354,
        "UART0 recovery. TP8 RX, TP9 TX, TP10 GND. Use 3.3 V logic and cross RX/TX. TP5 MR is the motor bus.",
        1.65,
    )
    note(
        16,
        364,
        "Flash with DC applied and J3 disconnected. Hold BT low across RESET for recovery. Verify motor current before coupling the selector.",
        1.65,
    )
    assert set(parts) == used, set(parts) - used
    save(
        ".kicad_sch",
        f'(kicad_sch (version 20231120) (generator "eeschema") (uuid "{root}") (paper "A2") {title}\n(lib_symbols\n'
        + "\n".join(symbols)
        + ")\n"
        + "\n".join(sheets)
        + '\n(sheet_instances (path "/" (page "1"))))',
    )
    save(
        ".kicad_sym",
        '(kicad_symbol_lib (version 20231120) (generator "kicad_symbol_editor")\n'
        + "\n".join(s.replace('symbol "RigSwitch:', 'symbol "') for s in symbols)
        + ")",
    )
    Path("sym-lib-table").write_text(
        '(sym_lib_table (version 7) (lib (name "RigSwitch")(type "KiCad")(uri "${KIPRJMOD}/RigSwitch.kicad_sym")(options "")(descr "A5")))\n'
    )


schematic()
