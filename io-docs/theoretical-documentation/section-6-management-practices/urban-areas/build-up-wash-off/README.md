# Build Up/Wash Off

Dust, dirt, and other solids accumulate on impervious urban surfaces between runoff events. Runoff carries some of that material into the drainage system, leaving the rest available for future events. The urban land type determines the accumulation curve, curb density, wash-off coefficient, and nutrient concentrations. Pervious surfaces contribute through the ordinary soil erosion and nutrient routines.

The Michaelis-Menten build-up curve rises quickly when the surface is nearly clean and approaches a finite maximum:

$$
S = \frac{S_{\max} t_{\text{d}}}{t_{\text{half}} + t_{\text{d}}}
\qquad \text{6:3.4.1}
$$

where $S$ is the stored mass of solids per curb length (kg per curb km), $S_{\max}$ is the maximum storage for the land type (kg per curb km), $t_{\text{d}}$ is the effective build-up time (days), and $t_{\text{half}}$ is the time required to reach half of the maximum from a clean surface (days).

![Figure 6:3-1. Build-up function for solids in urban areas.](../../../../.gitbook/assets/ua3.jpg)

For a runoff event with a constant effective removal rate, cumulative wash-off increases with elapsed time:

$$
Y_{\text{sed}} = S_0\left[1-\exp(-k_{\text{w}}t)\right]
\qquad \text{6:3.4.2}
$$

where $Y_{\text{sed}}$ is the mass washed off per curb length by time $t$ (kg per curb km), $S_0$ is the pre-event mass per curb length (kg per curb km), $k_{\text{w}}$ is the wash-off rate coefficient (1/h), and $t$ is the elapsed runoff time (h).

The daily formulation estimates the removal rate from the peak runoff rate:

$$
k_{\text{w}} = c_{\text{w}}q_{\text{peak}}
\qquad \text{6:3.4.3}
$$

where $k_{\text{w}}$ is the wash-off rate coefficient (1/h), $c_{\text{w}}$ is the wash-off coefficient (1/mm), and $q_{\text{peak}}$ is the peak runoff rate expressed as a depth per hour (mm/h). The historical coefficient of 0.18 per mm approximates 90% removal during an hour with 13 mm of runoff. SWAT 2009 also reports later estimates of 0.002 to 0.26 per mm and cites Huber and Dickinson for a range of 0.039 to 0.390 per mm that produced sediment concentrations similar to observations. The coefficient can be fitted to local measurements.

Curb length density converts sediment loss to a load per unit impervious area. Multiplying that load by the nutrient concentration of the solids gives the associated nutrient load:

$$
L_{\text{sed}} = \rho_{\text{curb}}Y_{\text{sed}},
\qquad L_i = 10^{-6} C_i L_{\text{sed}}
$$

where:

- $L_{\text{sed}}$ is the sediment load (kg/ha of impervious area).
- $\rho_{\text{curb}}$ is the curb length density (curb km/ha).
- $Y_{\text{sed}}$ is the wash-off mass per curb length (kg per curb km).
- $L_i$ is the load of constituent $i$ (kg N or P per ha of impervious area).
- $C_i$ is the constituent concentration (mg N or P per kg of sediment).
- The index $i$ denotes total nitrogen, nitrate nitrogen, or total phosphorus. The factor $10^{-6}$ converts milligrams to kilograms.

After partial wash-off or [street cleaning](street-cleaning.md), the remaining solids correspond to an earlier point on the build-up curve. Accumulation resumes from that effective age.

### Source Code Implementation

[urban_parm_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/urban_parm_read.f90#L41-L44) reads the urban database record into the fields declared in [urban_data_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/urban_data_module.f90#L5-L16). [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L589-L596) dispatches HRUs with an urban land type by time step. The daily routine checks for `buildup_washoff` in [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L122-L128). The subdaily routine proceeds directly to build-up/wash-off in [hru_urbanhr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L78-L99).

#### Daily build-up and wash-off

[hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L124-L144) washes off solids when HRU surface runoff exceeds 0.1 mm. It converts peak discharge to depth rate as `qp_cms * 3.6 / hru(j)%km` and uses this rate in equation 6:3.4.3. It estimates storm duration as `4.605 / (-2 * log(1 - precip_half_hr))`, adds HRU time of concentration, caps the effective runoff duration at 24 h, and caps the dimensionless decay exponent at 24. It computes the solids remaining and solves equation 6:3.4.1 backwards to store the effective age in `twash`. On days with surface runoff at or below 0.1 mm, [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L173-L177) adds one day to `twash`.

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

The impervious contribution to `sedyld` is in metric tons per HRU hectare after weighting by `fimp`. The contribution to `silyld` also multiplies by `hru(j)%area_ha`, giving metric tons over the impervious portion of the HRU. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L874-L877) accumulates the existing total sediment load as a mass and divides it by HRU hectares to report metric tons per hectare. [hru_hyds.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L65-L71) and [hru_hyds.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L84-L88) transfer total sediment and silt as load values without an area conversion. This is a **suspected bug in 43ce5456**. The urban addition to total sediment is missing the area factor used for the urban addition to silt.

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

