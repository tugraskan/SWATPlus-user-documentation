# Urban Areas

Roofs, pavement, and storm drains change how rainfall reaches streams. Impervious surfaces limit infiltration. Direct connections to the drainage network shorten the runoff path, while runoff from disconnected surfaces may cross soil and infiltrate before reaching a drain or stream.

Urban hydrology estimates runoff depth and timing. Urban water-quality calculations estimate the sediment and nutrients carried by that runoff. Storm regression estimates constituent loads from storm and drainage-area characteristics. Buildup and washoff represent the accumulation of solids between runoff events and their removal during runoff.

A daily calculation can express an area-normalized constituent load as a weighted sum of the loads from impervious and pervious surfaces.

$$
L = f_{\text{tot}} L_{\text{imp}} + (1-f_{\text{tot}}) L_{\text{perv}} \qquad \text{6:3.1.1}
$$

where:

- $L$ is the load per unit area of the hydrologic response unit (HRU) (kg/ha).
- $f_{\text{tot}}$ is the fraction of the HRU that is impervious, including both connected and disconnected cover (dimensionless).
- $L_{\text{imp}}$ is the load per unit area of impervious surface (kg/ha).
- $L_{\text{perv}}$ is the load per unit area of pervious surface (kg/ha).

- [Characteristics of urban areas](characteristics-of-urban-areas.md)
- [Surface runoff from urban areas](surface-runoff-from-urban-areas.md)
- [USGS regression equations](usgs-regression-equations.md)

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 6:3.1.1 Load from impervious and pervious surfaces | $L = f_{\text{tot}} L_{\text{imp}} + (1-f_{\text{tot}}) L_{\text{perv}}$ | **Direct**. [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L165-L172) applies the displayed expression to nitrate and other nutrient terms in the washoff branch. |
| Daily regression and buildup/washoff | Not an equation | **Direct**. [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L91-L101) and [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L122-L150) evaluate the two daily loading options. |
| Sub-daily loading | Not an equation | **Modified**. [hru_urbanhr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L81-L104) applies washoff per step. The daily regression option is not evaluated on this path. |
| Rain, runoff, and washoff thresholds | Not an equation | **Code-only safeguard**. [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L93-L95), [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L122-L125), and [hru_urbanhr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L87-L88) gate their respective calculations. |
| Nitrate precision and daily sediment scaling | Not an equation | **Modified**. [hru_urbanhr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L109-L119) and [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L152-L159) show the suspected load calculation bugs described below. |
| Concentration caps | Not an equation | **Not implemented**. The call exists at [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L664-L667), but the concentration-limit arrays have no active nonzero producer. |

