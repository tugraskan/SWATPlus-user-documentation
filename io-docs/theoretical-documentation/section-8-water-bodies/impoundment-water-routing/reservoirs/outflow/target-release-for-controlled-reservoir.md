# Target Release for Controlled Reservoir

A controlled reservoir adjusts its release to meet an operating objective such as preserving flood storage, supplying irrigation, or providing water for hydropower. The release is calculated before the final check against available water. Storage used to choose a release includes routed inflow and any withdrawals already made, with direct rain credited later in the daily balance.

#### Inflow-augmented storage target

A target can be specified as a fraction of principal storage. Inflow supplements the release, while a storage deficit below the target reduces the request before it is floored at zero.

$$
V_{\text{target}}=f_{\text{target}} V_{\text{pr}}
$$

where $V_{\text{target}}$ is target storage ($\text{m}^3$), $f_{\text{target}}$ is a dimensionless target multiplier, and $V_{\text{pr}}$ is principal storage ($\text{m}^3$).

$$
V_{\text{request}}=\max(0,\,V_{\text{in}}+V-V_{\text{target}})
$$

where $V_{\text{request}}$ is the requested daily release for this action alone ($\text{m}^3$), $V_{\text{in}}$ is daily inflow ($\text{m}^3$), $V$ is current storage including that inflow ($\text{m}^3$), and $V_{\text{target}}$ is target storage ($\text{m}^3$). The inflow therefore contributes both to current storage and separately to the release expression.

#### Irrigation and non-irrigation operating rules

Hanasaki et al. (2006) calculate a provisional monthly release from the reservoir's purpose, then adjust it for storage and inflow. SWAT+ uses the most recent stored monthly mean daily rates and a rolling history of 60 monthly means. The capacity ratio measures how much of a typical year's inflow the reservoir can hold.

$$
c=\frac{\max(V_{\text{pr}},V_{\text{em}})}{T_y\bar I}
$$

where $c$ is the dimensionless capacity ratio, $V_{\text{pr}}$ and $V_{\text{em}}$ are principal and emergency storage ($\text{m}^3$), $T_y=365.25\,\text{d}$ is the reference year length, and $\bar I$ is long-term mean inflow ($\text{m}^3\,\text{d}^{-1}$).

A storage coefficient reduces releases following low starting storage and increases them when starting storage is high.

$$
k_r=\frac{S_{\text{start}}}{a\max(V_{\text{pr}}, V_{\text{em}})}
$$

where $k_r$ is the dimensionless fill-based release coefficient, $S_{\text{start}}$ is reference starting storage ($\text{m}^3$), $a$ is the dimensionless reference fill fraction, and $V_{\text{pr}}$ and $V_{\text{em}}$ are principal and emergency storage ($\text{m}^3$).

For non-irrigation reservoirs, the provisional mean daily rate for the month is the long-term mean inflow.

$$
R_{\text{nonirr},m}^{(0)}=\bar I
$$

where $R_{\text{nonirr},m}^{(0)}$ is the provisional mean daily release rate for month $m$ ($\text{m}^3\,\text{d}^{-1}$), $m$ is the monthly period used by the operating rule, and $\bar I$ is long-term mean inflow ($\text{m}^3\,\text{d}^{-1}$).

For irrigation reservoirs, the published rule adds the monthly demand departure when average demand is low, and ties release to the ratio of monthly to average demand when demand is high. Expressing Hanasaki et al.'s equation 5 using daily rate units gives the following relation. The implementation below shows how the SWAT+ irrigation action changes its high-demand branch and threshold.

$$
R_{\text{irr},m}^{(0,\text{published})}=
\begin{cases}
\frac{\bar I}{2}\left(1+\frac{D_m}{\bar D}\right), & \bar D\ge 0.5\bar I\\
\bar I+D_m-\bar D, & \bar D<0.5\bar I
\end{cases}
$$

where $R_{\text{irr},m}^{(0,\text{published})}$ is the published provisional irrigation release rate for monthly period $m$ ($\text{m}^3\,\text{d}^{-1}$), $D_m$ is mean daily demand for that monthly period ($\text{m}^3\,\text{d}^{-1}$), $\bar D$ is long-term mean daily demand ($\text{m}^3\,\text{d}^{-1}$), and $\bar I$ is long-term mean daily inflow ($\text{m}^3\,\text{d}^{-1}$).

