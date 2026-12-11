# Target Release for Controlled Reservoir

A controlled reservoir adjusts its release to meet an operating objective such as preserving flood storage, supplying irrigation, or providing water for hydropower. The release is calculated before the final check against available water. Storage used to choose a release includes routed inflow and any withdrawals already made, with direct rain credited later in the daily balance.

### Inflow-augmented storage target

A target can be specified as a fraction of principal storage. Inflow supplements the release, while a storage deficit below the target reduces the request before it is floored at zero.

$$
V_{\text{target}}=f_{\text{target}} V_{\text{pr}} \qquad \text{8:1.1.24}
$$

where $V_{\text{target}}$ is target storage ($\text{m}^3$), $f_{\text{target}}$ is a dimensionless target multiplier, and $V_{\text{pr}}$ is principal storage ($\text{m}^3$).

$$
V_{\text{request}}=\max(0,\,V_{\text{in}}+V-V_{\text{target}}) \qquad \text{8:1.1.25}
$$

where $V_{\text{request}}$ is the requested daily release for this action alone ($\text{m}^3$), $V_{\text{in}}$ is daily inflow ($\text{m}^3$), $V$ is current storage including that inflow ($\text{m}^3$), and $V_{\text{target}}$ is target storage ($\text{m}^3$). The inflow therefore contributes both to current storage and separately to the release expression.

### Irrigation and non-irrigation operating rules

Hanasaki et al. (2006) calculate a provisional monthly release from the reservoir's purpose, then adjust it for storage and inflow. SWAT+ uses the most recent stored monthly mean daily rates and a rolling history of 60 monthly means. The capacity ratio measures how much of a typical year's inflow the reservoir can hold.

$$
c=\frac{\max(V_{\text{pr}},V_{\text{em}})}{T_y\bar I} \qquad \text{8:1.1.26}
$$

where $c$ is the dimensionless capacity ratio, $V_{\text{pr}}$ and $V_{\text{em}}$ are principal and emergency storage ($\text{m}^3$), $T_y=365.25\,\text{d}$ is the reference year length, and $\bar I$ is long-term mean inflow ($\text{m}^3\,\text{d}^{-1}$).

A storage coefficient reduces releases following low starting storage and increases them when starting storage is high.

$$
k_r=\frac{S_{\text{start}}}{a\max(V_{\text{pr}}, V_{\text{em}})} \qquad \text{8:1.1.27}
$$

where $k_r$ is the dimensionless fill-based release coefficient, $S_{\text{start}}$ is reference starting storage ($\text{m}^3$), $a$ is the dimensionless reference fill fraction, and $V_{\text{pr}}$ and $V_{\text{em}}$ are principal and emergency storage ($\text{m}^3$).

For non-irrigation reservoirs, the provisional mean daily rate for the month is the long-term mean inflow.

$$
R_{\text{nonirr},m}^{(0)}=\bar I \qquad \text{8:1.1.28}
$$

where $R_{\text{nonirr},m}^{(0)}$ is the provisional mean daily release rate for month $m$ ($\text{m}^3\,\text{d}^{-1}$), $m$ is the monthly period used by the operating rule, and $\bar I$ is long-term mean inflow ($\text{m}^3\,\text{d}^{-1}$).

For irrigation reservoirs, the published rule adds the monthly demand departure when average demand is low, and ties release to the ratio of monthly to average demand when demand is high. Expressing Hanasaki et al.'s equation 5 using daily rate units gives the following relation. The implementation below shows how the SWAT+ irrigation action changes its high-demand branch and threshold.

$$
R_{\text{irr},m}^{(0,\text{published})}=
\begin{cases}
\frac{\bar I}{2}\left(1+\frac{D_m}{\bar D}\right), & \bar D\ge 0.5\bar I\\
\bar I+D_m-\bar D, & \bar D<0.5\bar I
\end{cases} \qquad \text{8:1.1.29}
$$

where $R_{\text{irr},m}^{(0,\text{published})}$ is the published provisional irrigation release rate for monthly period $m$ ($\text{m}^3\,\text{d}^{-1}$), $D_m$ is mean daily demand for that monthly period ($\text{m}^3\,\text{d}^{-1}$), $\bar D$ is long-term mean daily demand ($\text{m}^3\,\text{d}^{-1}$), and $\bar I$ is long-term mean daily inflow ($\text{m}^3\,\text{d}^{-1}$).

