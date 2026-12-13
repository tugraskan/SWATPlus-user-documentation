---
description: "Soluble phosphorus storage in the reservoir"
---

# solp_stor

**Code reference:** `res(j)%solp` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L39)).

Soluble phosphorus remaining in the reservoir on the reporting date. GWFlow exchange, allocation transfers, irrigation withdrawals, soluble P settling (`psolr`, `solp_stl_fr`), release export, and low-volume resets (`wbody%flo < 1.e-6`) can all change this mass. [Nutrient settling and export](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_nutrient.f90#L35-L143), [GWFlow solutes](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_reservoir.f90#L117-L174), [Nutrient block details](README.md#what-the-nutrient-blocks-include).

**Unit:** kg P.

The writer reports the current storage in all four periods.

[Back to the output table](README.md).