For both operating purposes, larger reservoirs can sustain a release that depends mainly on stored water and the planned target. Smaller reservoirs give more weight to recent inflow. At a capacity ratio of one half the two expressions meet.

$$
R_{j,m}=
\begin{cases}
k_r R_{j,m}^{(0)}, & c\ge 0.5\\
(2c)^2 k_r R_{j,m}^{(0)}+[1-(2c)^2] I_m, & 0\le c<0.5
\end{cases}
$$

where

- $R_{j,m}$ is the adjusted monthly mean daily release rate for operating purpose $j$ ($\text{m}^3\,\text{d}^{-1}$), before smoothing or a water-availability limit.
- $R_{j,m}^{(0)}$ is the provisional rate for operating purpose $j$ ($\text{m}^3\,\text{d}^{-1}$).
- $j$ denotes irrigation or non-irrigation, and $m$ denotes the monthly period.
- $k_r$ is the dimensionless fill-based coefficient.
- $I_m$ is the most recent stored monthly mean daily inflow ($\text{m}^3\,\text{d}^{-1}$).
- $c$ is the dimensionless capacity ratio.

The release is already expressed as a daily rate. Multiplying by one day gives the volume for the daily balance. If starting from a monthly total computed at a constant rate, dividing by the days in the month gives the same daily volume.

$$
V_{\text{day}}=R_{j,m}\Delta t=\frac{V_{j,m}}{N_m}
$$

where

- $V_{\text{day}}$ is requested volume for one day ($\text{m}^3$).
- $R_{j,m}$ is the mean daily release rate ($\text{m}^3\,\text{d}^{-1}$), indexed by operating purpose $j$ and monthly period $m$.
- $\Delta t$ is one day.
- $V_{j,m}$ is the equivalent total monthly release volume ($\text{m}^3$), assuming the rate stays constant over the month.
- $N_m$ is the number of days in month $m$.

#### Seasonal hydropower release

In a HYPE-style operating rule, turbine releases can vary over an annual cycle. A periodic factor represents seasonal power demand, and a storage factor reduces the production release as the reservoir approaches the turbine intake. A conceptual seasonal factor following Gharari et al. (2024, Appendix B) is

$$
F_{\text{season}}=\max\!\left(0,\,1+A\sin\!\left(\frac{2\pi d+B}{365}\right)\right)
$$

where $F_{\text{season}}$ is the dimensionless seasonal factor, $A$ is dimensionless amplitude, $d$ is the day-of-year number, and $B$ is the phase offset in the numerator, with $B/365$ giving the angular shift in radians. The denominator is the reference number of days in the cycle. The active SWAT+ factor is given below.

SWAT+ represents production limits with two storage thresholds set at 20% and 50% of principal capacity.

$$
F_{\text{storage}}=\min\!\left(1,\max\!\left(0,\frac{V-0.20V_{\text{pr}}}{0.50V_{\text{pr}}-0.20V_{\text{pr}}}\right)\right)
$$

where $F_{\text{storage}}$ is the dimensionless production factor, $V$ is current storage ($\text{m}^3$), and $V_{\text{pr}}$ is principal storage ($\text{m}^3$).

$$
V_{\text{power}}=F_{\text{storage}}F_{\text{season}}\bar I\,\Delta t
$$

where

- $V_{\text{power}}$ is requested daily turbine release ($\text{m}^3$).
- $F_{\text{storage}}$ is the dimensionless storage factor.
- $F_{\text{season}}$ is the dimensionless seasonal factor.
- $\bar I$ is long-term mean daily inflow ($\text{m}^3\,\text{d}^{-1}$).
- $\Delta t$ is one day.

#### Rising and receding outflow lag

Release can change abruptly when an operating threshold is crossed. Exponential smoothing blends the new request with the carried smoothed release. Separate rising and receding weights let increases and decreases respond at different rates.

