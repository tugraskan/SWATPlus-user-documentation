---
description: "Summed water volume across element hydrograph slots (ru_*%flo)"
---

# flo

**Code reference:** `hyd_output%flo` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L32); [`ru_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_control.f90#L120-L149); [`ru_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_output.f90#L19-L63)).

`flo` reports the summed water volume across all constituent elements and all hydrograph slots of a routing unit for the reporting period. Although [`hyd_hdr_units%flo`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L909) prints `m^3/s` in the header of both `.txt` and `.csv` files, the simulation stores volumes in `m^3` (`m^3/yr` in `ru_aa`) and performs no volume-to-rate conversion (`confirmed by run (aa4179fe)`).

For a full HRU element (`nhyds = 5`), [`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_hyds.f90#L66-L169) assigns surface runoff to slot `3`, recharge (`sepbtm`) to slot `2`, lateral flow to slot `4`, tile flow to slot `5`, and `hd(3) + hd(4) + hd(5)` to total slot `1`. Because [`ru_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_control.f90#L120-L149) sums all slots `1..5` into `ru_d(iru)`, each full HRU contributes:

$$
V_{\text{ru,hru}} = \text{ef} \left[ 2 \, \text{dr} \left( V_{\text{sur}} + V_{\text{lat}} + V_{\text{tile}} \right) + V_{\text{rch}} \right]
$$

where $V_{\text{ru,hru}}$ is the daily HRU contribution to `ru_day%flo` ($\text{m}^3$), $\text{ef}$ is the element scaling factor (`0` if `frac < 0.99999` because `ru(iru)%da_km2` stays `0.`), $\text{dr}$ is the delivery ratio (`delrto`, bypassed for recharge slot `2`), and $V_{\text{sur}}$, $V_{\text{lat}}$, $V_{\text{tile}}$, and $V_{\text{rch}}$ are daily surface, lateral, tile, and recharge water volumes ($\text{m}^3$). For `hru_lte` elements (`nhyds = 1`), only slot `1` exists (`hd(1)%flo`, [`hru_lte_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_lte_control.f90#L430)), so `flo` is not double-counted; `exc` elements are skipped (`0.`).

Daily `flo` values are summed into `ru_mon` and `ru_yr` (omitting any trailing partial month when a run ends mid-month), and `ru_aa` divides the multi-year total by `time%yrs_prt` ([`ru_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_output.f90#L32-L63)).

[Back to the output table](README.md).
