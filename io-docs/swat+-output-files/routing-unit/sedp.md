---
description: "Summed sediment-bound phosphorus load across element hydrograph slots (ru_*%sedp)"
---

# sedp

**Code reference:** `hyd_output%sedp` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L35); [`ru_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_control.f90#L120-L149); [`ru_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_output.f90#L19-L63)).

`sedp` reports the summed sediment-bound phosphorus mass (`kg P`, `kg P/yr` in `ru_aa`) across the routing unit's elements and hydrograph slots.

For full HRUs, [`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_hyds.f90#L69-L169) sets surface slot `3` to `(sedorgp(j) + sedminpa(j) + sedminps(j)) * area_ha` and copies it into total slot `1` (slots `2`, `4`, and `5` are `0.`). Summing all slots in [`ru_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_control.f90#L120-L149) doubles the full-HRU load (when `frac >= 0.99999`, or `0.` when `frac < 0.99999` because `da_km2 = 0.`). `hru_lte` elements do not populate `sedp` (`0.`, [`hru_lte_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_lte_control.f90#L429-L448)).

Daily values are summed into `ru_mon` and `ru_yr` (omitting trailing partial-month days at simulation end), and `ru_aa` divides the multi-year total by `time%yrs_prt` ([`ru_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_output.f90#L32-L63)).

[Back to the output table](README.md).
