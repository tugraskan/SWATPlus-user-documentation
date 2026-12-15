---
description: "Water stored in the aquifer"
---

# stor

**Code reference:** `aqu_d(iaq)%stor` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/aquifer_module.f90#L40); [1-D calculation](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/aqu_1d_control.f90#L98-L134)).

Water stored in the aquifer as an equivalent depth over aquifer area. Each day, the 1-D controller adds recharge and sequentially subtracts groundwater flow, seepage, and revap (each capped by remaining storage):

$$S_t = S_{t-1} + R_t - Q_{\text{gw},t} - Q_{\text{seep},t} - E_{\text{revap},t}$$

where $S_t$ and $S_{t-1}$ (`mm`) are end-of-day and start-of-day storage (`aqu_d%stor`), $R_t$ (`mm`) is recharge (`aqu_d%rchrg`), $Q_{\text{gw},t}$ (`mm`) is groundwater flow (`aqu_d%flo`), $Q_{\text{seep},t}$ (`mm`) is deep seepage (`aqu_d%seep`), and $E_{\text{revap},t}$ (`mm`) is revap (`aqu_d%revap`). Water-table depth `dep_wt` is computed earlier in that sequence (before $Q_{\text{gw},t}$, $Q_{\text{seep},t}$, and $E_{\text{revap},t}$ are removed).

**Unit:** mm.

[`aqu_initial`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/aqu_initial.f90#L172-L174) sets initial storage to `1000 * (dep_bot - dep_wt) * spyld` from the aquifer's own `aquifer.aqu` record (dev before `226ac7b` read `dep_wt` with the database index). In water allocation, [`wallo_canal`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/wallo_canal.f90#L43) adds `m3` seepage directly without converting to `mm`, and [`wallo_withdraw`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/wallo_withdraw.f90#L118-L121) reduces `stor` before computing the reported withdrawal ([caveats](README.md#initialization-and-water-allocation)).

Monthly output divides the daily sum by the calendar month's day count; yearly output sums monthly means and divides by `12.`; average-annual output divides accumulated yearly means by `time%yrs_prt` ([averaging](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/aquifer_output.f90#L30-L68)). A final partial month is omitted from yearly and average-annual averages while still dividing by `12.`. Basin output weights by `aqu_prm(iaq)%area_ha / bsn%area_tot_ha` ([basin aggregation](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_aquifer_output.f90#L19-L22)).

[Back to the output table](README.md).
