# Build Up/Wash Off

Dust, dirt, and other solids accumulate on impervious urban surfaces during dry periods between storms. Runoff washes a fraction of that buildup into the drainage system, leaving the remainder available for subsequent events. The urban land type determines the accumulation curve, curb length density, wash-off coefficient, and attached nutrient concentrations, while pervious surfaces generate sediment and nutrients through the ordinary soil erosion and nutrient routines.

Solids accumulate on dry days following a Michaelis–Menten curve that rises steeply when the surface is clean and approaches a finite maximum asymptotically:

$$
S = \frac{S_{\max} t_{\text{d}}}{t_{\text{half}} + t_{\text{d}}}
\qquad \text{6:3.4.1}
$$

where:

* $S$ is the stored mass of solids per unit curb length (kg per curb km),
* $S_{\max}$ is the maximum solids accumulation for the urban land type (kg per curb km),
* $t_{\text{d}}$ is the effective buildup time since a clean surface (days), and
* $t_{\text{half}}$ is the time required to reach half of $S_{\max}$ from a clean surface (days).

![Figure 6:3-1. Dimensionless Michaelis–Menten buildup curve rising steeply from zero and approaching 100 percent asymptotically with elapsed dry time.](../../../../.gitbook/assets/ua3.jpg)

During a runoff event with an effective removal rate, cumulative wash-off increases exponentially with elapsed runoff time (Huber and Dickinson, 1988):

$$
Y_{\text{sed}} = S_0 \left[1 - \exp(-k_{\text{w}} t)\right]
\qquad \text{6:3.4.2}
$$

where:

* $Y_{\text{sed}}$ is the cumulative solids washed off per unit curb length by time $t$ (kg per curb km),
* $S_0$ is the pre-event solids mass per unit curb length (kg per curb km),
* $k_{\text{w}}$ is the wash-off rate coefficient (1/h), and
* $t$ is the elapsed runoff duration (h).

The wash-off rate coefficient is assumed proportional to the runoff rate:

$$
k_{\text{w}} = c_{\text{w}} q_{\text{peak}}
\qquad \text{6:3.4.3}
$$

where:

* $k_{\text{w}}$ is the wash-off rate coefficient (1/h),
* $c_{\text{w}}$ is the wash-off coefficient (1/mm), and
* $q_{\text{peak}}$ is the peak runoff rate expressed as a depth per unit time (mm/h).

The historical default value of 0.18 per mm assumes that 13 mm of runoff in one hour removes 90 percent of the initial load. SWAT 2009 also reports later estimates of 0.002 to 0.26 per mm and cites Huber and Dickinson (1988) for a calibration range of 0.039 to 0.390 per mm.

Curb length density converts wash-off mass per curb length into an impervious-area sediment load, and constant sediment nutrient concentrations determine the attached nutrient loads:

$$
L_{\text{sed}} = \rho_{\text{curb}} Y_{\text{sed}},
\qquad L_i = 10^{-6} C_i L_{\text{sed}}
$$

where:

* $L_{\text{sed}}$ is the impervious-area sediment load (kg/ha),
* $\rho_{\text{curb}}$ is the curb length density (curb km/ha),
* $Y_{\text{sed}}$ is the solids mass washed off per unit curb length (kg per curb km),
* $L_i$ is the impervious-area load of constituent $i$ (kg N or P/ha; $i$ denotes total nitrogen, nitrate nitrogen, or total phosphorus),
* $C_i$ is the constituent concentration on the solids (mg N or P/kg sediment), and
* $10^{-6}$ converts milligrams to kilograms.

