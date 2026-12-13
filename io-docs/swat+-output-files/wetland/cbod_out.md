---
description: "Carbonaceous biochemical oxygen demand slot, left at zero by the wetland controller"
---

# cbod_out

**Code reference:** `wet_out_d(j)%cbod` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L43)).

The wetland starts its carbonaceous biochemical oxygen demand outflow slot at zero and leaves it at zero. [Outflow initialization](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/wetland_control.f90#L62), [Export assignments](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_nutrient.f90#L119-L137)

**Unit:** kg.

Monthly and yearly rows sum daily masses. The average-annual row divides the accumulated mass by the number of printed years.

[Back to the output table](README.md).
