---
description: "Soluble phosphorus entering the reservoir"
---

# solp_in

**Code reference:** `res_in_d(j)%solp` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L39)).

Soluble phosphorus in the routed incoming hydrograph for an operating reservoir. GWFlow additions and allocation returns go directly to storage. [Reported inflow](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_control.f90#L253-L254), [Nutrient block details](README.md#what-the-nutrient-blocks-include).

**Unit:** kg P.

Monthly and yearly records sum daily values. The average-annual record divides the accumulated values by the number of printed years.

[Back to the output table](README.md).
