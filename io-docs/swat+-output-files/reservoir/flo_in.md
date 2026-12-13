---
description: "Flow into the reservoir"
---

# flo_in

**Code reference:** `res_in_d(j)%flo` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L34)).

Flow into the reservoir.

**Unit:** m3.

Routed inflow water volume for an operating reservoir (excluding direct precipitation, GWFlow inflow, and allocation returns). Monthly and yearly rows sum completed months, and average annual divides yearly inflow volumes by `time%yrs_prt`. Basin rows sum reservoir inflows, so a transfer routed through more than one reservoir can contribute at each reservoir. [Reported inflow](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_control.f90#L253-L254), [Individual periods](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/reservoir_output.f90#L29-L85), [Basin aggregation](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_reservoir_output.f90#L23-L98)

[Back to the output table](README.md).
