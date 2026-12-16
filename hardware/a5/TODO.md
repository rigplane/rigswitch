# A5.3 release gates

- [x] Revise key patterns and component labels, run local ERC, DRC, parity and Gerber checks. See [DFM](DFM.md).
- [x] Match all 36 BOM groups and reimport the corrected placement file for both faces.
- [ ] Review USB return paths, 90 Ω pair geometry, service recovery and antenna clearance before fabrication. See [risk review](REVIEW.md).
- [ ] Confirm J1 barrel opening faces out, verify J3/J4 keying, test USB and DC plug fit and confirm component orientations on final manufacturing drawings.
- [ ] Compare every package and polarity with supplier drawings and JLC preview. Audit the RF cutout, USB pair and thermal paths.
- [ ] Validate the harness, actuator height, indicator windows and mechanical gauge.
- [ ] Implement the disabled-by-default UART motion target. The [panel-only test](bench/README.md) has no motion code.
- [ ] Resolve U1 supply for the actual batch. Recheck all JLC quantities and manual welds.
- [ ] Pass the unloaded, interlock and coupled tests in [README](README.md). Verify independent transmitter inhibition.
- [ ] Check via fill/capping, solder voids, surge clamp, VS waveforms and shunt returns at load.
- [ ] Verify actual motor winding pairs and cable fit using [MOTORS.md](MOTORS.md). Compare breakaway force to running torque with at least a 2× margin.
- [ ] Test monitor faults and brownouts with J4 disconnected and the driver unloaded. Confirm independent TX inhibition and cable strain relief.
