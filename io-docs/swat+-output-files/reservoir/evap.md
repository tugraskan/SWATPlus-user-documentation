---
description: "Evaporation from the reservoir surface"
---

# evap

**Code reference:** `res_wat_d(j)%evap` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/water_body_module.f90#L10)).

Evaporation from the reservoir surface.

**Unit:** m3.

Daily evaporation uses PET, the reservoir evaporation coefficient, and the surface area available before the end-of-day update. The controller limits the reported loss to the water available at that step. Monthly and yearly values are totals over completed months, and average annual divides the yearly totals by `time%yrs_prt`. [Daily calculation](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_control.f90#L169), [Storage limit](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_control.f90#L188-L192), [Period handling](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/reservoir_output.f90#L31-L85)

[Back to the output table](README.md).
