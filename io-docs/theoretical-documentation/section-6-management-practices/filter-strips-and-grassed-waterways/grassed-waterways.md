# Grassed Waterways

A grassed waterway conveys concentrated field runoff through a shallow vegetated trapezoidal channel with nominal side slopes of eight horizontal units per unit of vertical rise. Unsubmerged grassed sides above the flowing water act as narrow filter strips for sheet-flow runoff, while suspended sediment remaining after side filtration can settle inside the wetted channel when its concentration exceeds transport capacity.

### Channel Hydraulics and Transport Capacity

The wetted area and perimeter of the trapezoidal cross section determine the hydraulic radius:

$$
A = (b + z y) y, \qquad P = b + 2 y \sqrt{1 + z^2}
$$

where:

* $A$ is the wetted cross-sectional area ($\text{m}^2$),
* $P$ is the wetted perimeter (m),
* $b$ is the channel bottom width (m),
* $y$ is the flow depth (m), and
* $z$ is the side slope (horizontal to vertical, dimensionless).

Manning's equation relates cross-section geometry, slope, and roughness to discharge:

$$
Q = \frac{A R_{\mathrm{h}}^{2/3} \sqrt{S}}{n}
$$

where:

* $Q$ is Manning discharge ($\text{m}^3/\text{s}$),
* $A$ is the wetted cross-sectional area ($\text{m}^2$),
* $R_{\mathrm{h}}$ is the hydraulic radius $A/P$ (m),
* $S$ is the longitudinal waterway slope (m/m), and
* $n$ is Manning's roughness coefficient ($\text{s\,m}^{-1/3}$).

At the waterway peak flow velocity, the sediment transport capacity gives the maximum suspended sediment concentration the flow can carry:

$$
C_{\mathrm{cap}} = k_{\mathrm{sed}} v^{1.5} \qquad \text{6:5.2.1}
$$

where:

* $C_{\mathrm{cap}}$ is the sediment transport capacity ($\text{Mg/m}^3$ in the mass balance; printed as $\text{mg/m}^3$ in SWAT 2009),
* $k_{\mathrm{sed}}$ is the empirical transport coefficient ($\text{Mg/m}^3$ per $(\text{m/s})^{1.5}$), and
* $v$ is the modeled peak flow velocity (m/s).

### Unsubmerged Side-Slope Filtration and Deposition

SWAT 2009 specifies the following regression for soluble pollutant removal on the unsubmerged waterway sides (adapted from White and Arnold, 2009):

$$
E_{\mathrm{sol,2009}} = 75.8 - 10.8 \log(D_{\mathrm{s}}) + 25.9 \log(K_{\mathrm{s}}) \qquad \text{6:5.2.2}
$$

where:

* $E_{\mathrm{sol,2009}}$ is the soluble pollutant removal (%),
* $D_{\mathrm{s}}$ is the daily runoff loading over the unsubmerged filtering area (mm/day), and
* $K_{\mathrm{s}}$ is the saturated hydraulic conductivity of the surface soil (mm/h).

The simplified runoff-only form removes the conductivity term and uses the natural logarithm of runoff loading:

$$
E_{\mathrm{sol}} = 95.6 - 10.79 \ln(D_{\mathrm{s}})
$$

where:

* $E_{\mathrm{sol}}$ is the soluble pollutant removal (%) before bounding, and
* $D_{\mathrm{s}}$ is the daily runoff loading over the effective unsubmerged filtering area (mm/day).

Side-slope sediment removal combines sediment loading with soluble removal:

$$
E_{\mathrm{sed}} = 79.0 - 1.04 L_{\mathrm{s}} + 0.213 E_{\mathrm{sol}} \qquad \text{6:5.2.3}
$$

where:

* $E_{\mathrm{sed}}$ is the side-slope sediment removal (%) before bounding,
* $L_{\mathrm{s}}$ is the daily sediment load over the effective filtering area ($\text{kg/m}^2$ per day; printed as kg/ha/day in SWAT 2009), and
* $E_{\mathrm{sol}}$ is the bounded soluble removal estimate (%).

When channel flow is sufficient for deposition, sediment carried above transport capacity settles inside the waterway:

$$
M_{\mathrm{dep}} = \max\!\left(0, \min\!\left(M_{\mathrm{in}}, M_{\mathrm{in}} - V C_{\mathrm{cap}}\right)\right)
$$