Runoff volume is computed before urban loading. [surface.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L45-L54) invokes runoff generation above the effective-precipitation threshold, and [sq_volq.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_volq.f90#L22-L27) selects the daily curve-number or Green–Ampt method. The separate loading dispatch uses the urban land-use index and number of steps per day.

[hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L589-L595)

```fortran
        !! compute loadings from urban areas
        if (hru(j)%luse%urb_lu > 0) then
          if (time%step == 1) then
            call hru_urban ! daily simulation
          else
            call hru_urbanhr ! subdaily simulation J.Jeong 4/20/2009
          endif
```

In the daily loading routine, [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L91-L101) selects USGS regression and requires both precipitation and runoff to exceed 0.1 mm. [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L122-L150) selects buildup and washoff, with washoff when runoff exceeds 0.1 mm. The nitrate blend below illustrates the daily weighting by total impervious cover. [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L173-L177) advances buildup time when runoff is at or below the threshold.

[hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L165-L172)

```fortran
          surqno3(j) = tno3 * urbdb(ulu)%fimp + surqno3(j) *           &
                                             (1. - urbdb(ulu)%fimp)
          sedorgn(j) = (tn - tno3) * urbdb(ulu)%fimp + sedorgn(j) *    &
                                             (1. - urbdb(ulu)%fimp)
          sedorgp(j) = .75 * tp * urbdb(ulu)%fimp + sedorgp(j)         &
                                           * (1. - urbdb(ulu)%fimp)
          surqsolp(j) = .25 * tp * urbdb(ulu)%fimp + surqsolp(j) *     &
                                             (1. - urbdb(ulu)%fimp)
```

The sub-daily routine has no selection on the daily loading option. [hru_urbanhr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L78-L99) uses connected-impervious runoff to drive washoff when its HRU-equivalent rate exceeds 0.025 mm/h and daily HRU runoff exceeds 0.1 mm. [hru_urbanhr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L109-L127) uses total impervious cover when scaling the solids and nutrient loads. The nitrate load is assigned to an integer at [hru_urbanhr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L75-L76) and [hru_urbanhr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L109-L119), truncating fractional kg/ha before weighting. The daily washoff code also scales its silt contribution by HRU area while leaving the corresponding total sediment contribution unscaled at [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L152-L159). Both are suspected bugs at the current code.

The concentration-cap routine is a separate water-quality step. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L656-L667) calls it only when the sum of five concentration limits is positive above the numerical threshold. Those arrays start at zero and have no active nonzero assignments in the current SWAT+ source. If reached, [hru_urb_bmp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urb_bmp.f90#L9-L10) and [hru_urb_bmp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urb_bmp.f90#L20-L39) use an integer conversion factor and apply the soluble nitrogen limit separately to both nitrate load terms after comparing their sum. The particulate phosphorus branch overwrites organic nitrogen while leaving organic phosphorus unchanged, a suspected assignment bug.

[hru_urb_bmp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urb_bmp.f90#L46-L50) tests the particulate phosphorus concentration before making these assignments.

[hru_urb_bmp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urb_bmp.f90#L47-L50)

```fortran
        sedorgn(j)= orgp_con(j) / xx
          sedminpa(j)= orgp_con(j) / xx
        sedminps(j)= orgp_con(j) / xx
        endif
```

Inputs and state used on this page:

- Connected impervious cover: `urbdb(ulu)%fcimp`. [`frac_dc_imp`](../../../introduction-1/databases/urban.urb/frac_dc_imp.md) in `urban.urb` (controls runoff partition feeding subdaily washoff)
- Urban pointer, option & steps: `urb_ro`, `gampt`, `time%step`. [`urb_ro-1`](../../../introduction-1/landuse-and-management/landuse.lum/urb_ro-1.md), [`urb_ro`](../../../introduction-1/landuse-and-management/landuse.lum/urb_ro.md), [`gampt`](../../../introduction-1/basin-1/codes.bsn/gampt.md), [`step`](../../../introduction-1/simulation-settings/time.sim/step.md)

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Blended HRU load $L$ | Updated `sedyld`, `surqno3`, `sedorgn`, `sedorgp`, `surqsolp` | Weighted average in `hru_urban` / `hru_urbanhr` (kg/ha; `sedyld` t/ha) |
| Impervious load $L_{\text{imp}}$ | `Regres(...)` or `sus_sol`, `tno3`, `tn`, `tp` | Daily `usgs_reg` / `buildup_washoff` (`hru_urban`) or subdaily `hru_urbanhr` (using [`dirt_max`](../../../introduction-1/databases/urban.urb/dirt_max.md), [`t_halfmax`](../../../introduction-1/databases/urban.urb/t_halfmax.md), [`urb_wash`](../../../introduction-1/databases/urban.urb/urb_wash.md), [`curb_den`](../../../introduction-1/databases/urban.urb/curb_den.md), [`conc_totn`](../../../introduction-1/databases/urban.urb/conc_totn.md), [`conc_totp`](../../../introduction-1/databases/urban.urb/conc_totp.md), [`conc_no3`](../../../introduction-1/databases/urban.urb/conc_no3.md)) |
| Pervious background load $L_{\text{perv}}$ | Pre-urban `sedyld`, `surqno3`, `sedorgn`, `sedorgp`, `surqsolp` | Upland HRU erosion and nutrient generation prior to urban weighting |
| Total impervious fraction $f_{\text{tot}}$ | `urbdb(ulu)%fimp` | [`frac_imp`](../../../introduction-1/databases/urban.urb/frac_imp.md) in `urban.urb` (weight in daily and subdaily loading) |

### Changes from SWAT 2009

SWAT 2009 chapter 6:3 presents the two loading methods together. In this SWAT+ source the two choices are available in the daily loading routine, while the multi-step routine runs buildup and washoff from the connected-impervious runoff series.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, chapter 6:3. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Driver, N.E. and G.D. Tasker. 1988. Techniques for estimation of storm-runoff loads, volumes, and selected constituent concentrations in urban watersheds in the United States. U.S. Dept. of the Interior, U.S. Geological Survey: Books and Open-File Reports Section 88-191.
- Huber, W.C. and R.E. Dickinson. 1988. Storm water management model, version 4: user’s manual. U.S. Environmental Protection Agency, Athens, GA.