After partial wash-off or [street cleaning](street-cleaning.md), remaining solids map back to an equivalent point on the buildup curve so accumulation resumes from that effective age.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Solids buildup and effective age $S, t_{\text{d}}$ | 6:3.4.1 | Direct in [`hru_urban.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L127-L144) and [`hru_urbanhr.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L90-L104), inverting the curve after wash-off. |
| Exponential wash-off $Y_{\text{sed}}$ | 6:3.4.2 | Direct in [`hru_urban.f90#L138-L147`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L138-L147) and [`hru_urbanhr.f90#L97-L110`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L97-L110). |
| Wash-off rate coefficient $k_{\text{w}}$ | 6:3.4.3 | Modified: [`hru_urban.f90#L131-L138`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L131-L138) converts `qp_cms` to mm/h with estimated storm duration; [`hru_urbanhr.f90#L87-L99`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L87-L99) uses interval runoff rate `qdt` and step duration. |
| Solids and nutrient load conversion $L_{\text{sed}}, L_i$ | Unnumbered | Direct in [`hru_urban.f90#L147-L150`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L147-L150) and [`hru_urbanhr.f90#L110-L113`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L110-L113) (subdaily `tno3` truncated to integer). |
| Runoff thresholds, caps, and zero floor | Code-only safeguard | `surfq > 0.1` mm daily (`qdt > 0.025` mm/h subdaily), 24 h duration and exponent caps in `hru_urban`, and `1.e-6` kg/curb km stock floor in both routines. |
| Daily sediment vs. silt area scaling | Modified | [`hru_urban.f90#L153-L159`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L153-L159) scales only `silyld` by `area_ha` while leaving `sedyld` unscaled (suspected defect). |
| Subdaily sediment transfer to HRU hydrograph | Not implemented | [`hru_urbanhr.f90#L115`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L115) writes `ubntss(k)`, which has no downstream reader; [`hru_hyds.f90#L67`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L67) exports `sedyld`. |

#### Daily and subdaily implementations

