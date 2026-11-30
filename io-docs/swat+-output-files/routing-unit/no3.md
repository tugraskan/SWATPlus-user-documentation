---
description: "Summed nitrate-nitrogen load across element hydrograph slots (ru_*%no3)"
---

# no3

**Code reference:** `hyd_output%no3` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L36); [`ru_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_control.f90#L120-L149); [`ru_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_output.f90#L19-L63)).

`no3` reports the summed nitrate-nitrogen mass (`kg N`, `kg N/yr` in `ru_aa`) across the routing unit's elements and hydrograph slots.

For full HRUs, [`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_hyds.f90#L71-L169) assigns `surqno3` to slot `3`, recharge `percn` to slot `2`, `latno3` to slot `4`, `tileno3` to slot `5`, and `hd(3) + hd(4) + hd(5)` to total slot `1` (all scaled by `area_ha`). Because [`ru_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_control.f90#L120-L149) sums all slots `1..5` into `ru_d(iru)`, each full HRU contributes:

$$
M_{\text{no3,hru}} = \text{ef} \left[ 2 \, \text{dr} \left( M_{\text{sur}} + M_{\text{lat}} + M_{\text{tile}} \right) + M_{\text{rch}} \right]
$$

where $M_{\text{no3,hru}}$ is the daily HRU contribution to `ru_day%no3` ($\text{kg N}$), $\text{ef}$ is the element scaling factor (`0` if `frac < 0.99999` because `ru(iru)%da_km2` stays `0.`), $\text{dr}$ is the delivery ratio (`delrto`, bypassed for recharge slot `2`), and $M_{\text{sur}}$, $M_{\text{lat}}$, $M_{\text{tile}}$, and $M_{\text{rch}}$ are daily surface, lateral, tile, and recharge NO3-N loads ($\text{kg N}$). `hru_lte` elements do not populate `no3` (`0.`, [`hru_lte_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_lte_control.f90#L429-L448)).

Daily values are summed into `ru_mon` and `ru_yr` (omitting trailing partial-month days at simulation end), and `ru_aa` divides the multi-year total by `time%yrs_prt` ([`ru_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_output.f90#L32-L63)).

[Back to the output table](README.md).
