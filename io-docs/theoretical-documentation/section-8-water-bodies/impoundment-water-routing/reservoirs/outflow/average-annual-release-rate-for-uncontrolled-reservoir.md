# Average Annual Release Rate for Uncontrolled Reservoir

Passive operation can route water according to storage, head above a spillway, an average operating discharge, or incoming flow. The equations give the requested release for one daily action acting alone. The [outflow water balance](README.md) limits final release to available water.

### Drawdown and emergency spill

A drawdown rule releases a fraction of the water above a reference storage. The reference can be zero or a selected fraction of principal or emergency spillway storage. Increasing the drawdown time reduces the daily share.

$$
V_{\text{draw}}=\max\!\left(0,\frac{V-V_{\text{ref}}}{N_d}\right) \qquad \text{8:1.1.12}
$$

where $V_{\text{draw}}$ is requested daily release ($\text{m}^3$), $V$ is storage after inflow and withdrawals but before rain ($\text{m}^3$), $V_{\text{ref}}$ is reference storage ($\text{m}^3$), and $N_d$ is the positive drawdown time expressed as a number of days.

A combined rule adds a fixed share of principal storage before applying the lower bound.

$$
V_{\text{draw+rate}}=\max\!\left(0,\frac{V-V_{\text{ref}}}{N_d}+\frac{P}{100}V_{\text{pr}}\right) \qquad \text{8:1.1.13}
$$

where

- $V_{\text{draw+rate}}$ is requested daily release ($\text{m}^3$).
- $V$ is current storage ($\text{m}^3$).
- $V_{\text{ref}}$ is nonnegative reference storage ($\text{m}^3$).
- $N_d$ is the positive drawdown time expressed as a number of days.
- $P$ is a daily percentage of principal storage (%).
- $V_{\text{pr}}$ is principal spillway storage ($\text{m}^3$).

The combined rule can use zero, a full spillway volume, or a reference derived from the storage band between the spillways.

$$
V_{\text{ref}}=\max\!\left(0,\begin{cases}
V_{\text{pr}}+(V_{\text{em}}-V_{\text{pr}})x & \text{fraction above principal storage}\\
(V_{\text{em}}-V_{\text{pr}})x & \text{scaled band}\\
(V_{\text{em}}-V_{\text{pr}})+x & \text{band shifted upward}\\
(V_{\text{em}}-V_{\text{pr}})-x & \text{band shifted downward}\\
(V_{\text{em}}-V_{\text{pr}})/x & \text{divided band}
\end{cases}\right) \qquad \text{8:1.1.14}
$$

where $V_{\text{ref}}$ is reference storage ($\text{m}^3$), $V_{\text{pr}}$ and $V_{\text{em}}$ are principal and emergency spillway storage ($\text{m}^3$), and $x$ is the factor (dimensionless for scaling and division, $\text{m}^3$ for shifting, and nonzero for division).

A separate emergency spill action requests the entire excess above emergency storage.

$$
V_{\text{spill}}=\max(0,V-V_{\text{em}}) \qquad \text{8:1.1.15}
$$

where $V_{\text{spill}}$ is requested daily spill ($\text{m}^3$), $V$ is current storage ($\text{m}^3$), and $V_{\text{em}}$ is emergency storage ($\text{m}^3$).

### Broad-crested weir

The weir estimates water depth from volume and a fixed surface area. Only positive head above the crest contributes to discharge.

$$
h_{\text{above}}=\max\!\left(0,\frac{V}{10000 SA}-h_{\text{crest}}\right) \qquad \text{8:1.1.16}
$$

where $h_{\text{above}}$ is head above the crest ($\text{m}$), $V$ is current storage ($\text{m}^3$), $SA$ is the positive carried area ($\text{ha}$), and $h_{\text{crest}}$ is crest height above the bottom ($\text{m}$). The factor of 10000 converts hectares to square metres.

$$
q_{\text{weir}}=0.45\,SA\, C_d W h_{\text{above}}^k \qquad \text{8:1.1.17}
$$

where

- $q_{\text{weir}}$ is instantaneous discharge ($\text{m}^3\,\text{s}^{-1}$).
- $SA$ is carried area entered numerically in hectares for the empirical multiplier $0.45\,SA$.
- $C_d$ is the discharge coefficient, with effective units $\text{m}^{2-k}\,\text{s}^{-1}$ when the area multiplier is treated as dimensionless.
- $W$ is crest width ($\text{m}$).
- $h_{\text{above}}$ is head above the crest ($\text{m}$).
- $k$ is the dimensionless head exponent.

The daily calculation sums up to 24 hourly releases, updating the depth after each deduction.

$$
V_{\text{hour}}=\min(3600 q_{\text{weir}},\,10000 SA h_{\text{above}}) \qquad \text{8:1.1.18}
$$

