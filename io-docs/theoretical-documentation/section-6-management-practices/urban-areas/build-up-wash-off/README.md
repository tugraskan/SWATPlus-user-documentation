# Build Up/Wash Off

Dust, dirt, and other solids accumulate on impervious urban surfaces between runoff events. Runoff carries some of that material into the drainage system, leaving the rest available for future events. The urban land type determines the accumulation curve, curb density, wash-off coefficient, and nutrient concentrations. Pervious surfaces contribute through the ordinary soil erosion and nutrient routines.

The Michaelis-Menten build-up curve rises quickly when the surface is nearly clean and approaches a finite maximum:

$$
S = \frac{S_{\max} t_{\text{d}}}{t_{\text{half}} + t_{\text{d}}}
\qquad \text{6:3.4.1}
$$

where:

- $S$ is the stored mass of solids per curb length (kg per curb km).
- $S_{\max}$ is the maximum storage for the land type (kg per curb km).
- $t_{\text{d}}$ is the effective build-up time (days).
- $t_{\text{half}}$ is the time required to reach half of the maximum from a clean surface (days).

![Figure 6:3-1. Build-up function for solids in urban areas.](../../../../.gitbook/assets/ua3.jpg)

For a runoff event with a constant effective removal rate, cumulative wash-off increases with elapsed time:

$$
Y_{\text{sed}} = S_0\left[1-\exp(-k_{\text{w}}t)\right]
\qquad \text{6:3.4.2}
$$

where:

- $Y_{\text{sed}}$ is the mass washed off per curb length by time $t$ (kg per curb km).
- $S_0$ is the pre-event mass per curb length (kg per curb km).
- $k_{\text{w}}$ is the wash-off rate coefficient (1/h).
- $t$ is the elapsed runoff time (h).

The daily formulation estimates the removal rate from the peak runoff rate:

$$
k_{\text{w}} = c_{\text{w}}q_{\text{peak}}
\qquad \text{6:3.4.3}
$$

where:

- $k_{\text{w}}$ is the wash-off rate coefficient (1/h).
- $c_{\text{w}}$ is the wash-off coefficient (1/mm).
- $q_{\text{peak}}$ is the peak runoff rate expressed as a depth per hour (mm/h).

The historical coefficient of 0.18 per mm approximates 90% removal during an hour with 13 mm of runoff. SWAT 2009 also reports later estimates of 0.002 to 0.26 per mm and cites Huber and Dickinson for a range of 0.039 to 0.390 per mm that produced sediment concentrations similar to observations. The coefficient can be fitted to local measurements.

In a daily simulation, the elapsed runoff time combines the storm duration with the time of concentration. The storm duration follows from the share of daily rain that falls in the most intense half hour, assuming an exponential rainfall intensity distribution:

$$
t = \frac{4.605}{-2\ln(1-\alpha_{0.5})} + t_{\text{conc}} \qquad \text{6:3.4.4}
$$

where:

- $t$ is the elapsed runoff time (h).
- $\alpha_{0.5}$ is the fraction of daily rain falling in the half hour of highest intensity (dimensionless).
- $t_{\text{conc}}$ is the time of concentration of the HRU (h).

The runoff time does not exceed 24 hours. With sub-daily time steps, the runoff rate and duration of each step are used in place of the daily peak rate and storm duration.

Curb length density converts sediment loss to a load per unit impervious area. Multiplying that load by the nutrient concentration of the solids gives the associated nutrient load:

$$
L_{\text{sed}} = \rho_{\text{curb}}Y_{\text{sed}} \qquad \text{6:3.4.5}
$$

where:

- $L_{\text{sed}}$ is the sediment load (kg/ha of impervious area).
- $\rho_{\text{curb}}$ is the curb length density (curb km/ha).
- $Y_{\text{sed}}$ is the mass washed off per curb length by time $t$ (kg per curb km).

$$
L_i = 10^{-6} C_i L_{\text{sed}} \qquad \text{6:3.4.6}
$$

where:

- $L_i$ is the load of constituent $i$ (kg N or P per ha of impervious area).
- $C_i$ is the constituent concentration (mg N or P per kg of sediment).
- $L_{\text{sed}}$ is the sediment load (kg/ha of impervious area).

The factor $10^{-6}$ converts milligrams to kilograms.

After partial wash-off or [street cleaning](street-cleaning.md), the remaining solids correspond to an earlier point on the build-up curve. Solving the build-up curve for time gives the new effective age:

