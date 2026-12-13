---
description: "Incoming soluble phosphorus"
---

# solp_in

**Code reference:** `wet_in_d(j)%solp` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L39)).

Routed soluble phosphorus in the daily inflow record. This can include routed HRU surface/tile runon (added unscaled in kg/ha from per-area `hin_sur` and `hin_til`), linked-channel floodplain overbank inflow, and GWFlow groundwater inflow when GWFlow solute simulation is active. [Nutrient block details](README.md#what-the-nutrient-blocks-include).

**Unit:** kg P.

Monthly and yearly rows sum daily masses (omitting a final partial month from yearly totals). The average-annual row divides the accumulated yearly mass by `time%yrs_prt`. [Reporting periods](README.md#how-to-read-the-reporting-periods)

[Back to the output table](README.md).
