---
description: "Groundwater balance residual relative to ending storage"
---

# error

**Code reference:** `mass_error` ([calculation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L863-L866)).

The daily percentage diagnostic is computed in m3 before the m3-to-mm conversion ([`gwflow_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L863-L866)):

$$\text{error} = 100 \times \left(1 - \frac{V_{\text{bef}} + \sum F_{\text{signed}}}{V_{\text{aft}}}\right)$$

where:
- $\text{error}$ is the printed residual (`%`)
- $V_{\text{bef}}$ is `vbef_grid`, active-cell groundwater storage at the before-solution checkpoint (`m3`)
- $V_{\text{aft}}$ is `vaft_grid`, active-cell groundwater storage at the end of the day (`m3`)
- $\sum F_{\text{signed}}$ is the sum of the 18 active-cell signed flux terms (`recharge`, `gw_et`, `gw_sw`, `sw_gw`, `sat_excess`, `soil`, `lateral`, `boundary`, `pump_allo`, `pump_ext`, `tile`, `reservoir`, `wetland`, `canal`, `floodplain`, `pond`, `phytorem`) (`m3`); `pump_def` is excluded because unmet demand is not water actually withdrawn (and in SWAT+ `dev` `aa4179fe` both `pump_allo` and `pump_def` are always `0` because `gwflow_pump_allo` is uncalled)

**Unit:** %.

Channel exchange changes cell head and storage directly before `vbef` is computed, yet the formula still adds `gw_sw` and `sw_gw` while the lateral solver excludes both from its source/sink sum ([channel exchange](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_channel_exch.f90#L102-L105); [solver source/sink sum](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_simulate.f90#L217-L221)). This timing makes `error` nonzero whenever channel–groundwater exchange occurs.

The expression has no zero-denominator guard; its percentage is undefined when `vaft` is zero. Its numerical behavior also depends on the source checkpoints and flux diagnostics described in the [daily schema](daily-basin-water-balance.md).

This field appears only in the daily basin file. It is not an additional water flux or a longer-period balance-error column.

[Back to the daily basin water-balance schema](daily-basin-water-balance.md).