[`urban_parm_read.f90#L41-L44`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/urban_parm_read.f90#L41-L44) loads `urban.urb` into [`urban_data_module.f90#L5-L16`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/urban_data_module.f90#L5-L16), and [`hru_control.f90#L589-L596`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L589-L596) dispatches by `time%step`. In [`hru_urban.f90#L122-L150`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L122-L150), daily `buildup_washoff` computes peak depth rate `qp_cms * 3.6 / hru(j)%km`, estimates storm duration `4.605 / (-2 * Log(1 - precip_half_hr)) + tconc(j)` (capped at `24.` h), caps `urbk * turo` at `24.`, inverts Eq. 6:3.4.1 into `twash(j)` (or adds `1.` d when `surfq <= 0.1` mm at [`#L173-L177`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L173-L177)), and computes solids and nutrient loads:

[`hru_urban.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L147-L150)

```fortran
          sus_sol = Max(0., (dirto - dirt) * urbdb(ulu)%curbden)
          tn = urbdb(ulu)%tnconc * sus_sol / 1.e6
          tp = urbdb(ulu)%tpconc * sus_sol / 1.e6
          tno3 = urbdb(ulu)%tno3conc * sus_sol / 1.e6
```

Daily `tno3` is real ([`hru_urban.f90#L84`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L84)). Nitrogen is split into `tno3` and `tn - tno3` (organic N), phosphorus is split 75/25 between organic and soluble P, and all four are blended by `urbdb(ulu)%fimp` ([`hru_urban.f90#L165-L172`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L165-L172)). However, `sedyld(j)` omits the `hru(j)%area_ha` factor applied to `silyld(j)` even though `sedyld` is accumulated and routed in metric tons ([`hru_control.f90#L873-L877`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L873-L877), [`hru_hyds.f90#L67`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L67), [`#L85`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L85)):

[`hru_urban.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L153-L154)

```fortran
          sedyld(j) = (.001 * sus_sol) * urbdb(ulu)%fimp +            &
                                   sedyld(j) * (1. - urbdb(ulu)%fimp)
```

[`hru_urban.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L158-L159)

```fortran
          silyld(j) = (.001 * sus_sol * hru(j)%area_ha) *                         &
                     urbdb(ulu)%fimp + silyld(j) * (1. - urbdb(ulu)%fimp)
```

In subdaily runs, [`hru_urbanhr.f90#L78-L126`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L78-L126) bypasses `urb_ro`, uses step impervious runoff rate `qdt` (`> 0.025` mm/h with `surfq > 0.1` mm), and adds `time%dtm / 1440.` to `twash(j)` on non-qualifying steps:

[`hru_urbanhr.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L110-L115)

```fortran
              sus_sol = Max(0., (dirto - dirt) * urbdb(ulu)%curbden)
              tn = urbdb(ulu)%tnconc * sus_sol / 1.e6
              tp = urbdb(ulu)%tpconc * sus_sol / 1.e6
              tno3 = urbdb(ulu)%tno3conc * sus_sol / 1.e6

              ubntss(k) = (.001*sus_sol*hru(j)%area_ha)*urbdb(ulu)%fimp
```

Three suspected defects recorded in [MODEL_ISSUES.md](../../../../../MODEL_ISSUES.md) affect these paths: `hru_urban` omits `area_ha` from `sedyld`; `hru_urbanhr` declares `tno3` as `integer` ([`hru_urbanhr.f90#L76`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L76), truncating fractional kg N/ha and distorting `tn - tno3`); and `hru_urbanhr` writes `ubntss(k)` with no downstream reader while repeatedly reweighting earlier step nutrient contributions by `1 - fimp`. Daily `hru_urban` also has no `hru_sweep` call; see [Street Cleaning](street-cleaning.md).

#### Input parameter mapping

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Stored and pre-event solids $S, S_0$ | `dirt`, `dirto` | Evaluated via `dirtmx * twash / (thalf + twash)` (kg per curb km) |
| Max solids and half-time $S_{\max}, t_{\text{half}}$ | `urbdb(ulu)%dirtmx`, `%thalf` | Input ([dirt_max](../../../../introduction-1/databases/urban.urb/dirt_max.md), [t_halfmax](../../../../introduction-1/databases/urban.urb/t_halfmax.md)) |
| Effective buildup age $t_{\text{d}}$ | `twash(j)` | Inverted after wash-off or incremented on dry steps (days) |
| Wash-off solids mass $Y_{\text{sed}}$ | `dirto - dirt` | Solids removed before curb-density scaling (kg per curb km) |
| Removal rate $k_{\text{w}}$, duration $t$, and coefficient $c_{\text{w}}$ | `urbdb%urbcoef * q_rate`, `turo` / step duration, `urbdb(ulu)%urbcoef` | Input ([urb_wash](../../../../introduction-1/databases/urban.urb/urb_wash.md), [pcp_hhr](../../../../introduction-1/climate/weather-wgn.cli/pcp_hhr.md)) |
| Runoff rate $q_{\text{peak}}$ | `qp_cms * 3.6 / hru(j)%km` or `qdt` | Input ([area](../../../../introduction-1/connectivity/hru.con/area.md)) or subdaily `ubnrunoff` (mm/h) |
| Solids load and curb density $L_{\text{sed}}, \rho_{\text{curb}}$ | `sus_sol`, `urbdb(ulu)%curbden` | Input ([curb_den](../../../../introduction-1/databases/urban.urb/curb_den.md); kg/ha, curb km/ha) |
| Constituent loads and concentrations $L_i, C_i$ | `tn`, `tno3`, `tp`; `%tnconc`, `%tno3conc`, `%tpconc` | Input ([conc_totn](../../../../introduction-1/databases/urban.urb/conc_totn.md), [conc_no3](../../../../introduction-1/databases/urban.urb/conc_no3.md), [conc_totp](../../../../introduction-1/databases/urban.urb/conc_totp.md)) |
| Urban dispatch, weighting, and steps | `urb_ro`, `urb_ro-1`, `urbdb(ulu)%fimp`, `time%step` | Input ([urb_ro](../../../../introduction-1/landuse-and-management/landuse.lum/urb_ro.md), [urb_ro-1](../../../../introduction-1/landuse-and-management/landuse.lum/urb_ro-1.md), [frac_imp](../../../../introduction-1/databases/urban.urb/frac_imp.md), [step](../../../../introduction-1/simulation-settings/time.sim/step.md)) |

### Changes from SWAT 2009

* SWAT+ retains the SWAT 2009 Michaelis–Menten buildup curve and exponential wash-off equations for daily simulations.
* SWAT+ treats surface runoff of 0.1 mm or less as a dry day for buildup updates and adds a subdaily wash-off path driven by interval connected-impervious runoff rates and step durations.

### Related literature

* Neitsch et al. (2011), Section 6:3.4, Eqs. 6:3.4.1–6:3.4.3 and Figure 6:3-1, pp. 386–389, presents the buildup/washoff equations and historical wash-off coefficient ranges. Included in the [theory references](../../../references.md). [SWAT 2009 Theoretical Documentation, pp. 387–389](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=414).
* Huber and Dickinson (1988), SWMM Version 4 User's Manual, provides the exponential wash-off formulation (included in the [theory references](../../../references.md)).
