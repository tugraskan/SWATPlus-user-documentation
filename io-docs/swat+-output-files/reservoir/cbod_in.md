---
description: "Carbonaceous Biochemical Oxygen Demand entering the reservoir"
---

# cbod_in

**Code reference:** `res_in_d(j)%cbod` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L43)).

Carbonaceous biochemical oxygen demand measured as mass in the routed incoming hydrograph for an operating reservoir. Water delivered directly by allocation enters storage through a separate record. [Inflow and storage](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/res_control.f90#L39-L64), [Reported inflow](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/res_control.f90#L252-L263), [Allocation delivery](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/wallo_pou_deliv.f90#L108-L110)

**Unit:** kg.

Monthly and yearly records sum the daily loads. The average-annual record divides the accumulated loads by the number of printed years. See [oxygen and temperature values](README.md#oxygen-and-temperature-values).

[Back to the output table](README.md).
