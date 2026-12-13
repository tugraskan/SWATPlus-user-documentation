---
description: "Incoming water volume"
---

# flo_in

**Code reference:** `wet_in_d(j)%flo` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L34)).

Incoming water volume.

**Unit:** m3 (`m3/d` in `wetland_mon`, labeled `m^3` in headers).

Monthly output gives the average daily incoming volume in m3 per day. The yearly row sums completed monthly totals in m3, and average annual divides the yearly totals by `time%yrs_prt`. Routed HRU surface/tile runon (`hin_sur` + `hin_til`) is converted to mm by `command` before `hru_control` adds it unscaled to `wet_in_d(j)%flo`; linked-channel overbank inflow and GWFlow groundwater inflow add in m3, while irrigation water is added only to `wet(j)%flo`. [Per-area runon conversion](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/command.f90#L266-L274), [HRU runon](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_control.f90#L273-L278), [Channel overbank inflow](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/sd_channel_sediment3.f90#L181-L199), [Groundwater inflow](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_wetland.f90#L142), [Inflow write](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/wetland_control.f90#L271-L274), [Period calculation](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/wetland_output.f90#L37-L82)

[Back to the output table](README.md).
