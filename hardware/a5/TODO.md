# A5.8 release gates

- [x] Reroute C3, QFN bridge, USB and boot straps, run local ERC, DRC, parity and Gerber checks. See [DFM](DFM.md).
- [ ] Repeat JLCPCB placement and availability checks for all 74 A5.8 positions. The A5.7 result applies only to that build.
- [ ] Complete the [standby tests](POWER.md), including GPIO2/8 boot, VREF decay, ENN sequencing, GPIO5 wake and measured input energy.
- [ ] Validate the external protected 3S source, plug polarity, low voltage handling, battery telemetry and thermal limits under load.
- [x] Cross-check J1 terminals against the XUNPU drawing, library symbol and plated slots. See [pin mapping](REVIEW.md#j1-orientation).
- [x] Correct stack and finish, flag four U3 vias, check the two stencil groups and relieve the USB opening in the lid.
- [ ] Obtain factory confirmation of the [assembly sequence](REVIEW.md#assembly-sequence). Verify J1 with a plug and verify C12 polarity on a sample.
- [x] Revise USB geometry and local return plane, expose UART0, check J1 slot and net mapping, add feed-forward compensation.
- [ ] Confirm actual stack and USB impedance, jack direction with assembler, J3 keying and clearance with real plugs.
- [ ] Compare every package and polarity with supplier drawings and JLC preview. Audit the RF cutout, USB pair and thermal paths.
- [ ] Validate the harness, actuator height, indicator windows and mechanical gauge.
- [ ] Implement the disabled-by-default UART motion target. The [station test](bench/README.md) has no motion code.
- [ ] Measure fixture repeatability, magnet clearance, case retention, key travel and hands-on assembly time. Record failed cycles and rework.
- [ ] Resolve U1 supply for the actual batch. Recheck all JLC quantities and manual welds.
- [ ] Pass the unloaded, driver enable and coupled tests in [README](README.md).
- [ ] Check via fill/capping, solder voids, surge clamp, VS waveforms and shunt returns at load.
- [ ] Verify actual motor winding pairs and cable fit using [MOTORS.md](MOTORS.md). Compare breakaway force to running torque with at least a 2× margin.
- [ ] Check ENN on reset and brownout, UART0 bootloader, 3.3 V load steps, RF noise and antenna clearance.
