---
description: "Summed carbonaceous BOD load across element hydrograph slots (ru_*%cbod)"
---

# cbod

**Code reference:** `hyd_output%cbod` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L41); [`ru_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_control.f90#L120-L149); [`ru_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_output.f90#L19-L63)).

`cbod` reports the summed carbonaceous biochemical oxygen demand load (`kg`, `kg/yr` in `ru_aa`) across the routing unit's elements and hydrograph slots.

For full HRUs, [`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_hyds.f90#L76-L81) computes surface slot `3` as `cbodu(j) / (1000. * hd(3)%flo)` when `hd(3)%flo > 0.01` (or `0.` otherwise) and [`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_hyds.f90#L166-L169) copies it into total slot `1` (slots `2`, `4`, and `5` are `0.`). Summing all slots in [`ru_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_control.f90#L120-L149) doubles the full-HRU load (when `frac >= 0.99999`, or `0.` when `frac < 0.99999` because `da_km2 = 0.`). `hru_lte` elements do not populate `cbod` (`0.`, [`hru_lte_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_lte_control.f90#L429-L448)).

Daily values are summed into `ru_mon` and `ru_yr` (omitting trailing partial-month days at simulation end), and `ru_aa` divides the multi-year total by `time%yrs_prt` ([`ru_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_output.f90#L32-L63)).

[Back to the output table](README.md).
