# Urban Areas

Roofs, pavement, and storm drains alter how rainfall reaches streams. Impervious surfaces limit infiltration; direct hydraulic connections to drainage networks shorten runoff travel times, whereas runoff from disconnected impervious surfaces can pass over pervious soil and infiltrate before reaching a drain or channel.

Urban hydrology estimates runoff volume and timing using the Soil Conservation Service (SCS) curve number method or the Green & Ampt equation. Urban water-quality routines estimate sediment and nutrient loads using either empirical storm-runoff regression equations developed by the U.S. Geological Survey (USGS) or a buildup and washoff formulation modeled on the Storm Water Management Model (SWMM).

A daily urban calculation expresses the area-normalized constituent load from a hydrologic response unit (HRU) as an area-weighted sum of loads from impervious and pervious cover:

$$
L = f_{\text{tot}} L_{\text{imp}} + (1 - f_{\text{tot}}) L_{\text{perv}}
$$

where:

* $L$ is the combined load per unit HRU area (kg/ha; metric tons/ha for sediment),
* $L_{\text{imp}}$ is the load per unit area of impervious surface (kg/ha or metric tons/ha),
* $L_{\text{perv}}$ is the load per unit area of pervious surface (kg/ha or metric tons/ha), and
* $f_{\text{tot}}$ is the fraction of the HRU covered by impervious surfaces, including both connected and disconnected areas (dimensionless).