$$
t_{\text{d}} = \frac{t_{\text{half}}\,S}{S_{\max}-S} \qquad \text{6:3.4.7}
$$

where:

- $t_{\text{d}}$ is the effective build-up time (days).
- $t_{\text{half}}$ is the time required to reach half of the maximum from a clean surface (days).
- $S$ is the stored mass of solids per curb length (kg per curb km).
- $S_{\max}$ is the maximum storage for the land type (kg per curb km).

Accumulation resumes from that effective age. The [urban areas overview](../README.md) describes how the impervious load is combined with the load from pervious surfaces.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 6:3.4.1 Build-up of solids | $S = \frac{S_{\max} t_{\text{d}}}{t_{\text{half}} + t_{\text{d}}}$ | **Direct**. [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L127-L144) and [hru_urbanhr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L90-L104) use the curve for initial solids and its inverse after wash-off. |
| 6:3.4.2 Cumulative wash-off | $Y_{\text{sed}} = S_0\left[1-\exp(-k_{\text{w}}t)\right]$ | **Direct**. Both paths calculate the remaining mass and subtract it from the initial mass. See [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L138-L147) and [hru_urbanhr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L97-L110). |
| 6:3.4.3 Wash-off rate | $k_{\text{w}} = c_{\text{w}}q_{\text{peak}}$ | **Modified**. [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L131-L138) uses peak discharge converted to mm/h and an estimated duration. [hru_urbanhr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L87-L99) uses the interval runoff rate and duration. |
| 6:3.4.4 Daily runoff duration | $t = \frac{4.605}{-2\ln(1-\alpha_{0.5})} + t_{\text{conc}}$ | **Direct**. [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L133-L136) caps the total at 24 h. |
| 6:3.4.5 Sediment load | $L_{\text{sed}} = \rho_{\text{curb}}Y_{\text{sed}}$ | **Direct**. [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L147-L150) and [hru_urbanhr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L110-L113) multiply by curb density and apply the sediment concentrations. |
| 6:3.4.6 Constituent load | $L_i = 10^{-6} C_i L_{\text{sed}}$ | **Direct**. Applied to total nitrogen, nitrate, and total phosphorus. [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L148-L150) |
| 6:3.4.7 Effective build-up age | $t_{\text{d}} = \frac{t_{\text{half}}\,S}{S_{\max}-S}$ | **Direct**. Applied after wash-off and after sweeping. [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L143-L144) |
| Wash-off thresholds, caps, and small residuals | Not an equation | **Code-only safeguard**. [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L124-L141) applies the daily threshold, 24 h duration cap, and exponent cap of 24. [hru_urbanhr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L87-L100) uses both thresholds and has no analogous exponent cap. Both zero remaining stocks below `1.e-6` kg per curb km. |
| Daily sediment and silt area scaling | Not an equation | **Modified**. [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L152-L159) converts only the silt addition to a mass using HRU hectares. Suspected bug. |
| Subdaily nitrate load | Not an equation | **Modified**. [hru_urbanhr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L73-L76) and [hru_urbanhr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L110-L119) truncate nitrate by assigning the load to an integer. Suspected bug. |
| Subdaily sediment load delivered to the HRU hydrograph | Not an equation | **Not implemented**. [hru_urbanhr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L113-L119) stores the impervious sediment in `ubntss`. [hru_hyds.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L65-L71) exports `sedyld`. The missing transfer is a suspected bug. |
| Street sweeping | Not an equation | **Modified**. The daily routine has no sweep call. Subdaily sweep checks are described under [Street Cleaning](street-cleaning.md). |

