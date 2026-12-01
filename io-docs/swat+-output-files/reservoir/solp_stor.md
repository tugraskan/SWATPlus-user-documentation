---
description: "Soluble phosphorus storage in the reservoir"
---

# solp_stor

**Code reference:** `res(j)%solp` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L37)).

Soluble phosphorus remaining in the reservoir on the reporting date. GWFlow exchange, allocation transfers, irrigation withdrawals, soluble P settling (`psolr`, `solp_stl_fr`), release export, and low-volume resets (`wbody%flo < 1.e-6`) can all change this mass. [Nutrient settling and export](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_nutrient.f90#L35-L143), [GWFlow solutes](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_reservoir.f90#L119-L176), [Nutrient block details](README.md#what-the-nutrient-blocks-include).

**Unit:** kg P.

The writer reports the current storage in all four periods.

[Back to the output table](README.md).