The database nitrate concentration is real in [urban_data_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/urban_data_module.f90#L13-L15). The subdaily assignment stores the resulting nitrate load in integer `tno3`, declared in [hru_urbanhr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L73-L76). Fortran truncates toward zero, so positive loads below 1 kg N/ha become zero. The truncated value also enters the organic nitrogen calculation in [hru_urbanhr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L116-L123). This is a **suspected bug in 43ce5456**.

The subdaily code writes the sediment mass for the impervious HRU area into `ubntss(k)`. The pinned source has initialization and writes for that array, with no downstream load consumer found. The subdaily nutrient update blends against the current HRU nutrient values on every qualifying interval in [hru_urbanhr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L116-L123). Each later qualifying interval therefore also weights the earlier interval contributions by the pervious fraction.

| Input | How SWAT+ uses it |
| --- | --- |
| [Urban land type](../../../../introduction-1/landuse-and-management/landuse.lum/urb_ro.md) and [urban loading method](../../../../introduction-1/landuse-and-management/landuse.lum/urb_ro-1.md) | Resolve the urban record and select `buildup_washoff` in the daily routine. Subdaily dispatch uses the urban index and time step. |
| [Maximum solids](../../../../introduction-1/databases/urban.urb/dirt_max.md) and [half-maximum time](../../../../introduction-1/databases/urban.urb/t_halfmax.md) | Supply `dirtmx` and `thalf` for the build-up curve and its inverse. |
| [Wash-off coefficient](../../../../introduction-1/databases/urban.urb/urb_wash.md) and [curb density](../../../../introduction-1/databases/urban.urb/curb_den.md) | Supply `urbcoef` and `curbden` to compute the decay rate and sediment load per hectare. |
| [Total nitrogen](../../../../introduction-1/databases/urban.urb/conc_totn.md), [nitrate nitrogen](../../../../introduction-1/databases/urban.urb/conc_no3.md), and [total phosphorus](../../../../introduction-1/databases/urban.urb/conc_totp.md) concentrations | Supply `tnconc`, `tno3conc`, and `tpconc` in mg/kg of sediment. |
| [Impervious fraction](../../../../introduction-1/databases/urban.urb/frac_imp.md) and [HRU area](../../../../introduction-1/connectivity/hru.con/area.md) | Supply the mixing weights and area conversion. Daily peak discharge is normalized by the full HRU area. |
| [Maximum half-hour precipitation](../../../../introduction-1/climate/weather-wgn.cli/pcp_hhr.md) | Weather generator input used upstream of the daily storm-profile calculation in [cli_initwgn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_initwgn.f90#L288-L300). The daily wash-off routine uses the estimated half-hour rainfall fraction from [climate_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/climate_control.f90#L243-L243). |
| [Time steps per day](../../../../introduction-1/simulation-settings/time.sim/step.md) | Selects daily or subdaily processing and determines the duration of the subdaily interval. |

| Equation or behavior | Status | SWAT+ at 43ce5456 |
| --- | --- | --- |
| 6:3.4.1, solids build-up and effective age | Direct | [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L127-L144) and [hru_urbanhr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L90-L104) use the curve for initial solids and its inverse after wash-off. |
| 6:3.4.2, exponential wash-off | Direct | Both paths calculate the remaining mass and subtract it from the initial mass. See [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L138-L147) and [hru_urbanhr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L97-L110). |
| 6:3.4.3, rate from runoff | Modified | [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L131-L138) uses peak discharge converted to mm/h and an estimated duration. [hru_urbanhr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L87-L99) uses the interval runoff rate and duration. |
| Wash-off thresholds, caps, and small residuals | Code-only safeguard | [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L124-L141) applies the daily threshold, 24 h duration cap, and exponent cap of 24. [hru_urbanhr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L87-L100) uses both thresholds and has no analogous exponent cap. Both zero remaining stocks below `1.e-6` kg per curb km. |
| Sediment and nutrient conversion | Direct | [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L147-L150) and [hru_urbanhr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L110-L113) multiply by curb density and apply the sediment concentrations. |
| Daily sediment and silt area scaling | Modified | [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L152-L159) converts only the silt addition to a mass using HRU hectares. Suspected bug. |
| Subdaily nitrate load | Modified | [hru_urbanhr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L73-L76) and [hru_urbanhr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L110-L119) truncate nitrate by assigning the load to an integer. Suspected bug. |
| Subdaily sediment load delivered to the HRU hydrograph | Not implemented | [hru_urbanhr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L113-L119) stores the impervious sediment in `ubntss`. [hru_hyds.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L65-L71) exports `sedyld`. The missing transfer is a suspected bug. |
| Street sweeping | Modified | The daily routine has no sweep call. Subdaily sweep checks are described under [Street Cleaning](street-cleaning.md). |

### Changes from SWAT 2009

The daily path retains the SWAT 2009 build-up and exponential wash-off equations. It includes exactly 0.1 mm of surface runoff in the daily build-up branch. The subdaily path uses an interval runoff rate, increments build-up by fractions of a day on non-wash-off intervals, and carries its wash-off calculation across intervals. Its nitrate conversion loses fractional mass, and its sediment mass is stored separately from the load used by the HRU hydrograph.

### Related literature

- **Tier B (Secondary checked)** Neitsch et al. (2011), SWAT 2009 Theoretical Documentation, pp. 386-389, gives equations 6:3.4.1-3 and the historical wash-off coefficient. The USACE HEC-HMS technical reference also reproduces these equations. [TR-406](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=414) and [HEC-HMS build-up/wash-off](https://www.hec.usace.army.mil/confluence/hmsdocs/hmstrm/erosion-and-sediment-transport-under-construction/erosion-methods/build-up-wash-off)
- **Tier C (Inherited)** Huber and Dickinson (1988), SWMM Version 4 User's Manual, is the reference cited by SWAT 2009 for the wash-off formulation. [Theory references](../../../references.md)
- **Tier E (Code-only safeguard)** The pinned routines supply the operative thresholds, caps, and small-load cutoff described above.