[urban_parm_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/urban_parm_read.f90#L41-L44) reads the urban database record into the fields declared in [urban_data_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/urban_data_module.f90#L5-L16). [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L589-L596) dispatches HRUs with an urban land type by time step. The daily routine checks for `buildup_washoff` in [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L122-L128). The subdaily routine proceeds directly to build-up/wash-off in [hru_urbanhr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L78-L99).

#### Daily build-up and wash-off

[hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L124-L144) washes off solids when HRU surface runoff exceeds 0.1 mm. It converts peak discharge to depth rate as `qp_cms * 3.6 / hru(j)%km` and uses this rate in the wash-off rate equation. It estimates storm duration as `4.605 / (-2 * log(1 - precip_half_hr))`, adds HRU time of concentration, caps the effective runoff duration at 24 h, and caps the dimensionless decay exponent at 24. It computes the solids remaining and solves the build-up curve backwards to store the effective age in `twash`. On days with surface runoff at or below 0.1 mm, [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L173-L177) adds one day to `twash`.

[`hru_urban.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L127-L144) contains the build-up curve, wash-off, and effective age:

```fortran
          !! calculate amount of dirt on streets prior to wash-off
          dirt = urbdb(ulu)%dirtmx * twash(j) / (urbdb(ulu)%thalf + twash(j))
          dirto = dirt

          !! calculate wash-off of solids
          urbk = urbdb(ulu)%urbcoef * (qp_cms * 3.6 / hru(j)%km)
                                     !! expression in () qp_cms in mm/hr
          rp1 = -2. * Log(1.- wst(iwst)%weat%precip_half_hr)
          durf = 4.605 / rp1
          turo = durf + tconc(j)
          if (turo > 24.) turo = 24.
          xx = urbk * turo
          if (xx > 24.) xx = 24.
          dirt = dirt * Exp (-xx)
          if (dirt < 1.e-6) dirt = 0.0

          !! set time to correspond to lower amount of dirt
          twash(j) = urbdb(ulu)%thalf * dirt / (urbdb(ulu)%dirtmx -dirt)
```

[hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L147-L150) applies curb density and the three sediment concentrations:

```fortran
          sus_sol = Max(0., (dirto - dirt) * urbdb(ulu)%curbden)
          tn = urbdb(ulu)%tnconc * sus_sol / 1.e6
          tp = urbdb(ulu)%tpconc * sus_sol / 1.e6
          tno3 = urbdb(ulu)%tno3conc * sus_sol / 1.e6
```

The daily routine uses real-valued `tno3` in [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L80-L84). It assigns total nitrogen minus nitrate nitrogen to organic nitrogen and splits total phosphorus 75% to organic phosphorus and 25% to soluble phosphorus. These nutrient terms are weighted by the impervious fraction, and the prior terms by the pervious fraction, in [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L165-L172).

[hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L152-L159) applies different area scaling to the two sediment terms.

[hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L153-L154)

```fortran
          sedyld(j) = (.001 * sus_sol) * urbdb(ulu)%fimp +            &
                                   sedyld(j) * (1. - urbdb(ulu)%fimp)
```

[hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L158-L159)

```fortran
          silyld(j) = (.001 * sus_sol * hru(j)%area_ha) *                         &
                     urbdb(ulu)%fimp + silyld(j) * (1. - urbdb(ulu)%fimp)
```

The impervious contribution to `sedyld` is in metric tons per HRU hectare after weighting by `fimp`. The contribution to `silyld` also multiplies by `hru(j)%area_ha`, giving metric tons over the impervious portion of the HRU. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L874-L877) accumulates the existing total sediment load as a mass and divides it by HRU hectares to report metric tons per hectare. [hru_hyds.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L65-L71) and [hru_hyds.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L84-L88) transfer total sediment and silt as load values without an area conversion, so the urban addition to total sediment omits the area factor applied to silt (suspected bug).

#### Subdaily build-up and wash-off

[hru_urbanhr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L87-L104) derives the interval impervious runoff rate in mm/h from `ubnrunoff` and the time step in minutes. Wash-off requires a rate above 0.025 mm/h and daily HRU runoff above 0.1 mm. The code uses this interval rate in place of the daily peak and the interval duration in hours in place of the estimated daily duration. The remaining stock sets the new effective age. Each interval that fails either threshold adds its duration in days to `twash` in [hru_urbanhr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L124-L126), even if another interval on the same day qualifies for wash-off.

[hru_urbanhr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L110-L115) computes subdaily concentrations and sediment mass:

```fortran
              sus_sol = Max(0., (dirto - dirt) * urbdb(ulu)%curbden)
              tn = urbdb(ulu)%tnconc * sus_sol / 1.e6
              tp = urbdb(ulu)%tpconc * sus_sol / 1.e6
              tno3 = urbdb(ulu)%tno3conc * sus_sol / 1.e6

              ubntss(k) = (.001*sus_sol*hru(j)%area_ha)*urbdb(ulu)%fimp
```

The database nitrate concentration is real in [urban_data_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/urban_data_module.f90#L13-L15). The subdaily assignment stores the resulting nitrate load in integer `tno3`, declared in [hru_urbanhr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L73-L76). Fortran truncates toward zero, so positive loads below 1 kg N/ha become zero, and the truncated value also enters the organic nitrogen calculation in [hru_urbanhr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L116-L123) (suspected bug).

The subdaily code writes the sediment mass for the impervious HRU area into `ubntss(k)`. The current code has initialization and writes for that array, with no downstream load consumer found. The subdaily nutrient update blends against the current HRU nutrient values on every qualifying interval in [hru_urbanhr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L116-L123). Each later qualifying interval therefore also weights the earlier interval contributions by the pervious fraction.

Inputs and state used on this page:

- Urban dispatch, weighting & steps: `urb_ro`, `urb_ro-1`, `urbdb(ulu)%fimp`, `time%step`. [`urb_ro`](../../../../introduction-1/landuse-and-management/landuse.lum/urb_ro.md), [`urb_ro-1`](../../../../introduction-1/landuse-and-management/landuse.lum/urb_ro-1.md), [`frac_imp`](../../../../introduction-1/databases/urban.urb/frac_imp.md), [`step`](../../../../introduction-1/simulation-settings/time.sim/step.md)

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Stored & pre-event solids $S, S_0$ | `dirt`, `dirto` | Evaluated via `dirtmx * twash / (thalf + twash)` in `hru_urban` / `hru_urbanhr` (kg per curb km) |
| Max solids & half-time $S_{\max}, t_{\text{half}}$ | `urbdb(ulu)%dirtmx`, `%thalf` | [`dirt_max`](../../../../introduction-1/databases/urban.urb/dirt_max.md) and [`t_halfmax`](../../../../introduction-1/databases/urban.urb/t_halfmax.md) in `urban.urb` |
| Effective build-up age $t_{\text{d}}$ | `twash(j)` | Inverted after washoff or incremented daily (`+ 1.` d in `hru_urban`, step fraction in `hru_urbanhr`; d) |
| Wash-off solids mass $Y_{\text{sed}}$ | `dirto - dirt` | Solids removed by runoff before curb-density multiplication (kg per curb km) |
| Removal rate $k_{\text{w}}$ and coefficient $c_{\text{w}}$ | `urbk`, `urbdb(ulu)%urbcoef` | [`urb_wash`](../../../../introduction-1/databases/urban.urb/urb_wash.md) in `urban.urb` |
| Peak / interval runoff rate $q_{\text{peak}}$ | `qp_cms * 3.6 / hru(j)%km` or step rate | Daily peak rate using [HRU area](../../../../introduction-1/connectivity/hru.con/area.md) (`km`) or subdaily `ubnrunoff` rate (mm/h) |
| Solids load & curb density $L_{\text{sed}}, \rho_{\text{curb}}$ | `sus_sol`, `urbdb(ulu)%curbden` | [`curb_den`](../../../../introduction-1/databases/urban.urb/curb_den.md) in `urban.urb` (curb km/ha; kg/ha) |
| Constituent loads & concs $L_i, C_i$ | `tn`, `tno3`, `tp`; `%tnconc`, `%tno3conc`, `%tpconc` | [`conc_totn`](../../../../introduction-1/databases/urban.urb/conc_totn.md), [`conc_no3`](../../../../introduction-1/databases/urban.urb/conc_no3.md), [`conc_totp`](../../../../introduction-1/databases/urban.urb/conc_totp.md) in `urban.urb` (`1.e6` mg/kg) |
| Duration $t$ and time of concentration $t_{\text{conc}}$ (h) | `turo`, `tconc(j)` | Capped at 24 h in the daily routine; time step in `hru_urbanhr` |
| Half-hour rain fraction $\alpha_{0.5}$ | `wst(iwst)%weat%precip_half_hr` | Generated or derived from [`pcp_hhr`](../../../../introduction-1/climate/weather-wgn.cli/pcp_hhr.md) |

### Changes from SWAT 2009

The daily path retains the SWAT 2009 build-up and exponential wash-off equations. It includes exactly 0.1 mm of surface runoff in the daily build-up branch. The subdaily path uses an interval runoff rate, increments build-up by fractions of a day on non-wash-off intervals, and carries its wash-off calculation across intervals. Its nitrate conversion loses fractional mass, and its sediment mass is stored separately from the load used by the HRU hydrograph. The daily path also estimates the runoff duration from the half-hour rainfall fraction and the time of concentration.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:3.4, Eq. 6:3.4.1–6:3.4.3 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Huber, W.C. and R.E. Dickinson. 1988. Storm water management model, version 4: user’s manual. U.S. Environmental Protection Agency, Athens, GA.