For both operating purposes, larger reservoirs can sustain a release that depends mainly on stored water and the planned target. Smaller reservoirs give more weight to recent inflow. At a capacity ratio of one half the two expressions meet.

$$
R_{j,m}=
\begin{cases}
k_r R_{j,m}^{(0)}, & c\ge 0.5\\
(2c)^2 k_r R_{j,m}^{(0)}+[1-(2c)^2] I_m, & 0\le c<0.5
\end{cases} \qquad \text{8:1.1.30}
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
V_{\text{day}}=R_{j,m}\Delta t=\frac{V_{j,m}}{N_m} \qquad \text{8:1.1.31}
$$

where

- $V_{\text{day}}$ is requested volume for one day ($\text{m}^3$).
- $R_{j,m}$ is the mean daily release rate ($\text{m}^3\,\text{d}^{-1}$), indexed by operating purpose $j$ and monthly period $m$.
- $\Delta t$ is one day.
- $V_{j,m}$ is the equivalent total monthly release volume ($\text{m}^3$), assuming the rate stays constant over the month.
- $N_m$ is the number of days in month $m$.

### Seasonal hydropower release

In a HYPE-style operating rule, turbine releases can vary over an annual cycle. A periodic factor represents seasonal power demand, and a storage factor reduces the production release as the reservoir approaches the turbine intake. A conceptual seasonal factor following Gharari et al. (2024, Appendix B) is

$$
F_{\text{season}}=\max\!\left(0,\,1+A\sin\!\left(\frac{2\pi d+B}{365}\right)\right) \qquad \text{8:1.1.32}
$$

where $F_{\text{season}}$ is the dimensionless seasonal factor, $A$ is dimensionless amplitude, $d$ is the day-of-year number, and $B$ is the phase offset in the numerator, with $B/365$ giving the angular shift in radians. The denominator is the reference number of days in the cycle. The active SWAT+ factor is given below.

SWAT+ represents production limits with two storage thresholds set at 20% and 50% of principal capacity.

$$
F_{\text{storage}}=\min\!\left(1,\max\!\left(0,\frac{V-0.20V_{\text{pr}}}{0.50V_{\text{pr}}-0.20V_{\text{pr}}}\right)\right) \qquad \text{8:1.1.33}
$$

where $F_{\text{storage}}$ is the dimensionless production factor, $V$ is current storage ($\text{m}^3$), and $V_{\text{pr}}$ is principal storage ($\text{m}^3$).

$$
V_{\text{power}}=F_{\text{storage}}F_{\text{season}}\bar I\,\Delta t \qquad \text{8:1.1.34}
$$

where

- $V_{\text{power}}$ is requested daily turbine release ($\text{m}^3$).
- $F_{\text{storage}}$ is the dimensionless storage factor.
- $F_{\text{season}}$ is the dimensionless seasonal factor.
- $\bar I$ is long-term mean daily inflow ($\text{m}^3\,\text{d}^{-1}$).
- $\Delta t$ is one day.

### Rising and receding outflow lag

Release can change abruptly when an operating threshold is crossed. Exponential smoothing blends the new request with the carried smoothed release. Separate rising and receding weights let increases and decreases respond at different rates.

$$
V_t^{\text{smooth}}=
\begin{cases}
e^{-L_{\uparrow}}V_t^{\text{raw}}+(1-e^{-L_{\uparrow}})V_{t-1}^{\text{smooth}}, &
V_t^{\text{raw}}> V_{t-1}^{\text{smooth}}\\
e^{-L_{\downarrow}}V_t^{\text{raw}}+(1-e^{-L_{\downarrow}})V_{t-1}^{\text{smooth}}, &
V_t^{\text{raw}}\le V_{t-1}^{\text{smooth}}
\end{cases} \qquad \text{8:1.1.35}
$$

where

- $t$ is the daily time index.
- $V_t^{\text{smooth}}$ is today's smoothed request before the storage cap ($\text{m}^3$).
- $V_t^{\text{raw}}$ is today's unsmoothed request ($\text{m}^3$).
- $V_{t-1}^{\text{smooth}}$ is the previous day's smoothed request before its storage cap ($\text{m}^3$).
- $L_{\uparrow}$ and $L_{\downarrow}$ are dimensionless rising and receding lag parameters. A zero lag passes the new request through, while a positive lag gives weight to the carried request.