where:

* $M_{\mathrm{dep}}$ is the deposited sediment mass (Mg, or metric tons),
* $M_{\mathrm{in}}$ is the sediment entering the wetted channel after side filtration (Mg),
* $V$ is the daily runoff volume through the waterway ($\text{m}^3$), and
* $C_{\mathrm{cap}}$ is the sediment transport capacity ($\text{Mg/m}^3$).

Estimated soluble removal reduces dissolved constituent loads while total daily runoff volume passes through unchanged to preserve the watershed water balance.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Trapezoidal geometry and bankfull parameters | Unnumbered $A, P$ | Direct in [`ttcoef_wway.f90#L59-L92`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ttcoef_wway.f90#L59-L92) and [`smp_grass_wway.f90#L84-L102`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L84-L102) with `chsslope = 8.` (resetting `chsslope` if `b <= 0.`). |
| Manning's equation | Unnumbered $Q$ | Modified in [`qman.f90#L15-L21`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/qman.f90#L15-L21): uses exponent `.6666` and denominator `x3 + .001`. |
| Transport capacity and deposition | 6:5.2.1, $M_{\mathrm{dep}}$ | Direct in [`smp_grass_wway.f90#L147-L166`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L147-L166) when `chflow_m3 > 1.e-4` m³/s (comments say `mg`, arithmetic uses metric tons = Mg). |
| Soluble removal | 6:5.2.2, $E_{\mathrm{sol}}$ | Modified in [`smp_grass_wway.f90#L124-L130`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L124-L130): comments out Eq. 6:5.2.2 and evaluates `95.6 - 10.79 * Log(sf_depth)` clipped to `[0., 95.]`. |
| Side-slope sediment removal | 6:5.2.3 | Modified in [`smp_grass_wway.f90#L117-L135`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L117-L135): uses `sf_sed` in kg/m²/day with active `surq_remove`, clipped to `[0., 95.]`. |
| Effective side area and loading gap | Code-only safeguard | Suspected defect in [`smp_grass_wway.f90#L107-L125`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L107-L125): computes loadings only for `sf_area > 1.e-6` m² but enters the regression for any `sf_area > 0.`. |
| Delivery fraction bounds and nutrient scaling | Modified | Suspected defect in [`smp_grass_wway.f90#L168-L186`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L168-L186): floors `sedyld` at `0.0001` Mg and applies percentage-style bounds (`75.`, `5.`, `30.`) to `sed_frac` twice instead of bounding `sed_frac` and `surq_frac` to `[0., 1.]`. |
| Pesticide trapping and soil return | Modified | Suspected mass-balance defect in [`smp_grass_wway.f90#L232-L240`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L232-L240): credits soil layer 1 once and deducts `filt_surq`/`filt_sed` a second time without returning them to soil. |
| Channel erosion, bacteria, and runoff loss | Not implemented | `deg` remains `0.` and `depnet >= 0.` ([`smp_grass_wway.f90#L147-L162`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L147-L162)); no bacteria reduction or runoff debit occurs. |

#### Configuration, hydraulics, and channel deposition

Waterway records are read in [`scen_read_grwway.f90#L38-L47`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/scen_read_grwway.f90#L38-L47) (types in [`mgt_operations_module.f90#L47-L56`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operations_module.f90#L47-L56)), matched by land use in [`landuse_read.f90#L124-L131`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/landuse_read.f90#L124-L131), passed through [`structure_init.f90#L26-L28`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_init.f90#L26-L28), and initialized in [`structure_set_parms.f90#L70-L103`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L70-L103), which unconditionally sets `grwat_i = 1` (ignoring the input `flag` column) and calls `ttcoef_wway`. Note that `ttcoef_wway` stores bankfull discharge in `grwway_vel(k)%vel_bf` (`#L88`) and computes bankfull celerity as `5/3` times mean velocity (`#L90`).

In [`hru_control.f90#L614-L616`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L614-L616), `smp_grass_wway` executes after any filter strip when `grwat_i == 1`. On days with `surfq(j) > 0.001` mm, the routine estimates peak rate from 3-hour mean runoff and `tc_gwat(j)`, steps depth in `0.01` m increments up to bankfull, caps velocity at bankfull celerity (defaulting to `0.001` m/s when `rcharea <= 1.e-4` m²), evaluates side-slope filtration on 20% of the exposed side area (capped at 10% of HRU area before scaling by `0.20`), and computes in-channel deposition:

[`smp_grass_wway.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L154-L163)

```fortran
        if (chflow_m3 > 1.e-4) then
          !! Calculate sediment concentration in inflow mg/m^3
          cyin = sedint / chflow_day
          !! Calculate sediment transport capacity mg/m^3
          cych = hru(j)%lumv%grwat_spcon * vc ** 1.5
          !! Calculate deposition in mg
          depnet = chflow_day * (cyin - cych)
          if (depnet < 0.) depnet = 0
          if (depnet > sedint) depnet = sedint
        endif
```

After deposition, sediment particle classes are deducted sequentially in `lagyld`, `sanyld`, `sagyld`, `silyld`, and `clayld` order ([`smp_grass_wway.f90#L188-L223`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L188-L223)). Sorbed pesticide uses side filtration (`sed_remove`) alone rather than combined channel delivery `sed_frac`, and both pesticide export pools are reduced twice ([`#L232-L240`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L232-L240)). The side-area loading gap, `sed_frac`/`surq_frac` bounds, double pesticide removal, and decision-table `grassww_install` defect are recorded in [MODEL_ISSUES.md](../../../../MODEL_ISSUES.md).

#### Input parameter mapping

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Waterway record link | `grww` matched to `name` | Input ([grww](../../../introduction-1/landuse-and-management/landuse.lum/grww.md), [name](../../../introduction-1/structural-practices/grassedww.str/name_grwdb.md)) |
| Activation flag | `grwat_i = 1` (input `flag` ignored) | Input ([flag](../../../introduction-1/structural-practices/grassedww.str/flag.md)); overridden at [`structure_set_parms.f90#L73`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L73) |
| Manning roughness $n$ | `grwat_n` (fallback `0.35` if $\le 0$) | Input ([mann](../../../introduction-1/structural-practices/grassedww.str/mann.md)) |
| Transport coefficient $k_{\mathrm{sed}}$ | `grwat_spcon` (fallback `0.005` if $\le 0$) | Input ([sed_co](../../../introduction-1/structural-practices/grassedww.str/sed_co.md)) |
| Bankfull depth and top width | `grwat_d` (m), `grwat_w` (m); depth reset to `3/64 * grwat_w` if invalid | Input ([dp](../../../introduction-1/structural-practices/grassedww.str/dp.md), [wd](../../../introduction-1/structural-practices/grassedww.str/wd.md)) |
| Waterway length | `grwat_l` (km; fallback $\sqrt{A_{\mathrm{km}}}$ if $\le 0$) | Input ([len](../../../introduction-1/structural-practices/grassedww.str/len.md)) |
| Longitudinal slope $S$ | `grwat_s` (m/m; fallback $0.75 S_{\mathrm{HRU}}$ if $\le 0$) | Input ([slp](../../../introduction-1/structural-practices/grassedww.str/slp.md)) |

### Changes from SWAT 2009

* SWAT+ retains the Eq. 6:5.2.1 transport-capacity power law and deposition framework without simulating channel erosion.
* Side-slope soluble removal uses the simplified runoff-only natural-log regression (`95.6 - 10.79 ln(D_s)`) instead of Eq. 6:5.2.2, and Eq. 6:5.2.3 uses daily sediment loading in kg/m² rather than kg/ha/day, with both side-filtration estimates capped at 95 percent.
* Grassed-waterway records are configured through named structural practice files referenced by land use rather than HRU-level inputs, and trapped pesticide mass is credited back to surface soil layer 1.

### Related literature

* Neitsch et al. (2011), Section 6:5.2 and Eqs. 6:5.2.1–6:5.2.3, pp. 421–422. Included in the [theory references](../../references.md). [SWAT 2009 Theoretical Documentation, pp. 421–422](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=448).
* White and Arnold (2009) developed the filter-strip regressions adapted for unsubmerged waterway side slopes (included in the [theory references](../../references.md)).
* Fiener and Auerswald (2006) document grassed-waterway roughness and sediment effectiveness ([doi:10.1016/j.still.2005.02.035](https://doi.org/10.1016/j.still.2005.02.035); included in the [theory references](../../references.md)).
