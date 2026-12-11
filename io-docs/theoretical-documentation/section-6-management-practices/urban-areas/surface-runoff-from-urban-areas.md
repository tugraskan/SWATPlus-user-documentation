# Surface Runoff from Urban Areas

Runoff from directly connected roofs and pavement enters the drainage network without first crossing pervious ground. Runoff from disconnected impervious surfaces may flow onto soil. The connected surface and the rest of the hydrologic response unit (HRU) therefore contribute runoff by different paths.

**Daily runoff**

The [curve-number method](../../section-2-hydrology/chapter-2-1-surface-runoff/2-1.1-runoff-volume-scs-curve-number-procedure/README.md) expresses the retention capacity as a function of curve number.

$$
S = \frac{25400}{CN} - 254
$$

where $S$ is potential retention (mm) and $CN$ is the dimensionless curve number. The constants 25400 and 254 express the inch-based relationship in millimetres.

With initial abstraction set to one fifth of retention, runoff begins when effective water input exceeds that abstraction.

$$
Q =
\begin{cases}
\dfrac{(P-0.2S)^2}{P+0.8S}, & P>0.2S \\
0, & P\le 0.2S
\end{cases}
$$

where $Q$ is generated runoff depth, $P$ is effective water input to the surface, and $S$ is potential retention (all in mm).

The directly connected fraction uses a curve number of 98. The remainder uses the HRU's moisture-adjusted curve number. The runoff depths from these two calculations are weighted by their respective areas.

$$
Q_{\text{HRU}} = (1-f_{\text{con}})Q_{\text{rem}} + f_{\text{con}} Q_{\text{con}}
$$

where $Q_{\text{HRU}}$ is generated runoff depth expressed over the whole HRU, $Q_{\text{rem}}$ and $Q_{\text{con}}$ are runoff depths over the remainder and connected impervious area, respectively (all in mm), and $f_{\text{con}}$ is the dimensionless fraction of the HRU that is directly connected impervious cover.

**Sub-daily runoff and delivery**

With Green–Ampt infiltration, water supplied in excess of infiltration contributes runoff over the remainder. Over the connected impervious area, rainfall in excess of the remaining initial abstraction contributes runoff. The same area-weighting expression applies to the two depths at each step. Surface runoff storage then releases a fraction of the available water and carries the balance forward. With multiple steps, the routed depths are summed to obtain the daily delivery.

**Historical composite curve number**

SWAT 2009 documented a composite curve number for the disconnected impervious and pervious portion. In that notation, the disconnected impervious fraction is the difference between total and connected impervious fractions.

$$
f_{\text{disc}} = f_{\text{tot}} - f_{\text{con}} \qquad \text{6:3.2.3}
$$

where $f_{\text{disc}}$, $f_{\text{tot}}$, and $f_{\text{con}}$ are the disconnected impervious, total impervious, and directly connected impervious fractions, respectively. All are dimensionless fractions of the whole HRU.

The low-imperviousness expression reduces the effect of impervious cover according to its disconnected share.

$$
CN_{\text{comp}} = CN_{\text{perv}} + f_{\text{tot}}(CN_{\text{imp}}-CN_{\text{perv}})
\left(1-\frac{f_{\text{disc}}}{2f_{\text{tot}}}\right),
\quad 0 < f_{\text{tot}} < 0.30 \qquad \text{6:3.2.1}
$$

where:

- $CN_{\text{comp}}$ is the composite curve number for average antecedent moisture conditions (dimensionless).
- $CN_{\text{perv}}$ is the pervious-area curve number for those conditions (dimensionless).
- $CN_{\text{imp}}$ is the impervious-area curve number for those conditions (dimensionless).
- $f_{\text{tot}}$ is the total impervious fraction of the HRU (dimensionless).
- $f_{\text{disc}}$ is the disconnected impervious fraction of the HRU (dimensionless).

The high-imperviousness expression weights all impervious cover the same way.

$$
CN_{\text{comp}} = CN_{\text{perv}} + f_{\text{tot}}(CN_{\text{imp}}-CN_{\text{perv}}),
\quad f_{\text{tot}} > 0.30 \qquad \text{6:3.2.2}
$$

where $CN_{\text{comp}}$, $CN_{\text{perv}}$, and $CN_{\text{imp}}$ are the dimensionless composite, pervious, and impervious curve numbers for average antecedent moisture conditions, and $f_{\text{tot}}$ is the dimensionless total impervious fraction of the HRU.

The printed SWAT 2009 conditions omit equality at 30% impervious cover. The underlying TR-55 procedure uses the high-cover treatment at 30% and above. A wholly pervious area has the pervious curve number.

### Source Code Implementation

#### Daily generation

