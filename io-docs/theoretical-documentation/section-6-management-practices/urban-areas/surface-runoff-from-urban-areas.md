# Surface Runoff from Urban Areas

Runoff from directly connected roofs and pavement enters the drainage network without first crossing pervious ground. Runoff from disconnected impervious surfaces may flow onto soil. The connected surface and the rest of the hydrologic response unit (HRU) therefore contribute runoff by different paths.

**Daily runoff**

The [curve number method](../../section-2-hydrology/chapter-2-1-surface-runoff/2-1.1-runoff-volume-scs-curve-number-procedure/README.md) is evaluated twice. The directly connected impervious area uses a curve number of 98. The rest of the HRU, which includes both pervious land and disconnected impervious cover, uses the curve number adjusted for soil moisture. The two runoff depths are then weighted by the connected fraction and its complement. Section 2 gives the equations.

**Sub-daily runoff and delivery**

With [Green and Ampt infiltration](../../section-2-hydrology/chapter-2-1-surface-runoff/2-1.2-runoff-volume-green-and-ampt-infiltration-method.md), water supplied in excess of infiltration contributes runoff over the remainder. Over the connected impervious area, rainfall in excess of the remaining initial abstraction contributes runoff. The same area weighting applies to the two depths at each step. [Surface runoff storage](../../section-2-hydrology/chapter-2-1-surface-runoff/2-1.4-surface-runoff-lag.md) then releases a fraction of the available water and carries the balance forward.

**Disconnected impervious cover**