* [Characteristics of urban areas](characteristics-of-urban-areas.md)
* [Surface runoff from urban areas](surface-runoff-from-urban-areas.md)
* [USGS regression equations](usgs-regression-equations.md)
* [Build-up/wash-off](build-up-wash-off/README.md)
* [Street cleaning](build-up-wash-off/street-cleaning.md)

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Area-weighted daily urban load $L$ | Unnumbered | Direct in [`hru_urban.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L165-L172) (and `#L100-L119`, `#L153-L163`). |
| Daily regression vs. buildup/washoff | Direct | Selected via `hru(j)%luse%urb_ro` in [`hru_urban.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L91-L150). |
| Subdaily urban loading | Modified | [`hru_urbanhr.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L81-L127) runs buildup/washoff on each step and ignores the `usgs_reg` option. |
| Rain, runoff, and washoff thresholds | Code-only safeguard | Gates at `0.1` mm rain/runoff ([`hru_urban.f90#L94`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L94), [`#L124`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L124)) and `0.025` mm/h connected-impervious runoff rate ([`hru_urbanhr.f90#L87-L88`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L87-L88)). |
| Concentration caps (`hru_urb_bmp`) | Not implemented | Gated at [`hru_control.f90#L664-L667`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L664-L667); threshold arrays have no active nonzero writers. |

#### Dispatch, weighting, and known defects

Runoff is computed first: [`surface.f90#L48-L54`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L48-L54) invokes [`sq_volq.f90#L22-L27`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_volq.f90#L22-L27) when `precip_eff > 0.1` mm, selecting curve number (`gampt == 0`) or Green & Ampt. [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L589-L595) then dispatches daily or subdaily urban water-quality loading:

[`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L589-L595)

```fortran
        !! compute loadings from urban areas
        if (hru(j)%luse%urb_lu > 0) then
          if (time%step == 1) then
            call hru_urban ! daily simulation
          else
            call hru_urbanhr ! subdaily simulation J.Jeong 4/20/2009
          endif
```

In [`hru_urban.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L91-L177), `usgs_reg` runs when `w%precip > .1 .and. surfq(j) > .1`, and `buildup_washoff` runs when `surfq(j) > 0.1` (otherwise incrementing `twash(j)` by `1.`). Both branches blend impervious and pervious nutrient loads by `urbdb(ulu)%fimp`:

[`hru_urban.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L165-L172)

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

In [`hru_urbanhr.f90#L78-L127`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L78-L127), washoff executes whenever step connected-impervious runoff rate `qdt > 0.025` mm/h and `surfq(j) > 0.1` mm, advancing `twash(j)` by `time%dtm / 1440.` otherwise.

Known defects recorded in [MODEL_ISSUES.md](../../../../MODEL_ISSUES.md) include: daily `buildup_washoff` multiplies silt yield by `hru(j)%area_ha` while leaving `sedyld(j)` unscaled ([`hru_urban.f90#L153-L159`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L153-L159)); subdaily `hru_urbanhr` declares `tno3` as `integer` (truncating fractional kg/ha, [`hru_urbanhr.f90#L76`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L76), [`#L113`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L113)) and writes `ubntss(k)` without routing it into HRU `sedyld`; and dormant [`hru_urb_bmp.f90#L9-L50`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urb_bmp.f90#L9-L50) declares `xx` as `integer`, applies the combined soluble-N cap individually to `surqno3` and `latno3`, and overwrites `sedorgn` instead of `sedorgp` inside the particulate-P branch:

[`hru_urb_bmp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urb_bmp.f90#L46-L50)

```fortran
        if (sedpppm > orgp_con(j)) then
        sedorgn(j)= orgp_con(j) / xx
          sedminpa(j)= orgp_con(j) / xx
        sedminps(j)= orgp_con(j) / xx
        endif
```

#### Input parameter mapping

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Blended HRU load $L$ | Updated `sedyld`, `surqno3`, `sedorgn`, `sedorgp`, `surqsolp` | Weighted average in `hru_urban` / `hru_urbanhr` (kg/ha; `sedyld` metric tons/ha) |
| Impervious load $L_{\text{imp}}$ | `Regres(...)` or `sus_sol`, `tno3`, `tn`, `tp` | Daily `usgs_reg` / `buildup_washoff` or subdaily `hru_urbanhr` ([dirt_max](../../../introduction-1/databases/urban.urb/dirt_max.md), [t_halfmax](../../../introduction-1/databases/urban.urb/t_halfmax.md), [urb_wash](../../../introduction-1/databases/urban.urb/urb_wash.md), [curb_den](../../../introduction-1/databases/urban.urb/curb_den.md), [conc_totn](../../../introduction-1/databases/urban.urb/conc_totn.md), [conc_totp](../../../introduction-1/databases/urban.urb/conc_totp.md), [conc_no3](../../../introduction-1/databases/urban.urb/conc_no3.md)) |
| Pervious background load $L_{\text{perv}}$ | Pre-urban `sedyld`, `surqno3`, `sedorgn`, `sedorgp`, `surqsolp` | Upland HRU erosion and nutrient generation prior to urban weighting |
| Total impervious fraction $f_{\text{tot}}$ | `urbdb(ulu)%fimp` | Input ([frac_imp](../../../introduction-1/databases/urban.urb/frac_imp.md)) |
| Connected impervious cover | `urbdb(ulu)%fcimp` | Input ([frac_dc_imp](../../../introduction-1/databases/urban.urb/frac_dc_imp.md)) |
| Urban pointer, option, and steps | `urb_ro`, `gampt`, `time%step` | Input ([urb_ro-1](../../../introduction-1/landuse-and-management/landuse.lum/urb_ro-1.md), [urb_ro](../../../introduction-1/landuse-and-management/landuse.lum/urb_ro.md), [gampt](../../../introduction-1/basin-1/codes.bsn/gampt.md), [step](../../../introduction-1/simulation-settings/time.sim/step.md)) |

### Changes from SWAT 2009

* SWAT 2009 presented USGS storm regression and SWMM-style buildup/washoff as parallel options for urban runoff quality.
* SWAT+ provides both choices in the daily urban routine via land-use configuration, while subdaily simulations execute buildup and washoff using connected-impervious step runoff.

### Related literature

* Neitsch et al. (2011), Section 6:3, pp. 382–389, describes the urban runoff and loading methods. Included in the [theory references](../../references.md). [SWAT 2009 Theoretical Documentation, p. 382](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=409).
* Driver and Tasker (1988), USGS Open-File Report 88-191, provides the urban storm-runoff regression equations (included in the [theory references](../../references.md)).
* Huber and Dickinson (1988), SWMM version 4, provides the buildup/washoff framework (included in the [theory references](../../references.md)).
