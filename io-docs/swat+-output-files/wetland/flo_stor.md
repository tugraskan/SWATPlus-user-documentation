---
description: "Water stored in the wetland"
---

# flo_stor

**Code reference:** `wet(j)%flo` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L32)).

Water stored in the wetland.

**Unit:** m3.

The writer prints the current `wet(j)%flo` snapshot for every interval, including the average-annual row at simulation end. Daily volume reflects precipitation, irrigation, evaporation, seepage, outflow, overbank/GWFlow inflows, unscaled HRU surface runon, and any soil saturation excess returned when `weir_hgt >= 0.001` m. [Daily and longer-period records](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/wetland_output.f90#L20-L87), [Storage balance](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/wetland_control.f90#L77-L192), [Soil saturation return](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/swr_satexcess.f90#L88-L90)

[Back to the output table](README.md).