### Source Code Implementation

| Process / Equation | Relationship to current SWAT+ code |
| --- | --- |
| 8:1.1.24–8:1.1.25 Inflow-augmented target ($V_{\text{target}}$, $V_{\text{request}}$) | Direct in `res_hydro` (`inflo_targ`); reads `lim_const` from condition row `int(const)` without dividing by `nstep`. |
| 8:1.1.26–8:1.1.31 Non-irrigation & irrigation rules ($c$, $k_r$, $R_{\text{nonirr},m}^{(0)}$, $R_{\text{irr},m}^{(0)}$, $R_{j,m}$, $V_{\text{day}}$) | Direct for `nonirr-h06`; transformed for `irr-h06` (high-demand branch adds `0.9 * (d_mon / d_mean)` without `I_mean`, and uses `beta * I_mean` threshold); both overwrite `ht2%flo` when `c_ratio < 0.5`. |
| 8:1.1.32–8:1.1.34 Seasonal hydropower ($F_{\text{season}}$, $F_{\text{storage}}$, $V_{\text{power}}$) | Transformed (`hydrop`): `F_sin` omits the sine function, growing linearly with day of year; not divided by `nstep`. |
| 8:1.1.35 Outflow smoothing lag ($V_t^{\text{smooth}}$) | Direct in `res_control` using `lag_up`/`lag_down` (`shp_co1`/`shp_co2`), with a `1.e-15` m³ denormal flush before blending and `prev_flo` saved before the storage cap. |

