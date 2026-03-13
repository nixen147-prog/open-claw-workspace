# NAD 7240PE - Power Envelope Analysis

## Circuit Topology: Power Envelope (PE)
- **Design:** Dual-rail switching power supply (Class G/H).
- **Function:** Detects transients and switches from low-voltage (~30V) to high-voltage (~60V) rails.
- **Dynamic Headroom:** +6dB IHF (Up to 160W peaks into 8Ω).

## Critical Calibration (Manual Reference)
1. **DC Offset:** Adjust VR401 (L) / VR402 (R) for 0V ± 30mV at speaker terminals.
2. **Bias (Idling Current):** Adjust VR403 (L) / VR404 (R) for 26-30mV across R471/R472 (1Ω resistors).

## Fault-Finding Targets (Why PE fails)
- **High-speed switching transistors:** Check for open-circuit failure.
- **PE Control Loop:** Inspect electrolytic capacitors in the sensing stage.
- **Soft Clipping:** Verify toggle switch (rear panel) is functioning; it interacts with the PE limiter.