where $V_{\text{hour}}$ is the hourly release ($\text{m}^3$), $q_{\text{weir}}$ is discharge at the start of the hour ($\text{m}^3\,\text{s}^{-1}$), $SA$ is the carried area ($\text{ha}$), and $h_{\text{above}}$ is head at the start of the hour ($\text{m}$). The factors 3600 and 10000 convert hours to seconds and hectares to square metres.

### Fixed and inflow-based rules

A fixed flow rate can represent an average annual operating discharge. Its daily volume is the same each day the action applies.

$$
V_{\text{fixed}}=86400 q_{\text{fixed}} \qquad \text{8:1.1.19}
$$

where $V_{\text{fixed}}$ is requested daily release ($\text{m}^3$), $q_{\text{fixed}}$ is prescribed discharge ($\text{m}^3\,\text{s}^{-1}$), and 86400 is the number of seconds in a day.

A fixed volume can instead be specified as a share of principal storage.

$$
V_{\text{percent}}=\frac{P}{100}V_{\text{pr}} \qquad \text{8:1.1.20}
$$

where $V_{\text{percent}}$ is requested daily release ($\text{m}^3$), $P$ is the daily percentage of principal storage (%), and $V_{\text{pr}}$ is principal storage ($\text{m}^3$).

An inflow-based rule can add a signed offset and enforce a minimum.

$$
V_{\text{offset}}=\max(V_{\text{in}}+86400q_{\text{adj}},\,86400q_{\min}) \qquad \text{8:1.1.21}
$$

where $V_{\text{offset}}$ is requested daily release ($\text{m}^3$), $V_{\text{in}}$ is daily incoming volume ($\text{m}^3$), $q_{\text{adj}}$ is the signed offset ($\text{m}^3\,\text{s}^{-1}$), and $q_{\min}$ is the minimum discharge ($\text{m}^3\,\text{s}^{-1}$). The factor of 86400 converts rates to daily volumes.

An inflow fraction lets the release follow changes in incoming volume directly.

$$
V_{\text{fraction}}=f V_{\text{in}} \qquad \text{8:1.1.22}
$$

where $V_{\text{fraction}}$ is requested daily release ($\text{m}^3$), $f$ is the dimensionless inflow multiplier, and $V_{\text{in}}$ is daily incoming volume ($\text{m}^3$).

### Natural lake release

Natural lake outflow increases with active storage. The inactive pool is the volume below which this mechanism ceases in the underlying theory.

$$
V_{\text{lake}}=\kappa\Delta t\,(V-V_0)
\left(\frac{V-V_0}{V_{\text{pr}}-V_0}\right)^{1.5}
\qquad (V\ge V_0,\ V_{\text{pr}}>V_0) \qquad \text{8:1.1.23}
$$

where

- $V_{\text{lake}}$ is requested daily lake outflow ($\text{m}^3$).
- $\kappa$ is the release coefficient ($\text{d}^{-1}$).
- $\Delta t$ is one day.
- $V$ is current storage ($\text{m}^3$).
- $V_0$ is inactive storage ($\text{m}^3$), specified as a fraction of principal storage.
- $V_{\text{pr}}$ is principal storage ($\text{m}^3$), the reference for nominal maximum active storage.

### Source Code Implementation

| Process / Equation | Relationship to current SWAT+ code |
| --- | --- |
| 8:1.1.19–8:1.1.22 Fixed & inflow-based rules ($V_{\text{fixed}}$, $V_{\text{percent}}$, $V_{\text{offset}}$, $V_{\text{fraction}}$) | Direct in `res_hydro` (`rate`, `rate_pct`, `inflo_rate`, `inflo_frac`); `inflo_rate` applies `const` as a lower bound (`max`), unlike its comment, and none divide by `nstep`. |
| 8:1.1.12–8:1.1.15 Drawdown & emergency spill ($V_{\text{draw}}$, $V_{\text{draw+rate}}$, $V_{\text{ref}}$, $V_{\text{spill}}$) | Direct in `res_hydro` (`days`, `dyrt`, `dyrt1`, `ab_emer`); `dyrt`/`dyrt1` divide only the percentage term by `nstep`, and `dyrt1` uses hardcoded condition rows 5, 4, and 3. |
| 8:1.1.16–8:1.1.18 Broad-crested weir ($h_{\text{above}}$, $q_{\text{weir}}$, $V_{\text{hour}}$) | Direct 24-hour loop on daily steps (`weir`), reading crest height from `wet_ob(jres)%weir_hgt`; subdaily `nstep > 1` overwrites `ht2%flo` with a single step estimate. |
| 8:1.1.23 Natural lake release ($V_{\text{lake}}$) | Direct power-law expression (`natlake`) without a domain guard when storage falls below `so` or `so == pvol_m3`, and without `nstep` division. |

