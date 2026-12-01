---
description: "Nitrate nitrogen leaving the reservoir"
---

# no3_out

**Code reference:** `res_out_d(j)%no3` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L36)).

Nitrate nitrogen exported with the computed release (`res_out_d(j)%no3`). The nutrient routine skips export and leaves this field at `0.` when end-of-day storage is below `1.e-6` m³ or outflow is below `1.e-6` m³. Groundwater seepage, allocation withdrawals, and irrigation withdrawals have separate paths. [Nutrient export](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_nutrient.f90#L35-L137), [Nutrient block details](README.md#what-the-nutrient-blocks-include).

**Unit:** kg N.

Monthly and yearly records sum daily values. The average-annual record divides the accumulated values by the number of printed years.

[Back to the output table](README.md).
