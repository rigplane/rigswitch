# A5.8 R1 engineering sample

17 December 2026. **Manufacturing hold.** No supplier placement approval, order, hardware test or flash for this revision. Keep the A5.7 R2 set separate.

Open RigSwitch.kicad_pro in KiCad 10. Check [interfaces](README.md), [standby](POWER.md), [placement](DFM.md#jlc-placement-review), [assembly](REVIEW.md#assembly-sequence) and [release gates](TODO.md). Use the [A5.7 R2 housing](fit/README.md) with the A5.8 board and matching [fixture images](bench/README.md). Leave J3 disconnected.

JLCPCB's response on the previous revision describes an order-stage engineering review. It does not approve this process or reserve parts. At an authorized submission, copy the exact process into PCBA Remarks and select Confirm Parts Placement and Review Before Payment. Obtain written confirmation of stack, capped vias and single reflow of U2 before release. Requote AS5600 for the actual lot separately. Do not infer quantity pricing from a prior preview.
