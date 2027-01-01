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

In urban areas, paved surfaces that drain directly to the drainage system produce runoff separately from the rest of the land. The curve number method is applied to each part, and the two runoff depths are combined by area. See [Surface Runoff from Urban Areas](../../../section-6-management-practices/urban-areas/surface-runoff-from-urban-areas.md).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| SCS runoff equation | 2:1.1.1 | General form. SWAT+ calculates equation 2:1.1.3, which already includes $I_a = 0.2S$. |
| Retention parameter | 2:1.1.2 | Direct in [`sq_daycn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_daycn.f90#L34), with the constants multiplied out (`25400. / cnday(j) - 254.`). |
| Runoff volume | 2:1.1.3 | Direct in [`sq_daycn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_daycn.f90#L35-L41) for standard HRUs and in [`hru_lte_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_lte_control.f90#L139-L145) for simplified HRUs. |

For a standard hydrologic response unit (HRU) without a wetland or paddy, [`surface.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L45-L57) first updates the daily curve number. If effective precipitation is more than 0.1 mm, [`sq_volq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_volq.f90#L23-L27) then selects the runoff method from [gampt](../../../../introduction-1/basin-1/codes.bsn/gampt.md): `0` runs the calculation below, and any other value runs the [Green & Ampt method](../2-1.2-runoff-volume-green-and-ampt-infiltration-method.md).

Effective precipitation (`precip_eff`) takes the place of $R_{\text{day}}$. It starts as the day's [precipitation](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L133). Snowfall is then [removed and snowmelt added](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_snom.f90#L54-L87), and any surface run-on from other land areas is [added](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/rls_routesurf.f90#L33).

[`sq_daycn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_daycn.f90#L34-L41)

```fortran
      r2 = 25400. / cnday(j) - 254.
      bb = .2 * r2
      pb = precip_eff - bb

      surfq(j) = 0.
      if (pb > 0.) then
        surfq(j) = pb * pb / (precip_eff + .8 * r2)
      end if
```

For an HRU with an urban land use, [the next lines](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_daycn.f90#L43-L55) repeat the calculation with a curve number of 98 for the directly connected impervious area and combine the two results.

The runoff depth is then adjusted in two steps. If the [crack](../../../../introduction-1/basin-1/codes.bsn/crack.md) setting is on, [`sq_crackflow.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_crackflow.f90#L34-L38) subtracts the crack volume, down to zero. [`surface.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L57) then adds any irrigation runoff.

Simplified HRUs use the same equation with rain plus snowmelt, and without the 0.1 mm threshold. On days with an average temperature below 0 °C, [all precipitation is stored as snow](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_lte_control.f90#L123-L127) and runoff is zero.

[`hru_lte_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_lte_control.f90#L139-L145)

```fortran
            precipeff = precip + snowmelt
            xx = precipeff - a1 * r2
            IF (xx.gt.0.) THEN
              runoff = xx ** 2 / (precipeff + a2 * r2)
            ELSE
              runoff = 0.
            END IF
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $R_{\text{day}}$ | `precip_eff` (standard HRU), `precipeff` (simplified HRU) | Calculated from [precipitation](../../../../introduction-1/climate/pcp.cli-and-precipitation-data-files.md), snowmelt, and, for standard HRUs, surface run-on |
| $CN$ | `cnday(j)` | Calculated daily from the curve number for average moisture ([2:1.1.1.3](2-1.1.1-scs-curve-number/2-1.1.1.3-retention-parameter.md)) |
| $S$ | `r2` | Calculated from the daily curve number. Simplified HRUs calculate it [directly from soil water](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_lte_control.f90#L113-L120). |
| $I_a$ | `bb` (`.2 * r2`), `a1 * r2` | Built-in ratio of 0.2 |
| $Q_{\text{surf}}$ | `surfq(j)`, `runoff` | Calculated |

### Changes from SWAT 2009

* Surface run-on from other land areas is added to the day's precipitation before runoff is calculated.
* For standard HRUs, runoff is calculated only when effective precipitation is more than 0.1 mm.
* In urban areas, SWAT 2009 used a composite curve number for the land not directly connected to the drainage system. SWAT+ uses the ordinary daily curve number for that land.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §2:1.1, Eqs. 2:1.1.1–2:1.1.3, pp. 99–100. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=122)
* Rallison, R. E., and N. Miller. (1981). Past, present and future SCS runoff procedure. In V. P. Singh (Ed.), *Rainfall-Runoff Relationship*, pp. 353–364. Water Resources Publications, Littleton, CO.
* Soil Conservation Service (SCS). (1972). *National Engineering Handbook*, Section 4: Hydrology, Chapters 4–10. U.S. Department of Agriculture.
