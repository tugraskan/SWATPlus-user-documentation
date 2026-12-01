---
description: "Depth from the ground surface to the water table"
---

# dep_wt

**Code reference:** `aqu_d(iaq)%dep_wt` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aquifer_module.f90#L39); [1-D calculation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L106-L107)).

Depth from the ground surface to the water table, computed from bottom depth, current storage, and specific yield:

$$d_{\text{wt}} = \max\!\left(0,\ d_{\text{bot}} - \frac{S}{1000\,S_y}\right)$$

where $d_{\text{wt}}$ (`m`) is water-table depth (`aqu_d%dep_wt`), $d_{\text{bot}}$ (`m`) is depth to the aquifer bottom (`aqu_dat%dep_bot`), $S$ (`mm`) is aquifer storage (`aqu_d%stor`), and $S_y$ (`m3/m3`) is specific yield (`aqu_dat%spyld`, unguarded against zero). This calculation follows recharge and any point-of-diversion withdrawal but precedes subtraction of groundwater flow, seepage, and revap, so it need not match end-of-day `stor` ([update order](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L98-L136)).

**Unit:** m.

Monthly output divides the daily sum by the calendar month's day count; yearly output sums monthly means and divides by `12.` (giving equal weight to months rather than days); average-annual output divides accumulated yearly means by `time%yrs_prt` ([averaging](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aquifer_output.f90#L30-L68)). A final partial month is omitted from yearly and average-annual averages while still dividing by `12.`.

Basin output weights by `aqu_prm(iaq)%area_ha / bsn%area_tot_ha` ([basin aggregation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_aquifer_output.f90#L19-L22)); because the denominator is the full basin area rather than the sum of aquifer areas, this is not necessarily a normalized mean over aquifers alone.

[Back to the output table](README.md).
