---
description: "Outgoing water volume"
---

# flo_out

**Code reference:** `wet_out_d(j)%flo` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L34)).

Outgoing water volume.

**Unit:** m3 (`m3/d` in `wetland_mon`, labeled `m^3` in headers).

Monthly output gives the average daily outgoing volume in m3 per day. The yearly row sums completed monthly totals in m3, and average annual divides the yearly totals by `time%yrs_prt`. Paddy discharge uses a weir release routine, while other wetlands use the configured decision table. Post-controller soil saturation excess added to `ht2%flo` when `weir_hgt < 0.001` m is excluded from `wet_out_d(j)%flo`. [Period calculation](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/wetland_output.f90#L37-L82), [Release paths](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/wetland_control.f90#L179-L193), [Soil saturation excess](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/swr_satexcess.f90#L85-L87)

[Back to the output table](README.md).
