# 2:1.1 Runoff Volume: SCS Curve Number Procedure

The SCS runoff equation is an empirical model that came into common use in the 1950s. It was the product of more than 20 years of studies involving rainfall-runoff relationships from small rural watersheds across the U.S. The model was developed to provide a consistent basis for estimating the amounts of runoff under varying land use and soil types (Rallison and Miller, 1981).

The SCS curve number equation is (Soil Conservation Service [SCS], 1972):

$$Q_{\text{surf}}=\frac{(R_{\text{day}}-I_a)^2}{(R_{\text{day}}-I_a+S)} \qquad \text{2:1.1.1}$$

where:

* $Q_{\text{surf}}$ is the accumulated runoff or rainfall excess (mm H2O),
* $R_{\text{day}}$ is the rainfall depth for the day (mm H2O),
* $I_a$ is the initial abstractions, which include surface storage, interception, and infiltration prior to runoff (mm H2O), and
* $S$ is the retention parameter (mm H2O).

The retention parameter varies spatially due to changes in soils, land use, management, and slope, and temporally due to changes in soil water content (see [2:1.1.1 SCS Curve Number](2-1.1.1-scs-curve-number/README.md)). The retention parameter is defined as:

$$S=25.4\left(\frac{1000}{CN}-10\right) \qquad \text{2:1.1.2}$$

where:

* $S$ is the retention parameter (mm H2O), and
* $CN$ is the curve number for the day (dimensionless).

The initial abstraction, $I_a$, is commonly approximated as $0.2S$, and equation 2:1.1.1 becomes:

$$Q_{\text{surf}}=\frac{(R_{\text{day}}-0.2S)^2}{(R_{\text{day}}+0.8S)} \qquad \text{2:1.1.3}$$

where:

* $Q_{\text{surf}}$ is the surface runoff (mm H2O),
* $R_{\text{day}}$ is the daily rainfall depth (mm H2O), and
* $S$ is the retention parameter (mm H2O).

Runoff will only occur when $R_{\text{day}} > I_a$. A graphical solution of equation 2:1.1.3 for different curve number values is presented in Figure 2:1-1.

<figure><img src="../../../../.gitbook/assets/Figure2.1.1.png" alt="Line graph of surface runoff versus rainfall from 0 to 200 mm for SCS curve numbers 40, 50, 60, 70, 80, 90, and 100"><figcaption><p>Figure 2:1-1: Relationship of runoff to rainfall in SCS curve number method.</p></figcaption></figure>

### Urban Impervious Areas

When an HRU includes urban land use with directly connected impervious cover, SWAT+ computes runoff separately for the pervious fraction using the daily curve number $CN$ and for the directly connected impervious fraction using a fixed impervious curve number $CN_{\text{imp}} = 98$, then blends the two runoff depths:

$$Q_{\text{surf}} = (1 - f_{\text{imp,dc}})\,Q_{\text{perv}} + f_{\text{imp,dc}}\,Q_{\text{imp}}$$

where:

