---
description: "Flow-weighted water temperature (hyd_output%temp) printed under header null"
---

# null

**Code reference:** `hyd_output%temp` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L49); [`hyd_hdr%temp`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L564); [`hyd_hdr_units%temp`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L926); [`ru_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_output.f90#L19-L63)).

`null` is the printed column heading (`hyd_hdr%temp = "           null"`) for the 24th output field in `ru_*` files, which actually writes the numeric water temperature `hyd_output%temp` in `deg C` (`degc` in `hyd_hdr_units%temp`, `confirmed by run (aa4179fe)`).

For full HRUs, [`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_hyds.f90#L65-L169) assigns surface runoff temperature `5 + 0.75 * w%tave` only to surface slot `3` (copied to total slot `1`), while slots `2` (recharge), `4` (lateral), and `5` (tile) keep `temp = 0.`. For `hru_lte` elements, [`hru_lte_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_lte_control.f90#L429) sets `hd(1)%temp = 5 + 0.75 * w%tave`.

Whenever [`ru_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_control.f90#L120-L149) sums slots `1..nhyds` across elements, or [`ru_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_output.f90#L19-L63) accumulates daily records into monthly, yearly, and multi-year totals, [`hydout_add`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L1361) combines water temperature by volume weighting while [`hydout_div_const`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L1499) leaves temperature unchanged when `ru_aa` divides by `time%yrs_prt`:

$$
T_{\text{sum}} = \frac{T_1 V_1 + T_2 V_2}{V_1 + V_2} \quad \text{when } V_1 + V_2 > 0
$$

where $T_{\text{sum}}$ is the combined temperature ($\text{deg C}$), $T_1, T_2$ are component temperatures ($\text{deg C}$), and $V_1, V_2$ are the corresponding water volumes (`flo`, $\text{m}^3$). Because full-HRU lateral, tile, and recharge slots carry `temp = 0.` with positive `flo`, summing all slots in [`ru_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_control.f90#L149) dilutes `ru_*` temperature relative to surface runoff temperature.

[Back to the output table](README.md).