[cn2_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cn2_init.f90#L17-L32) selects the baseline curve number by soil hydrologic group. [sq_dailycn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_dailycn.f90#L41-L55) calculates the current curve number from soil water, adjusts for frozen soil, and floors retention at 3 mm. [sq_daycn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_daycn.f90#L34-L41) evaluates the curve-number runoff equation for the remainder. The connected term uses a fixed 98, and the blend uses `fcimp`. The urban record's `urbcn2` is read but has no calculation use at this commit. Neither generation branch uses `fimp` to reconstruct a composite curve number.

[sq_daycn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_daycn.f90#L43-L51)

```fortran
      if (hru(j)%luse%urb_lu > 0) then
        surfqimp = 0.
        cnimp = 98.
        r2 = 25400. / cnimp - 254.
        bb = .2 * r2
        pb = precip_eff - bb
        if (pb > 0.) then
          surfqimp = pb * pb / (precip_eff + .8 * r2)
        end if
```

#### Sub-daily generation and routing

[hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L312-L321) calls surface hydrology when the HRU has no surface storage object. [surface.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L45-L54) runs generation only above 0.1 mm effective input, and [sq_volq.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_volq.f90#L22-L27) selects daily curve number when `gampt` is zero and Green–Ampt otherwise. [sq_greenampt.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_greenampt.f90#L92-L105) uses the current curve number to adjust the soil hydraulic conductivity. [sq_greenampt.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_greenampt.f90#L113-L130) computes infiltration excess for the remainder, while the connected impervious term uses station rainfall minus the updated urban abstraction, weighted by `fcimp` and floored at zero.

[sq_greenampt.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_greenampt.f90#L145-L150)

```fortran
           !runoff from impervious area with initial abstraction
           !ubnrunoff(k-1) = (wst(iwst)%weat%ts(k) - urb_abstinit(j)) * urbdb(ulu)%fcimp   orig
            ubnrunoff(k) = (wst(iwst)%weat%ts(k) - urb_abstinit(j)) * urbdb(ulu)%fcimp   !! nbs
           !if (ubnrunoff(k)<0) ubnrunoff(k) = 0.   orig
            if (ubnrunoff(k)<0) ubnrunoff(k) = 0.   !! nbs
         end if
```

[sq_greenampt.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_greenampt.f90#L152-L157) adds both contributions into the step depth and accumulates the generated daily depth. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L634-L635) calls the runoff-storage routine after generation. In [sq_surfst.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_surfst.f90#L45-L49) the daily path mixes generated and stored water and then releases the lag fraction. [sq_surfst.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_surfst.f90#L50-L68) applies storage and release at each Green–Ampt step and sums the released depths. [time_conc_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_conc_init.f90#L68-L75) initializes the release fraction using the basin runoff lag and the HRU time of concentration, with scaling for multiple steps.

[sq_surfst.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_surfst.f90#L59-L61)

```fortran
          !! new estimation of runoff and sediment reaching the main channel
          hhsurfq(j,k) = hhsurf_bs(1,j,k) * brt(j)
          hhsurf_bs(1,j,k) = hhsurf_bs(1,j,k) - hhsurfq(j,k)
```

On the traced surface path, [surface.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L48-L62) subtracts crack infiltration when enabled and adds irrigation runoff to `surfq`. The daily lag routine reads that adjusted depth. For Green–Ampt, [sq_crackflow.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_crackflow.f90#L33-L52) reduces `surfq` and `hhqday`, but the lag routine reads `hhsurfq`, which was assembled before those changes. The missing transfer of these adjustments to the routed step series is a suspected bug at this commit.

The pinned Green–Ampt code has a suspected units bug: [sq_greenampt.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_greenampt.f90#L98-L102) computes intensity in mm/h, while the comment at the `0.017` threshold describes mm/min. [sq_greenampt.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_greenampt.f90#L132-L149) updates abstraction with effective step water but computes the connected contribution from raw station rainfall. The abstraction recovery branch is inside the generation call, so it is skipped on days at or below the effective-input threshold. The successive substitution also starts at the step conductivity depth without adding prior cumulative infiltration at [sq_greenampt.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_greenampt.f90#L113-L129). These source behaviors are recorded in the model issue tracker.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Potential retention $S$ | `r2` (`25400. / cn - 254.`) | `sq_daycn` (`98.` for connected cover; moisture-adjusted [`cn2`](../../../introduction-1/landuse-and-management/landuse.lum/cn2.md) / [`hyd_grp`](../../../introduction-1/soils/soils.sol/hyd_grp.md) in `sq_dailycn` for remainder; mm) |
| Curve number $CN$ | `cnimp = 98.`, `cnday(j)` | Connected impervious fixed at `98.` ([`urb_cn`](../../../introduction-1/databases/urban.urb/urb_cn.md) `urbcn2` unused); remainder uses HRU CN |
| Runoff depths $Q, Q_{\text{rem}}, Q_{\text{con}}, Q_{\text{HRU}}$ | `surfq(j)`, `surfqimp`, `hhqday`, `ubnrunoff` | Daily `sq_daycn` or subdaily `sq_greenampt` (`ubnrunoff` = connected impervious; mm) |
| Effective water input $P$ | `precip_eff`, `wst%weat%ts(k)` | Effective rainfall in `surface`/`sq_daycn`; subdaily rainfall in `sq_greenampt` (mm) |
| Connected impervious fraction $f_{\text{con}}$ | `urbdb(ulu)%fcimp` | [`frac_dc_imp`](../../../introduction-1/databases/urban.urb/frac_dc_imp.md) in `urban.urb` (weights connected vs. remainder runoff) |
| Total & disconnected fractions $f_{\text{tot}}, f_{\text{disc}}$ | `urbdb(ulu)%fimp`; no `f_disc` runoff term | [`frac_imp`](../../../introduction-1/databases/urban.urb/frac_imp.md) (used in loading; `6:3.2.1`–`6:3.2.3` historical composite CN unimplemented) |
| Composite, pervious & impervious CNs $CN_{\text{comp}}, CN_{\text{perv}}, CN_{\text{imp}}$ | Historical SWAT 2009 only | Replaced by dual-path `(1 - fcimp)` remainder + `fcimp` connected (`cnimp = 98.`) calculation |
| Runoff switches, conductivity & lag | `gampt`, `step`, `k`, `urb_init_abst`, `surq_lag` | [`gampt`](../../../introduction-1/basin-1/codes.bsn/gampt.md), [`step`](../../../introduction-1/simulation-settings/time.sim/step.md), [`soil_k`](../../../introduction-1/soils/soils.sol/soil_k.md), [`urb_init_abst`](../../../introduction-1/basin-1/parameters.bsn/urb_init_abst.md), [`surq_lag`](../../../introduction-1/basin-1/parameters.bsn/surq_lag.md) |

| Equation or behavior | Status | Implementation |
| --- | --- | --- |
| Curve-number retention and runoff | Direct | [sq_daycn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_daycn.f90#L34-L51) evaluates both equations with a moisture-adjusted curve number for the remainder and 98 for connected cover. |
| Connected-area weighting | Direct | [sq_daycn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_daycn.f90#L52-L55) applies the daily blend. [sq_greenampt.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_greenampt.f90#L142-L154) uses the same area split for infiltration excess and connected runoff. |
| Green–Ampt connected runoff and abstraction | Modified | [sq_greenampt.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_greenampt.f90#L132-L154) uses a paved-surface abstraction calculation in parallel with infiltration and combines the two terms. The suspected threshold-unit and rainfall-input discrepancies are described above. |
| Historical composite curve number, 6:3.2.1 and 6:3.2.2 | Not implemented | [sq_dailycn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_dailycn.f90#L41-L55) and [sq_daycn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_daycn.f90#L34-L55) compute a moisture-adjusted HRU curve number and a separate fixed connected curve number. |
| Disconnected impervious fraction as an explicit runoff calculation, 6:3.2.3 | Not implemented | [sq_daycn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_daycn.f90#L52-L55) and [sq_greenampt.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_greenampt.f90#L142-L154) split by connected cover alone. |
| Runoff storage and release | Direct | [sq_surfst.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_surfst.f90#L45-L68) releases lagged runoff daily or per step. |
| Crack infiltration and irrigation runoff in Green–Ampt delivery | Modified | [surface.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L48-L62) adjusts the daily depth, while [sq_surfst.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_surfst.f90#L50-L68) routes the unchanged step series. |
| Precipitation gate, minimum retention, and nonnegative connected depth | Code-only safeguard | [surface.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L48-L54), [sq_dailycn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_dailycn.f90#L52-L55), and [sq_greenampt.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_greenampt.f90#L147-L149) set these limits. |

### Changes from SWAT 2009

SWAT 2009 described a composite curve-number adjustment using total and disconnected impervious cover. In this SWAT+ implementation, the remainder uses the ordinary HRU curve number in daily generation and the infiltration-excess calculation in Green–Ampt generation. The separately calculated connected term is blended into both paths. The daily connected curve number of 98 carries over from the documented SWAT 2009 treatment.

### Related literature

- Soil Conservation Service Engineering Division (1986), TR-55 chapter 2: Equations 2-1 through 2-4 give the curve-number runoff procedure, and Figures 2-3 and 2-4 give the graphical composite method and 30% boundary ([TR-55, p. 2-1](https://caee.webhost.utexas.edu/prof/maidment/CE365KSpr14/Docs/TR55Manual.pdf#page=13), [pp. 2-9 to 2-10](https://caee.webhost.utexas.edu/prof/maidment/CE365KSpr14/Docs/TR55Manual.pdf#page=21)).
- Neitsch et al. (2011), SWAT 2009 theory section 6:3.2, documents the numbered algebraic expressions for the TR-55 urban curve-number treatment ([SWAT 2009 theory, p. 384](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=411)).
- Green and Ampt (1911) is the underlying infiltration formulation cited in SWAT 2009.
- The `0.1` mm generation gate, `3` mm minimum retention, and non-negative connected runoff check above reflect numerical safeguards in the SWAT+ source code.

These publications are listed in the [shared references](../../references.md).