**Inflow-augmented storage target — direct.** [`res_hydro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L182-L188) implements `inflo_targ` using condition row `int(const)` and `pvol_m3`:

```fortran
            case ("inflo_targ")
              !! release inflow + all volume over target (pvol_m3), use condition associated with action
              ic = int (d_tbl%act(iac)%const)
              b_lo = pvol_m3 * d_tbl%cond(ic)%lim_const
              
              ht2%flo = ht2%flo + ht1%flo + (wbody%flo - b_lo)
              ht2%flo = max(0.,ht2%flo)
```

**Irrigation and non-irrigation rules — direct for `nonirr-h06`, transformed for `irr-h06`.** [`res_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L37-L55) initializes `S_ini` to `max(pvol, evol)` and zeroes the 60-month history arrays. [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L61-L124) updates the rolling histories at month end before release calculation, giving equal weight to all 60 entries (including initial zeros). For `nonirr-h06` ([`res_hydro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L253-L275)), after refreshing `S_ini` on day 1 of the month when `I_mon < I_mean` or `vol > pvol_m3`, [`res_hydro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L276-L287) computes the fill coefficient and release:

```fortran
                !! Update release rate
                er = res_ob(jres)%S_ini/(alpha*smax)

                !! Define release target
                target_rel =  res_ob(jres)%I_mean

                !! Calculate release
                if (res_ob(jres)%c_ratio >= 0.5) then
                    ht2%flo = ht2%flo + er * target_rel
                else
                    ht2%flo = er*target_rel*(2*res_ob(jres)%c_ratio)**2 + (1-(2*res_ob(jres)%c_ratio)**2)*I_mon
                end if
```

For `irr-h06` ([`res_hydro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L289-L310)), the target branching in [`res_hydro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L311-L328) adds the dimensionless demand ratio multiplied by `0.9` directly to `0.10 * I_mean` without an inflow-rate factor (see equation below):

```fortran
                !! Update release rate
                er = res_ob(jres)%S_ini/(alpha*smax)

                !! Determine release target (Condition depends on wether the irrigation demand surpassess environmental flow requirements)
                if (res_ob(jres)%d_mean >= beta*res_ob(jres)%I_mean) then
                    target_rel = 0.10*res_ob(jres)%I_mean + 0.9*(d_mon/res_ob(jres)%d_mean)

                else
                    target_rel = res_ob(jres)%I_mean + d_mon - res_ob(jres)%d_mean

                end if

                !! Calculate release
                if (res_ob(jres)%c_ratio >= 0.5) then
                    ht2%flo = ht2%flo + er * target_rel
                else
                    ht2%flo = er*target_rel*(2*res_ob(jres)%c_ratio)**2 + (1-(2*res_ob(jres)%c_ratio)**2)*I_mon
                end if
```

$$
R_{\text{irr},m}^{(0)}=
\begin{cases}
0.10\bar I+0.9\,D_m/\bar D, & \bar D\ge \beta\bar I\\
\bar I+D_m-\bar D, & \bar D<\beta\bar I
\end{cases}
$$

where $R_{\text{irr},m}^{(0)}$ is the numerical provisional irrigation release ($\text{m}^3\,\text{d}^{-1}$), $\bar I$ is long-term mean daily inflow ($\text{m}^3\,\text{d}^{-1}$), $D_m$ and $\bar D$ are latest monthly and long-term mean daily demands ($\text{m}^3\,\text{d}^{-1}$), and $\beta$ is the threshold from `const2`. Neither `nonirr-h06` nor `irr-h06` guards zero `I_mean`, `alpha`, or `d_mean`, and when `c_ratio < 0.5` both overwrite `ht2%flo` directly.

**Seasonal hydropower — transformed.** [`res_hydro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L330-L344) implements `hydrop` with `F_lin`, while `F_sin` omits the sine call and increases linearly with day of year before flooring at zero:

$$
F_{\text{season}}=\max\!\left(0,\,1+A\frac{2\pi d+B}{365}\right)
$$

where $F_{\text{season}}$ is the active seasonal factor, $A$ is `a_amp` from `const`, $d$ is day-of-year number, and $B$ is `b_phase` from `const2`.

```fortran
            case ("hydrop")
                !! HYPE Model Hydroelectric Power Reservoir release scheme (Scheme by Arheimer et al, 2019 and implementation by Gahari et al, 2024)
                a_amp       = dtbl_res(id)%act(iac)%const
                b_phase     = dtbl_res(id)%act(iac)%const2
                s_min_hype  = 0.20 * pvol_m3
                s_lim_hype  = 0.50 * pvol_m3
                res_ob(jres)%I_mean  = sum(res_ob(jres)%I_mon_past)/size(res_ob(jres)%I_mon_past)           ! Long term mean inflow from rolling window (m3/day)

                F_lin  = min(1.,max(0.,(vol-s_min_hype)/(s_lim_hype-s_min_hype)))                           ! Linear factor based on storage limitations for energy
                F_sin  = max(0.,1.0 + a_amp *((2*pi*time%day + b_phase)/(365.)))                            ! Sinusoidal factor based on demand per day of the year

                target_rel =  res_ob(jres)%I_mean

                ht2%flo = ht2%flo + F_lin*F_sin*target_rel

```

The outer loop at [`res_hydro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L75-L99) repeats actions across `nstep` without dividing `inflo_targ`, `nonirr-h06`, `irr-h06`, or `hydrop` by `nstep`.

**Rising and receding outflow lag — direct.** [`res_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L57-L59) loads `lag_up` and `lag_down` from the shape columns, and [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L146-L159) flushes sub-`1.e-15` values, blends with `exp(-lag)`, and saves `prev_flo` before the storage cap ([`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L177-L185)):

```fortran
          !! new lag to smooth condition jumps (volume or month conditions)
          alpha_up = Exp(-res_ob(jres)%lag_up)
          alpha_down = Exp(-res_ob(jres)%lag_down)
          !! lag outflow when flows are receding
          !! flush denormal outflow AND carried prev_flo to 0 before the lag multiplies
          !! (both x*alpha terms underflow the FPE trap when a value has decayed to ~1e-40)
          if (abs(ht2%flo) < 1.e-15) ht2%flo = 0.
          if (abs(res_ob(jres)%prev_flo) < 1.e-15) res_ob(jres)%prev_flo = 0.
          if (res_ob(jres)%prev_flo < ht2%flo) then
            ht2%flo = ht2%flo * alpha_up + res_ob(jres)%prev_flo * (1. - alpha_up)
          else
            ht2%flo = ht2%flo * alpha_down + res_ob(jres)%prev_flo * (1. - alpha_down)
          end if
          res_ob(jres)%prev_flo = ht2%flo
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Target storage $V_{\text{target}}$ and multiplier $f_{\text{target}}$ | `b_lo`, `d_tbl%cond(ic)%lim_const` | `pvol_m3 * lim_const` using condition index `int(const)` (`inflo_targ`) |
| Requested releases $V_{\text{request}}, V_{\text{day}}, V_{\text{power}}$ | `ht2%flo` increment | Computed per [option](../../../../../introduction-1/decision-tables/res_rel.dtl/option.md) via [rel](../../../../../introduction-1/reservoirs/reservoir.res/rel.md) (m³; alternate `ctbl_` path in [res_conds.dat](../../../../../introduction-1/reservoirs/res_conds.dat/README.md)) |
| Inflow & current storage $V_{\text{in}}, V$ | `ht1%flo`, `wbody%flo` / `vol` | Daily inflow (m³) and storage including inflow minus withdrawals (m³) |
| Principal and emergency capacity $V_{\text{pr}}, V_{\text{em}}$ | `pvol_m3`, `evol_m3` | [vol_ps](../../../../../introduction-1/reservoirs/hydrology.res/vol_ps.md) and [vol_es-1](../../../../../introduction-1/reservoirs/hydrology.res/vol_es-1.md) (m³; `smax = max(pvol_m3, evol_m3)`) |
| Capacity ratio $c$, reference year $T_y$ | `res_ob(jres)%c_ratio`, `365.25` | `smax / (I_mean * 365.25)` |
| Long-term & monthly inflow $\bar{I}, I_m$ | `res_ob(jres)%I_mean`, `I_mon` | 60-month mean and latest entry in `I_mon_past` ($\text{m}^3/\text{d}$) |
| Long-term & monthly demand $\bar{D}, D_m$ | `res_ob(jres)%d_mean`, `d_mon` | 60-month mean and latest entry in `d_mon_past` ($\text{m}^3/\text{d}$) |
| Release coefficient $k_r$, start storage $S_{\text{start}}$, fill factor $a$ | `er`, `res_ob(jres)%S_ini`, `alpha` | `S_ini / (alpha * smax)` using [const](../../../../../introduction-1/decision-tables/res_rel.dtl/const.md) (`nonirr-h06`, `irr-h06`) |
| Provisional rates $R_{\text{nonirr},m}^{(0)}, R_{\text{irr},m}^{(0)}, R_{j,m}$ | `target_rel`, `ht2%flo` | Computed in `res_hydro` (`V_j,m = N_m * R_j,m` conceptual identity; `V_day` used directly) |
| Demand threshold $\beta$, hydropower $A, B, d$ | `beta`, `a_amp`, `b_phase`, `time%day` | [const2](../../../../../introduction-1/decision-tables/res_rel.dtl/const2.md) (`irr-h06`, `hydrop`), [const](../../../../../introduction-1/decision-tables/res_rel.dtl/const.md) (`hydrop`), simulation day of year |
| Hydropower factors $F_{\text{storage}}, F_{\text{season}}$ | `F_lin`, `F_sin` | `0.20`–`0.50 * pvol_m3` ramp and linear `F_sin` (`365.` d cycle) |
| Smoothed/raw releases & lags $V_t^{\text{smooth}}, V_t^{\text{raw}}, L_{\uparrow}, L_{\downarrow}$ | `ht2%flo` after/before lag, `lag_up`, `lag_down` | [shp_co1](../../../../../introduction-1/reservoirs/hydrology.res/shp_co1.md) and [shp_co2](../../../../../introduction-1/reservoirs/hydrology.res/sho_co2.md); `prev_flo` carries $V_{t-1}^{\text{smooth}}$ |

### Changes from SWAT 2009

SWAT 2009 set target storage from an input series or a flood-season rule, drew down toward that target over a specified period, and applied monthly minimum and maximum rates. Equations 8:1.1.13–8:1.1.19 describe those historical equations. SWAT+ selects actions from operating conditions and adds inflow-augmented, irrigation, non-irrigation and hydropower rules. The two shape input columns now set rising and receding lags.

### Related literature

- Hanasaki, N., S. Kanae, and T. Oki. (2006). A reservoir operation scheme for global river routing models. *Journal of Hydrology*, 327(1–2), 22–41. Equations 3–7 give the storage, demand and capacity relations. [DOI](https://doi.org/10.1016/j.jhydrol.2005.11.011)
- Gharari, S., I. Vanderkelen, A. Tefs, N. Mizukami, E. Kluzek, T. Stadnyk, D. Lawrence, and M. P. Clark. (2024). A flexible framework for simulating the water balance of lakes and reservoirs from local to global scales: mizuRoute-Lake. *Water Resources Research*, 60, e2022WR032400. Appendices B and C describe the hydropower and rolling-memory release schemes. [DOI](https://doi.org/10.1029/2022WR032400)