$$
V_t^{\text{smooth}}=
\begin{cases}
e^{-L_{\uparrow}}V_t^{\text{raw}}+(1-e^{-L_{\uparrow}})V_{t-1}^{\text{smooth}}, &
V_t^{\text{raw}}> V_{t-1}^{\text{smooth}}\\
e^{-L_{\downarrow}}V_t^{\text{raw}}+(1-e^{-L_{\downarrow}})V_{t-1}^{\text{smooth}}, &
V_t^{\text{raw}}\le V_{t-1}^{\text{smooth}}
\end{cases}
$$

where

- $t$ is the daily time index.
- $V_t^{\text{smooth}}$ is today's smoothed request before the storage cap ($\text{m}^3$).
- $V_t^{\text{raw}}$ is today's unsmoothed request ($\text{m}^3$).
- $V_{t-1}^{\text{smooth}}$ is the previous day's smoothed request before its storage cap ($\text{m}^3$).
- $L_{\uparrow}$ and $L_{\downarrow}$ are dimensionless rising and receding lag parameters. A zero lag passes the new request through, while a positive lag gives weight to the carried request.

### Source Code Implementation

[`res_hydro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L182-L188) implements `inflo_targ`. It takes the integer part of `const` as the condition row index, scales `pvol_m3` by that row's `lim_const`, and floors the running action total after adding `ht1%flo + (wbody%flo - b_lo)`.

[`res_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L37-L55) initializes `S_ini` to the larger spillway capacity and the monthly histories to zero. [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L61-L124) collects daily inflow and demand, then appends the month's mean daily values at month end before release calculation. The mean over the 60 stored monthly entries gives equal weight to each entry, including any remaining start-up zeros. The latest entry is used for monthly inflow and demand, and changes on the last day of the month.

[`res_hydro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L253-L287) and [`res_hydro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L289-L328) implement `nonirr-h06` and `irr-h06`. On the first of any month, they refresh `S_ini` if the latest stored monthly inflow is below its long-term mean or if storage exceeds principal capacity. Both compute `er` as the fill-based coefficient. For a capacity ratio of at least one half, they add the adjusted rate to the running release. Below one half, they assign the blend directly, replacing the running value. The daily water balance uses the rate numerically as a daily volume, with no division by month length. No explicit guard covers zero mean inflow, zero fill parameter, or zero mean demand in the high-demand division.

The `irr-h06` target in [`res_hydro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L293-L319) has this exact branching and numerical form.

$$
R_{\text{irr},m}^{(0)}=
\begin{cases}
0.10\bar I+0.9\,D_m/\bar D, & \bar D\ge \beta\bar I\\
\bar I+D_m-\bar D, & \bar D<\beta\bar I
\end{cases}
$$

where

- $R_{\text{irr},m}^{(0)}$ is the numerical provisional irrigation release for month $m$, used on the model's daily rate scale ($\text{m}^3\,\text{d}^{-1}$).
- $\bar I$ is long-term mean daily inflow ($\text{m}^3\,\text{d}^{-1}$).
- $D_m$ is the latest monthly mean daily irrigation demand ($\text{m}^3\,\text{d}^{-1}$).
- $\bar D$ is long-term mean daily irrigation demand ($\text{m}^3\,\text{d}^{-1}$).
- $\beta$ is the dimensionless high-demand threshold from `const2`.

The high-demand branch adds the demand ratio multiplied by the numeric constant `0.9` directly to `0.10 * I_mean`. The ratio term lacks a flow-rate scale, so this is a transcription of the arithmetic rather than a dimensionally homogeneous form of the published equation.

[`res_hydro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L330-L343) implements `hydrop`. The storage multiplier is as shown above, but `F_sin` lacks a sine call. Before bounding at zero, its seasonal factor varies linearly with day of year.

$$
F_{\text{season}}=\max\!\left(0,\,1+A\frac{2\pi d+B}{365}\right)
$$

where $F_{\text{season}}$ is the dimensionless factor in the active calculation, $A$ is the dimensionless multiplier from `const`, $d$ is day-of-year number, and $B$ is the dimensionless numerator offset from `const2`.

