---
description: "Nitrate nitrogen stored in the aquifer"
---

# no3_st

**Code reference:** `aqu_d(iaq)%no3_st` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aquifer_module.f90#L44); [1-D calculation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L139-L170)).

Stored nitrate-nitrogen mass in the aquifer rather than water concentration. In the daily 1-D controller, nitrate storage adds incoming recharge (`no3_rchg`) and sequentially removes groundwater discharge (`no3_lat`), first-order loss (`no3_loss`), and deep seepage (`no3_seep`):

$$N_{\text{st},t} = N_{\text{st},t-1} + N_{\text{rchg},t} - N_{\text{lat},t} - N_{\text{loss},t} - N_{\text{seep},t}$$

where all terms are in `kg N/ha` under the daily controller's per-area convention (`aqu_d%no3_st`, `no3_rchg`, `no3_lat`, `no3_loss`, `no3_seep`).

**Unit:** kg N/ha in the daily convention; see mass-basis caveats below.

However, [`aqu_initial`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_initial.f90#L175-L176) and the `no3_init` branch in [`cal_parm_select`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cal_parm_select.f90#L940-L945) initialize `no3_st` from `10 * flo * area_ha * no3 / 1000` (whole-aquifer `kg` based on initial flow rather than `kg/ha` based on storage). In water allocation, [`wallo_canal`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/wallo_canal.f90#L44) adds hydrograph nitrate mass (`kg`) directly without dividing by area, and [`wallo_withdraw`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/wallo_withdraw.f90#L115-L123) scales `no3_st` by `(1 - rto)` before computing outgoing `no3` from the reduced state.

Monthly output divides the daily sum by the calendar month's day count; yearly output sums monthly means and divides by `12.` (giving equal weight to months rather than days); average-annual output divides accumulated yearly means by `time%yrs_prt` ([averaging](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aquifer_output.f90#L30-L68)). A final partial month is omitted from yearly and average-annual averages while still dividing by `12.`. Basin output weights by `aqu_prm(iaq)%area_ha / bsn%area_tot_ha` ([basin aggregation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_aquifer_output.f90#L19-L22)).

[Back to the output table](README.md).
