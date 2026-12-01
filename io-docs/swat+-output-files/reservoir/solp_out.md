---
description: "Soluble phosphorus leaving the reservoir"
---

# solp_out

**Code reference:** `res_out_d(j)%solp` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L37)).

Soluble phosphorus exported with the computed release (`res_out_d(j)%solp`). The nutrient routine leaves this field at `0.` when end-of-day storage is below `1.e-6` m³ or outflow is below `1.e-6` m³. It excludes mass removed by groundwater seepage, allocation withdrawals, or irrigation withdrawals. [Nutrient export](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_nutrient.f90#L35-L137), [Nutrient block details](README.md#what-the-nutrient-blocks-include).

**Unit:** kg P.

Monthly and yearly records sum daily values. The average-annual record divides the accumulated values by the number of printed years.

[Back to the output table](README.md).