```fortran
                F_lin  = min(1.,max(0.,(vol-s_min_hype)/(s_lim_hype-s_min_hype)))                           ! Linear factor based on storage limitations for energy
                F_sin  = max(0.,1.0 + a_amp *((2*pi*time%day + b_phase)/(365.)))                            ! Sinusoidal factor based on demand per day of the year
```

The outer loop at [`res_hydro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L75-L99) repeats actions across `nstep` without dividing any of these four release expressions by the step count. An additive branch can accumulate multiple daily-sized contributions, while the low-capacity branches overwrite the running value.

[`res_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L57-L59) loads `lag_up` and `lag_down` from the two shape columns. [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L146-L159) flushes raw and carried volumes with absolute value below `1.e-15` m³ to zero before blending. It saves the smoothed result as `prev_flo` before the cap at [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L177-L185).

| Input | How SWAT+ uses it |
| --- | --- |
| [`option`](../../../../../introduction-1/decision-tables/res_rel.dtl/option.md) | Selects `inflo_targ`, `nonirr-h06`, `irr-h06`, or `hydrop` inside `res_hydro` |
| [`const`](../../../../../introduction-1/decision-tables/res_rel.dtl/const.md) | Supplies condition index `ic` in `inflo_targ`, release scaling `alpha` in `nonirr-h06`/`irr-h06`, and seasonal amplitude `a_amp` in `hydrop` |
| [`const2`](../../../../../introduction-1/decision-tables/res_rel.dtl/const2.md) | Supplies demand-ratio threshold `beta` in `irr-h06` and seasonal phase `b_phase` in `hydrop` (unused in `inflo_targ` and `nonirr-h06`) |
| [`shp_co1`](../../../../../introduction-1/reservoirs/hydrology.res/shp_co1.md) | Rising-limb exponential smoothing lag `lag_up` (`0` = no lag) |
| [`shp_co2`](../../../../../introduction-1/reservoirs/hydrology.res/sho_co2.md) | Receding-limb exponential smoothing lag `lag_down` (`0` = no lag) |
| [`vol_ps`](../../../../../introduction-1/reservoirs/hydrology.res/vol_ps.md) | Principal capacity $V_{\text{pr}}$ anchoring `inflo_targ` |
| [`vol_es-1`](../../../../../introduction-1/reservoirs/hydrology.res/vol_es-1.md) | Emergency capacity $V_{\text{em}}$ used in Hanasaki capacity ratios (`smax = max(pvol_m3, evol_m3)` in `nonirr-h06` and `irr-h06`; unused in `inflo_targ` and `hydrop`) |
| [`rel`](../../../../../introduction-1/reservoirs/reservoir.res/rel.md) | Assigns the `res_rel.dtl` decision table for controlled release |
| [`res_conds.dat`](../../../../../introduction-1/reservoirs/res_conds.dat/README.md) | Alternative condition-table controlled release (bypasses `res_hydro`, lag smoothing, and `res_sediment`) |

### Changes from SWAT 2009

SWAT 2009 set target storage from an input series or a flood-season rule, drew down toward that target over a specified period, and applied monthly minimum and maximum rates. Equations 8:1.1.13–8:1.1.19 describe those historical equations. SWAT+ selects actions from operating conditions and adds inflow-augmented, irrigation, non-irrigation and hydropower rules. The two shape input columns now set rising and receding lags.

### Related literature

- Hanasaki, N., S. Kanae, and T. Oki. (2006). A reservoir operation scheme for global river routing models. *Journal of Hydrology*, 327(1–2), 22–41. Equations 3–7 give the storage, demand and capacity relations. [DOI](https://doi.org/10.1016/j.jhydrol.2005.11.011)
- Gharari, S., I. Vanderkelen, A. Tefs, N. Mizukami, E. Kluzek, T. Stadnyk, D. Lawrence, and M. P. Clark. (2024). A flexible framework for simulating the water balance of lakes and reservoirs from local to global scales: mizuRoute-Lake. *Water Resources Research*, 60, e2022WR032400. Appendices B and C describe the hydropower and rolling-memory release schemes. [DOI](https://doi.org/10.1029/2022WR032400)