Runoff from a disconnected roof or parking area crosses pervious ground before it reaches a drain, and some of it infiltrates. TR-55 represents this effect with a composite curve number that lies between the pervious and impervious values. The composite rises with total impervious cover. When total cover is below 30%, it is reduced according to the disconnected share of that cover. SWAT 2009 documented this adjustment. SWAT+ does not apply it, so disconnected cover changes runoff only through the curve number assigned to the HRU.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Curve-number retention and runoff | Not an equation | **Direct**. [sq_daycn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_daycn.f90#L34-L51) evaluates both equations with a moisture-adjusted curve number for the remainder and 98 for connected cover. |
| Connected-area weighting | Not an equation | **Direct**. [sq_daycn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_daycn.f90#L52-L55) applies the daily blend. [sq_greenampt.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_greenampt.f90#L142-L154) uses the same area split for infiltration excess and connected runoff. |
| Green–Ampt connected runoff and abstraction | Not an equation | **Modified**. [sq_greenampt.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_greenampt.f90#L132-L154) uses a paved-surface abstraction calculation in parallel with infiltration and combines the two terms. The suspected threshold-unit and rainfall-input discrepancies are described below. |
| Historical composite curve number | Not an equation | **Not implemented**. [sq_dailycn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_dailycn.f90#L41-L55) and [sq_daycn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_daycn.f90#L34-L55) compute a moisture-adjusted HRU curve number and a separate fixed connected curve number. |
| Disconnected impervious fraction as an explicit runoff calculation | Not an equation | **Not implemented**. [sq_daycn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_daycn.f90#L52-L55) and [sq_greenampt.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_greenampt.f90#L142-L154) split by connected cover alone. |
| Runoff storage and release | Not an equation | **Direct**. [sq_surfst.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_surfst.f90#L45-L68) releases lagged runoff daily or per step. |
| Crack infiltration and irrigation runoff in Green–Ampt delivery | Not an equation | **Modified**. [surface.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L48-L62) adjusts the daily depth, while [sq_surfst.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_surfst.f90#L50-L68) routes the unchanged step series. |
| Precipitation gate, minimum retention, and nonnegative connected depth | Not an equation | **Code-only safeguard**. [surface.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L48-L54), [sq_dailycn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_dailycn.f90#L52-L55), and [sq_greenampt.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_greenampt.f90#L147-L149) set these limits. |

#### Daily generation

[cn2_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cn2_init.f90#L17-L32) selects the baseline curve number by soil hydrologic group. [sq_dailycn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_dailycn.f90#L41-L55) calculates the current curve number from soil water, adjusts for frozen soil, and floors retention at 3 mm. [sq_daycn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_daycn.f90#L34-L41) evaluates the curve-number runoff equation for the remainder, while connected impervious runoff with curve number 98 and `fcimp` weighting execute in `sq_daycn` (owned in [SCS Curve Number Procedure](../../section-2-hydrology/chapter-2-1-surface-runoff/2-1.1-runoff-volume-scs-curve-number-procedure/README.md)). The urban record's `urbcn2` is declared with default `98.0` and read into memory, yet has no calculation use in the current SWAT+ source (see [Characteristics of Urban Areas](characteristics-of-urban-areas.md) for `fimp` and `fcimp`). Neither generation branch uses `fimp` to reconstruct a composite curve number.

The basin switch selects the runoff method in [`sq_volq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_volq.f90#L22-L26):

```fortran
!! Compute surface runoff for day
      if (bsn_cc%gampt == 0) then
        call sq_daycn
      else
        call sq_greenampt
```

#### Sub-daily generation and routing

[hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L312-L321) calls surface hydrology when the HRU has no surface storage object. [surface.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L45-L54) runs generation only above 0.1 mm effective input, and [sq_volq.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_volq.f90#L22-L27) selects daily curve number when `gampt` is zero and Green–Ampt otherwise. [sq_greenampt.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_greenampt.f90#L92-L105) uses the current curve number to adjust the soil hydraulic conductivity. [sq_greenampt.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_greenampt.f90#L113-L130) computes infiltration excess for the remainder, while the connected impervious term uses station rainfall minus the updated urban abstraction, weighted by `fcimp` and floored at zero (see [Green and Ampt Infiltration Method](../../section-2-hydrology/chapter-2-1-surface-runoff/2-1.2-runoff-volume-green-and-ampt-infiltration-method.md) for the `sq_greenampt` implementation snippet).

[sq_greenampt.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_greenampt.f90#L152-L157) adds both contributions into the step depth and accumulates the generated daily depth. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L634-L635) calls the runoff-storage routine after generation. In [sq_surfst.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_surfst.f90#L45-L49) the daily path mixes generated and stored water and then releases the lag fraction. [sq_surfst.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_surfst.f90#L50-L68) applies storage and release at each Green–Ampt step and sums the released depths (owned in [Surface Runoff Lag](../../section-2-hydrology/chapter-2-1-surface-runoff/2-1.4-surface-runoff-lag.md)). [time_conc_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_conc_init.f90#L68-L75) initializes the release fraction using the basin runoff lag and the HRU time of concentration, with scaling for multiple steps.

On the traced surface path, [surface.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L48-L62) subtracts crack infiltration when enabled and adds irrigation runoff to `surfq`. The daily lag routine reads that adjusted depth. For Green–Ampt, [sq_crackflow.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_crackflow.f90#L33-L52) reduces `surfq` and `hhqday`, but the lag routine reads `hhsurfq`, which was assembled before those changes. The missing transfer of these adjustments to the routed step series is a suspected bug in the current SWAT+ source.

The Green–Ampt code has a suspected units bug: [sq_greenampt.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_greenampt.f90#L98-L102) computes intensity in mm/h, while the comment at the `0.017` threshold describes mm/min. [sq_greenampt.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_greenampt.f90#L132-L149) updates abstraction with effective step water but computes the connected contribution from raw station rainfall. The abstraction recovery branch is inside the generation call, so it is skipped on days at or below the effective-input threshold. The successive substitution also starts at the step conductivity depth without adding prior cumulative infiltration at [sq_greenampt.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_greenampt.f90#L113-L129).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Effective water input | `precip_eff`, `wst%weat%ts(k)` | Effective rainfall in `surface`/`sq_daycn`; subdaily rainfall in `sq_greenampt` (mm) |
| Connected impervious fraction | `urbdb(ulu)%fcimp` | [`frac_dc_imp`](../../../introduction-1/databases/urban.urb/frac_dc_imp.md) in `urban.urb` (weights connected vs. remainder runoff) |
| Total & disconnected fractions | `urbdb(ulu)%fimp`; no `f_disc` runoff term | [`frac_imp`](../../../introduction-1/databases/urban.urb/frac_imp.md) (used in loading) |
| Runoff switches, conductivity & lag | `gampt`, `step`, `k`, `urb_init_abst`, `surq_lag` | [`gampt`](../../../introduction-1/basin-1/codes.bsn/gampt.md), [`step`](../../../introduction-1/simulation-settings/time.sim/step.md), [`soil_k`](../../../introduction-1/soils/soils.sol/soil_k.md), [`urb_init_abst`](../../../introduction-1/basin-1/parameters.bsn/urb_init_abst.md), [`surq_lag`](../../../introduction-1/basin-1/parameters.bsn/surq_lag.md) |

### Changes from SWAT 2009

SWAT 2009 described a composite curve-number adjustment using total and disconnected impervious cover. In this SWAT+ implementation, the remainder uses the ordinary HRU curve number in daily generation and the infiltration-excess calculation in Green–Ampt generation. The separately calculated connected term is blended into both paths. The daily connected curve number of 98 carries over from the documented SWAT 2009 treatment.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:3.2, Eq. 6:3.2.1–6:3.2.3 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Soil Conservation Service Engineering Division. 1986. Urban hydrology for small watersheds. U.S. Department of Agriculture, Technical Release 55.
- Green, W.H., and G.A. Ampt. 1911. Studies on soil physics. Part I. The flow of air and water through soils. _The Journal of Agricultural Science_ 4(1):1–24. [DOI](https://doi.org/10.1017/S0021859600001441).
