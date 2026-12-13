---
description: "Outgoing nitrate nitrogen"
---

# no3_out

**Code reference:** `wet_out_d(j)%no3` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L38)).

Nitrate exported with wetland water release after nutrient settling. The routine skips the nitrate export calculation when the remaining wetland volume falls below `1.e-6` m³, even if the release has a positive water volume. [Nutrient block details](README.md#what-the-nutrient-blocks-include).

**Unit:** kg N.

Monthly and yearly rows sum daily masses. The average-annual row divides the accumulated mass by the number of printed years.

[Back to the output table](README.md).
