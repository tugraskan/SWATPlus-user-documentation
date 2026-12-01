---
description: "Nitrate nitrogen storage in the reservoir"
---

# no3_stor

**Code reference:** `res(j)%no3` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L36)).

Nitrate nitrogen remaining in the reservoir on the reporting date. GWFlow exchange, allocation transfers, irrigation withdrawals, soluble N settling (`nsolr`, `soln_stl_fr`), release export, and low-volume resets (`wbody%flo < 1.e-6`) can all change this mass. [Nutrient settling and export](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_nutrient.f90#L35-L140), [GWFlow solutes](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_reservoir.f90#L118-L171), [Nutrient block details](README.md#what-the-nutrient-blocks-include).

**Unit:** kg N.

The writer reports the current storage in all four periods.

[Back to the output table](README.md).