**Fixed, inflow-based, and emergency-spill actions — direct.** [`res_hydro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L104-L122) implements `rate`, `rate_pct`, `inflo_rate`, `inflo_frac`, and `ab_emer` inside the `nstep` loop ([lines 75–99](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L75-L99)) without dividing by `nstep`:

```fortran
            case ("rate")
              !! release at constant rate
              ht2%flo = ht2%flo + d_tbl%act(iac)%const * 86400.
              
            case ("rate_pct")
              !! release at percentage of principal volume
              ht2%flo = ht2%flo + d_tbl%act(iac)%const * pvol_m3 / 100.
              
            case ("inflo_rate")
              !! JK: added functionality to use const2 to reduce/increase inflow variable - const is max release
              ht2%flo = ht2%flo + max (ht1%flo + dtbl_res(id)%act(iac)%const2 * 86400., dtbl_res(id)%act(iac)%const * 86400.)
              
            case ("inflo_frac")
              !! release at fraction of inflow
              ht2%flo = ht2%flo + ht1%flo * dtbl_res(id)%act(iac)%const
              
            case ("ab_emer")
              !! release all volume above emergency
              if (wbody%flo > evol_m3) ht2%flo = ht2%flo + (wbody%flo - evol_m3)
```

**Drawdown actions — direct.** [`res_hydro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L124-L135) implements `days` (`b_lo` from `null`, `pvol`, or `evol` scaled by `const2`, divided by `const * nstep`):

```fortran
            case ("days")
              !! release based on drawdown days
              select case (dtbl_res(id)%act(iac)%file_pointer)
                case ("null")
                  b_lo = 0.
                case ("pvol")
                  b_lo = pvol_m3 * d_tbl%act(iac)%const2
                case ("evol")
                  b_lo = evol_m3 * d_tbl%act(iac)%const2
              end select
              ht2%flo = ht2%flo + (wbody%flo - b_lo) / d_tbl%act(iac)%const / nstep
              ht2%flo = max(0.,ht2%flo)
```

Similarly, `dyrt` ([`res_hydro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L139-L152)) adds drawdown above full `null`/`pvol`/`evol` to `const2 * pvol_m3 / 100. / nstep` (without dividing the drawdown term by `nstep`), and `dyrt1` ([`res_hydro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L154-L180)) derives `b_lo` from hardcoded condition rows 5, 4, and 3 (`con1`, `con2`, `con3`) with operators `=`, `*`, `+`, `-`, and `/`.

**Broad-crested weir — direct on daily steps.** [`dtbl_res_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/dtbl_res_read.f90#L80-L88) resolves the named `weir.res` record, and [`res_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L30-L35) sets `res_ob(ires)%weir_hgt`, yet [`res_hydro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L190-L222) reads crest height from `wet_ob(jres)%weir_hgt`:

```fortran
            case ("weir")
              !! release based on weir equation
              iweir = d_tbl%act_typ(iac)
              res_h = vol / wsa1     !m
              hgt_above = max(0., res_h - wet_ob(jres)%weir_hgt)    !m
              if (nstep>1) then !subdaily time interval Jaehak 2025

                !---------------------------------------------------------------------------------------------------------------
                !Weir discharge configured for 5m width and 100mm weir height to fully discharge in 3 days
                ht2%flo = (wbody_wb%area_ha*0.45) * res_weir(iweir)%c * res_weir(iweir)%w * hgt_above ** res_weir(iweir)%k !m3/s
                ht2%flo = max(0.,86400. / nstep * ht2%flo) !m3
                !---------------------------------------------------------------------------------------------------------------
                vol = vol - ht2%flo
              else
                do ic = 1, 24
                  !---------------------------------------------------------------------------------------------------------------
                  !Weir discharge configured for 5m width and 100mm weir height to fully discharge in 3 days
                  vol_above = hgt_above * wsa1 !m3 water volume above weir height
                  qout = (wbody_wb%area_ha*0.45) * res_weir(iweir)%c * res_weir(iweir)%w * hgt_above ** res_weir(iweir)%k !m3/s Jaehak 2025 updated for Global Modeling
                  qout = 3600. * qout !m3
                  !---------------------------------------------------------------------------------------------------------------
                  if (qout > vol_above) then
                    ht2%flo = ht2%flo + vol_above !weir discharge volume for the day, m3
                    vol = vol - vol_above
                  else
                    ht2%flo = ht2%flo + qout
                    vol = vol - qout
                  end if
                  res_h = vol / wsa1 !m
                  hgt_above = max(0.,res_h - wet_ob(jres)%weir_hgt)  !m Jaehak 2022
                  if (vol_above<=0.001.or.hgt_above<=0.0001) exit
                end do
              endif
```

On subdaily steps (`nstep > 1`), `ht2%flo` overwrites prior accumulated releases rather than adding to them and omits the `vol_above` cap.

**Natural lake release — direct without domain guard.** [`res_hydro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L242-L251) implements `natlake` without guarding `vol < so` (fractional exponent `1.50` on a negative `sto`) or `smax == so`, and without dividing by `nstep`:

```fortran
            case ("natlake")
                !! Jose T | release as natural lake based on Doell (2003) formilation

                so    = dtbl_res(id)%act(iac)%const * pvol_m3                                   ! Inactive storage (% of Pvol)
                smax  = pvol_m3                                                                 ! Max lake storage coefficient (% of Pvol) - defined on dtl
                sto   = vol - so                                                                ! Current effective storage
                kr    = dtbl_res(id)%act(iac)%const2                                            ! 0.01 ! 1/d  Release coefficient
                alpha = 1.50                                                                    ! Exponent

                ht2%flo = ht2%flo + ((sto/(smax - so)) ** alpha) * sto * kr
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Requested releases $V_{\text{draw}}$, $V_{\text{draw+rate}}$, $V_{\text{spill}}$, $V_{\text{fixed}}$, $V_{\text{percent}}$, $V_{\text{offset}}$, $V_{\text{fraction}}$, $V_{\text{lake}}$ | `ht2%flo` increment | Computed in `res_hydro` per selected [option](../../../../../introduction-1/decision-tables/res_rel.dtl/option.md) via [rel](../../../../../introduction-1/reservoirs/reservoir.res/rel.md) (m³) |
| Current storage $V$ and inflow $V_{\text{in}}$ | `wbody%flo` / `vol`, `ht1%flo` | Storage including inflow minus withdrawals (m³); daily incoming volume (m³) |
| Principal and emergency storage $V_{\text{pr}}$, $V_{\text{em}}$ | `pvol_m3`, `evol_m3` | [vol_ps](../../../../../introduction-1/reservoirs/hydrology.res/vol_ps.md) and [vol_es-1](../../../../../introduction-1/reservoirs/hydrology.res/vol_es-1.md) (m³) |
| Reference storage $V_{\text{ref}}$ | `b_lo` | Built from `null`/`pvol`/`evol` ([file_pointer](../../../../../introduction-1/decision-tables/res_rel.dtl/file_pointer.md)) and `const2` (`days`) or condition rows 5/4/3 (`dyrt1`) |
| Primary parameter $N_d, q_{\text{fixed}}, P, q_{\min}, f, V_0/V_{\text{pr}}$ | `d_tbl%act(iac)%const` | [const](../../../../../introduction-1/decision-tables/res_rel.dtl/const.md) (also `dyrt` drawdown days) |
| Secondary parameter $x, q_{\text{adj}}, P, \kappa$ | `d_tbl%act(iac)%const2` | [const2](../../../../../introduction-1/decision-tables/res_rel.dtl/const2.md) (also `days` `b_lo` multiplier) |
| Carried area $SA$ & crest height $h_{\text{crest}}$ | `wbody_wb%area_ha`, `wet_ob(jres)%weir_hgt` | Carried area (ha; `wsa1 = area_ha * 10000.` m²); [height](../../../../../introduction-1/reservoirs/weir.res/vel_co.md) is overwritten by `wet_ob%weir_hgt` |
| Weir head, discharge, hourly volume $h_{\text{above}}, q_{\text{weir}}, V_{\text{hour}}$ | `hgt_above`, `qout`, `ht2%flo` step | Computed in `case ("weir")` using [linear_c](../../../../../introduction-1/reservoirs/weir.res/disch_co.md) ($C_d$), [width](../../../../../introduction-1/reservoirs/weir.res/weir_wd.md) ($W$), [exp_k](../../../../../introduction-1/reservoirs/weir.res/energy_co.md) ($k$), `0.45`, `3600.`, `10000.` |
| Inactive storage $V_0$ & lake exponent | `so`, `1.50` | `const * pvol_m3` (m³) and built-in exponent `1.50` (`natlake`) |

### Changes from SWAT 2009

The SWAT 2009 average annual method used both excess above principal storage and a configured average rate to limit release between the spillways, and spilled excess above emergency storage. Equations 8:1.1.9–8:1.1.12 describe that historical rule. SWAT+ provides separate fixed-rate, drawdown, emergency spill, weir, and natural lake actions.

### Related literature

- Döll, P., F. Kaspar, and B. Lehner. (2003). A global hydrological model for deriving water availability indicators: model tuning and validation. *Journal of Hydrology*, 270(1–2), 105–134. Equation 5 describes the storage-dependent lake outflow. [DOI](https://doi.org/10.1016/S0022-1694(02)00283-4)
