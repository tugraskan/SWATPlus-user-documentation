---
description: "Nitrate nitrogen entering the reservoir"
---

# no3_in

**Code reference:** `res_in_d(j)%no3` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L38)).

Nitrate nitrogen in the routed incoming hydrograph for an operating reservoir. GWFlow nitrate additions and allocation returns go directly to storage. [Reported inflow](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/res_control.f90#L253-L254), [Nutrient block details](README.md#what-the-nutrient-blocks-include).

**Unit:** kg N.

Monthly and yearly records sum daily values. The average-annual record divides the accumulated values by the number of printed years.

[Back to the output table](README.md).
