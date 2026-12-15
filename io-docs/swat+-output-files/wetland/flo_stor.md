---
description: "Water stored in the wetland"
---

# flo_stor

**Code reference:** `wet(j)%flo` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L34)).

Water stored in the wetland.

**Unit:** m3.

The writer prints the current `wet(j)%flo` snapshot for every interval, including the average-annual row at simulation end. Daily volume reflects precipitation, irrigation, evaporation, seepage, outflow, overbank/GWFlow inflows, unscaled HRU surface runon, and any soil saturation excess returned when `weir_hgt >= 0.001` m. [Daily and longer-period records](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/wetland_output.f90#L20-L87), [Storage balance](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/wetland_control.f90#L77-L192), [Soil saturation return](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/swr_satexcess.f90#L88-L90)

[Back to the output table](README.md).
