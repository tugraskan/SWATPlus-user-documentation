---
description: "Groundwater balance residual relative to ending storage"
---

# error

**Code reference:** `mass_error` ([calculation](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L811-L814)).

The daily percentage diagnostic is computed in m3 before the m3-to-mm conversion ([`gwflow_output.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L811-L814)):

$$\text{error} = 100 \times \left(1 - \frac{V_{\text{bef}} + \sum F_{\text{signed}}}{V_{\text{aft}}}\right)$$

where:
- $\text{error}$ is the printed residual (`%`)
- $V_{\text{bef}}$ is `vbef_grid`, active-cell groundwater storage at the before-solution checkpoint (`m3`)
- $V_{\text{aft}}$ is `vaft_grid`, active-cell groundwater storage at the end of the day (`m3`)
- $\sum F_{\text{signed}}$ is the sum of the 17 active-cell signed flux terms (`recharge`, `gw_et`, `gw_sw`, `sw_gw`, `sat_excess`, `soil`, `lateral`, `boundary`, `pump_allo`, `pump_ext`, `tile`, `reservoir`, `wetland`, `canal`, `floodplain`, `pond`, `phreat`) (`m3`); `pump_def` is excluded because unmet demand is not water actually withdrawn (and in SWAT+ dev `9ad57fee` both `pump_allo` and `pump_def` are always `0` because `gwflow_pump_allo` is uncalled)

**Unit:** %.

In SWAT+ dev (`9ad57fee`), channel exchange no longer changes cell head directly. Its volumes are added to each cell's daily source/sink total with the other exchanges, so they enter the head solution after `vbef` is taken, as the formula assumes ([solver source/sink sum](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_simulate.f90#L201-L210); [channel exchange](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_channel_exch.f90#L91-L106)). Before dev commit 14bb35b (including `aa4179fe`), channel exchange changed heads before `vbef` and was left out of the solver sum, so `error` was nonzero whenever channel–groundwater exchange occurred.

The expression has no zero-denominator guard; its percentage is undefined when `vaft` is zero. Its numerical behavior also depends on the source checkpoints and flux diagnostics described in the [daily schema](daily-basin-water-balance.md).

This field appears only in the daily basin file. It is not an additional water flux or a longer-period balance-error column.

[Back to the daily basin water-balance schema](daily-basin-water-balance.md).