* $Q_{\text{surf}}$ is the composite HRU surface runoff (mm H2O),
* $f_{\text{imp,dc}}$ is the fraction of the HRU that is directly connected impervious area (dimensionless),
* $Q_{\text{perv}}$ is runoff from the pervious curve number $CN$ (mm H2O), and
* $Q_{\text{imp}}$ is runoff evaluated from equation 2:1.1.3 with $CN_{\text{imp}} = 98$ (mm H2O).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| SCS runoff equation | 2:1.1.1 | Conceptual form; SWAT+ evaluates equation 2:1.1.3 directly using $I_a = 0.2S$. |
| Retention parameter and runoff volume | 2:1.1.2–2:1.1.3 | Direct in [`sq_daycn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_daycn.f90#L34-L41), substituting `precip_eff` for $R_{\text{day}}$ and skipping [`sq_volq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_volq.f90#L23-L27) when `precip_eff <= 0.1` mm (`25400. / cnday(j) - 254.` equals $25.4(1000/CN - 10)$). |
| Urban impervious blending | Unnumbered | Direct in [`sq_daycn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_daycn.f90#L43-L55) using hardcoded `cnimp = 98.` and `urbdb(ulu)%fcimp`. |

In SWAT+, [`surface.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L45-L57) updates the daily curve number in [`sq_dailycn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_dailycn.f90#L41-L55) and, whenever `precip_eff > 0.1` mm, invokes [`sq_volq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_volq.f90#L23-L27). When [gampt](../../../../introduction-1/basin-1/codes.bsn/gampt.md) (`bsn_cc%gampt`) is `0`, `sq_volq` dispatches to [`sq_daycn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_daycn.f90#L34-L55) (otherwise it calls the [Green & Ampt infiltration routine](../2-1.2-runoff-volume-green-and-ampt-infiltration-method.md)).

When an HRU has an urban land-use link (`hru(j)%luse%urb_lu > 0`, set from [urban](../../../../introduction-1/landuse-and-management/landuse.lum/urb_ro.md) in `landuse.lum`; an unmatched name silently leaves `urb_lu` at `0` in [`plant_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L384-L385)), [`sq_daycn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_daycn.f90#L43-L55) blends pervious runoff with directly connected impervious runoff using [frac\_dc\_imp](../../../../introduction-1/databases/urban.urb/frac_dc_imp.md) (`urbdb(ulu)%fcimp`) in `urban.urb`. Note that [`sq_daycn.f90#L45`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_daycn.f90#L45) hardcodes `cnimp = 98.` rather than reading `urbdb(ulu)%urbcn2` ([urb\_cn](../../../../introduction-1/databases/urban.urb/urb_cn.md) in `urban.urb`).

In SWAT+, $R_{\text{day}}$ in equations 2:1.1.1 and 2:1.1.3 is replaced by effective precipitation `precip_eff`, which starts from daily rainfall in [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L133), accounts for snowfall and snowmelt in [`sq_snom.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_snom.f90#L54-L87), and adds landscape surface run-on in [`rls_routesurf.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/rls_routesurf.f90#L33). After `sq_volq`, if `surfq(j) > 0.` and [crack](../../../../introduction-1/basin-1/codes.bsn/crack.md) (`bsn_cc%crk`) is `1`, [`sq_crackflow.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_crackflow.f90#L34-L38) subtracts crack volume (using [perc\_crk](../../../../introduction-1/soils/soils.sol/perc_crk.md)), and [`surface.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L57) adds irrigation runoff `irrig(j)%runoff`.

Method dispatch in [`sq_volq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_volq.f90#L23-L27):

```fortran
      if (bsn_cc%gampt == 0) then
        call sq_daycn
      else
        call sq_greenampt
      end if
```

Runoff and urban impervious blending in [`sq_daycn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_daycn.f90#L34-L55):

```fortran
      r2 = 25400. / cnday(j) - 254.
      bb = .2 * r2
      pb = precip_eff - bb

      surfq(j) = 0.
      if (pb > 0.) then
        surfq(j) = pb * pb / (precip_eff + .8 * r2)
      end if

      if (hru(j)%luse%urb_lu > 0) then
        surfqimp = 0.
        cnimp = 98.
        r2 = 25400. / cnimp - 254.
        bb = .2 * r2
        pb = precip_eff - bb
        if (pb > 0.) then
          surfqimp = pb * pb / (precip_eff + .8 * r2)
        end if
        ulu = hru(j)%luse%urb_lu
        surfq(j) = surfq(j) * (1. - urbdb(ulu)%fcimp) +                 &
                                          surfqimp * urbdb(ulu)%fcimp
      end if
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $R_{\text{day}}$ | `precip_eff` | [pcp.cli](../../../../introduction-1/climate/pcp.cli-and-precipitation-data-files.md), snowmelt ([`sq_snom.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_snom.f90#L54-L87)), and run-on ([`rls_routesurf.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/rls_routesurf.f90#L33)) |
| $CN$ | `cnday(j)` | Calculated in [`sq_dailycn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_dailycn.f90#L41-L55) from [cntable.lum](../../../../introduction-1/landuse-and-management/cntable.lum/README.md) ([2:1.1.1.3](2-1.1.1-scs-curve-number/2-1.1.1.3-retention-parameter.md)) |
| $S$ | `r2` (`25400. / cnday(j) - 254.` pervious; `25400. / cnimp - 254.` impervious) | Computed inline in [`sq_daycn.f90#L34`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_daycn.f90#L34) and [`sq_daycn.f90#L46`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_daycn.f90#L46) |
| $I_a$ | `bb` (`0.2 * r2`) | Built-in `0.2` abstraction ratio in [`sq_daycn.f90#L35`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_daycn.f90#L35) and [`sq_daycn.f90#L47`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_daycn.f90#L47) |
| $f_{\text{imp,dc}}$ | `urbdb(ulu)%fcimp` | [frac\_dc\_imp](../../../../introduction-1/databases/urban.urb/frac_dc_imp.md) in `urban.urb` |
| $CN_{\text{imp}}$ | `cnimp` (`98.`) | Built-in constant in [`sq_daycn.f90#L45`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_daycn.f90#L45) ([urb\_cn](../../../../introduction-1/databases/urban.urb/urb_cn.md) in `urban.urb` is unused) |
| $Q_{\text{perv}}$ | `surfq(j)` prior to urban blending | Computed in [`sq_daycn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_daycn.f90#L38-L41) |
| $Q_{\text{imp}}$ | `surfqimp` | Computed in [`sq_daycn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_daycn.f90#L44-L51) |
| $Q_{\text{surf}}$ | `surfq(j)` | Calculated in [`sq_daycn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_daycn.f90#L34-L55), reduced in [`sq_crackflow.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_crackflow.f90#L34-L38), plus `irrig(j)%runoff` in [`surface.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L57) |

### Changes from SWAT 2009

* Equations `2:1.1.1` and `2:1.1.3` use effective precipitation (`precip_eff`, including snowmelt and landscape run-on) rather than raw daily rainfall, and runoff volume is skipped when `precip_eff <= 0.1` mm.
* Urban directly connected impervious area blending is linked through `landuse.lum` and `urban.urb` rather than legacy `.hru` urban flags, and uses a hardcoded impervious curve number of `98` without reading `urb_cn`.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §2:1.1, Eqs. 2:1.1.1–2:1.1.3, pp. 99–100. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=122)
* Rallison, R. E., and N. Miller. (1981). Past, present and future SCS runoff procedure. In V. P. Singh (Ed.), *Rainfall-Runoff Relationship*, pp. 353–364. Water Resources Publications, Littleton, CO.
* Soil Conservation Service (SCS). (1972). *National Engineering Handbook*, Section 4: Hydrology, Chapters 4–10. U.S. Department of Agriculture.
