#!/bin/sh
# SPDX-License-Identifier: CERN-OHL-S-2.0
set -eu
cd "$(dirname "$0")"
kc=${KICAD_CLI:-kicad-cli}
build=${1:-build}
mkdir -p "$build/gerbers" "$build/validation"
python3 check.py
python3 assembly.py
"$kc" version > "$build/validation/version.txt"
"$kc" sch erc --exit-code-violations -o "$build/validation/ERC.txt" RigSwitch.kicad_sch
"$kc" pcb drc --refill-zones --schematic-parity --exit-code-violations -o "$build/validation/DRC.txt" RigSwitch.kicad_pcb
"$kc" sch export pdf -o "$build/RigSwitch-A5-Schematic.pdf" RigSwitch.kicad_sch
# Do not rewrite editable sources as a side effect of filling the zones.
cp RigSwitch.kicad_pcb RigSwitch.kicad_pro "$build/"
"$kc" pcb drc --refill-zones --save-board --severity-error --exit-code-violations -o "$build/validation/fill.txt" "$build/RigSwitch.kicad_pcb"
"$kc" pcb export gerbers --layers 'F.Cu,In1.Cu,In2.Cu,B.Cu,F.Mask,B.Mask,F.Paste,B.Paste,F.Silkscreen,B.Silkscreen,Edge.Cuts' --use-drill-file-origin --check-zones -o "$build/gerbers/" "$build/RigSwitch.kicad_pcb"
"$kc" pcb export drill --drill-origin plot --excellon-separate-th --excellon-oval-format route -o "$build/gerbers/" "$build/RigSwitch.kicad_pcb"
python3 handoff.py "$build"
