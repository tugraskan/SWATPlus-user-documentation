# Grassed Waterways

A grassed waterway conveys concentrated field runoff through a shallow vegetated channel. The model uses a trapezoidal cross section with nominal side slopes of eight horizontal units per unit of vertical rise. Grassed sides above the flowing water act as filters. Suspended sediment remaining after side filtration can settle in the channel when its concentration exceeds the transport capacity.

The wetted area and perimeter of the trapezoid determine the hydraulic radius.

$$
A = (b+zy)y,\qquad P=b+2y\sqrt{1+z^2}
$$

where:

- $A$ is the wetted cross-sectional area (m²).
- $P$ is the wetted perimeter (m).
- $b$ is the channel bottom width (m).
- $y$ is the flow depth (m).
- $z$ is the side slope (horizontal to vertical, dimensionless).

Manning's equation relates cross-section geometry and roughness to discharge.

$$
Q = \frac{A R_{\mathrm{h}}^{2/3}\sqrt{S}}{n}
$$

where:

- $Q$ is Manning discharge (m³/s).
- $A$ is wetted cross-sectional area (m²).
- $R_{\mathrm{h}}$ is hydraulic radius (m), the wetted area divided by wetted perimeter.
- $S$ is the longitudinal slope (m/m).
- $n$ is Manning's roughness coefficient in SI units ($\mathrm{s\,m}^{-1/3}$).

At the waterway peak velocity, the capacity relation gives the maximum suspended sediment concentration the modeled flow can carry.

$$
C_{\mathrm{cap}} = k_{\mathrm{sed}} v^{1.5} \qquad \text{6:5.2.1}
$$

where $C_{\mathrm{cap}}$ is transport capacity (Mg/m³ in the SWAT+ calculation), $k_{\mathrm{sed}}$ is the empirical transport coefficient on that concentration scale, with implied units of Mg/m³ per (m/s) to the power 1.5, and $v$ is the modeled peak flow velocity (m/s). The SWAT 2009 manual prints mg/m³. The SWAT+ calculation divides sediment in megagrams (metric tonnes) by daily runoff volume in cubic metres.

The SWAT 2009 manual gives the following relation for soluble pollutant removal over the unsubmerged sides.

$$
E_{\mathrm{sol,2009}} = 75.8 - 10.8\log(D_{\mathrm{s}}) + 25.9\log(K_{\mathrm{s}})
\qquad \text{6:5.2.2}
$$

where $E_{\mathrm{sol,2009}}$ is soluble removal (%), $D_{\mathrm{s}}$ is the daily runoff loading over the unsubmerged filtering area (numerical value in mm/day), and $K_{\mathrm{s}}$ is saturated conductivity of the surface soil (numerical value in mm/h).

The active waterway fit uses runoff loading alone. The active fit uses the natural logarithm of the numerical runoff loading in the specified units.

$$
E_{\mathrm{sol}} = 95.6 - 10.79\ln(D_{\mathrm{s}})
$$

where $E_{\mathrm{sol}}$ is the active soluble removal estimate (%) before bounding and $D_{\mathrm{s}}$ is the daily runoff loading over the effective unsubmerged filtering area (numerical value in mm/day).

The side-slope sediment regression combines sediment loading and soluble removal.

$$
E_{\mathrm{sed}} = 79.0 - 1.04 L_{\mathrm{s}} + 0.213 E_{\mathrm{sol}}
\qquad \text{6:5.2.3}
$$

where $E_{\mathrm{sed}}$ is sediment removal by side filtration (%) before bounding, $L_{\mathrm{s}}$ is daily sediment load over the effective filtering area (kg/m² for the day in SWAT+), and $E_{\mathrm{sol}}$ is the bounded soluble removal estimate (%). The SWAT 2009 manual states kg/ha/day for the sediment loading in this equation.

When the flow is sufficient for channel deposition, the model subtracts the mass carried above capacity.

$$
M_{\mathrm{dep}} = \max\!\left(0,\min\!\left(M_{\mathrm{in}}, M_{\mathrm{in}}-V C_{\mathrm{cap}}\right)\right)
$$

where $M_{\mathrm{dep}}$ is deposited sediment (Mg), $M_{\mathrm{in}}$ is sediment entering the wetted channel after side filtration (Mg), $V$ is the daily runoff volume through the waterway (m³), and $C_{\mathrm{cap}}$ is the sediment transport capacity (Mg/m³). The waterway represents deposition and constituent retention. The estimated soluble removal affects constituent loads while the runoff volume passes through the practice.

### Source Code Implementation

[scen_read_grwway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/scen_read_grwway.f90#L38-L47) reads grassed-waterway records, with field order defined in [mgt_operations_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operations_module.f90#L47-L56). [landuse_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/landuse_read.f90#L124-L131) resolves the record name, and [structure_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_init.f90#L26-L28) passes it to [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L70-L103) for initialization. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L607-L621) runs it after the filter strip and before fixed-efficiency treatment when those practices are present.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Waterway record link | `grww` matched to `grwaterway_db%name` | Input ([grww](../../../introduction-1/landuse-and-management/landuse.lum/grww.md), [name](../../../introduction-1/structural-practices/grassedww.str/name_grwdb.md)) |
| Grassed-waterway activation flag | `grwat_i = 1` on matched record (`flag` parsed positionally) | Input ([flag](../../../introduction-1/structural-practices/grassedww.str/flag.md)); HRU setup sets active flag |
| Manning roughness $n$ | `grwat_n` (default `0.35` if nonpositive) | Input ([mann](../../../introduction-1/structural-practices/grassedww.str/mann.md)) and runtime fallback |
| Sediment transport coefficient $k_{\mathrm{sed}}$ | `grwat_spcon` (default `0.005` if nonpositive) | Input ([sed_co](../../../introduction-1/structural-practices/grassedww.str/sed_co.md)) and runtime fallback |
| Bankfull depth and top width | `grwat_d` (m), `grwat_w` (m); depth reset to `3/64 * grwat_w` if invalid | Input ([dp](../../../introduction-1/structural-practices/grassedww.str/dp.md), [wd](../../../introduction-1/structural-practices/grassedww.str/wd.md)) and runtime check |
| Waterway length | `grwat_l` (km; defaults to $\sqrt{A_{\mathrm{HRU}} / 100}$ if nonpositive) | Input ([len](../../../introduction-1/structural-practices/grassedww.str/len.md)) and runtime fallback |
| Longitudinal slope $S$ | `grwat_s` (m/m; defaults to $0.75 S_{\mathrm{HRU}}$ if nonpositive) | Input ([slp](../../../introduction-1/structural-practices/grassedww.str/slp.md)) and runtime fallback |

#### Flow, side filtration, and channel deposition

[ttcoef_wway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ttcoef_wway.f90#L64-L90) computes bottom width, geometry, bankfull discharge and bankfull wave celerity. Despite its name, `vel_bf` stores discharge here. [smp_grass_wway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L75-L102) requires more than 0.001 mm of runoff, converts the daily volume to a mean rate over 10,800 seconds and computes peak flow as twice that rate divided by 1.5 times the waterway time of concentration. The latter adds channel travel time to overland travel time in [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L93-L95). Below or at bankfull discharge, the routine tests depths in 0.01 m steps. Above bankfull it uses bankfull area and depth. [smp_grass_wway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L140-L145) uses a velocity of 0.001 m/s at small cross-sectional area, otherwise capping peak velocity at bankfull wave celerity.

[smp_grass_wway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L154-L163)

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

#### Equation-to-code status

| Equation or behavior | Status | Implementation |
| --- | --- | --- |
| Trapezoidal geometry and discharge | Direct | [ttcoef_wway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ttcoef_wway.f90#L64-L90) and [smp_grass_wway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L84-L102) use the stated trapezoid relations under normal geometry. |
| Classical Manning equation | Modified | [qman.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/qman.f90#L15-L21) uses exponent 0.6666 and adds 0.001 to the roughness denominator. |
| 6:5.2.1 transport capacity and deposition | Direct | [smp_grass_wway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L147-L166) uses the 1.5 exponent and subtracts excess sediment only when the three-hour mean flow exceeds 0.0001 m³/s. The unit labels in source comments use `mg`, while the mass arithmetic uses Mg. |
| 6:5.2.2 and active soluble removal | Modified | [smp_grass_wway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L124-L137) evaluates the runoff-depth-only fit and clips it to 0–95%. The conductivity-dependent regression appears as a comment. |
| 6:5.2.3 side-slope sediment removal | Modified | [smp_grass_wway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L117-L138) uses kg/m² accumulated for the day and the active soluble estimate, then clips sediment removal to 0–95%. |
| Effective unsubmerged area | Code-only safeguard | [smp_grass_wway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L107-L120) uses 8.06 times remaining side depth times length in metres, caps that area at 10% of the HRU and scales it to 20% of the capped area. The loading setup requires more than 0.000001 m², but the regression test admits any positive area. In the gap the logarithm can use a zero initial loading or a value retained from a previous call. This is a suspected bug in the current SWAT+ source. |
| Sediment bounds, particle sizes and nutrients | Modified | [smp_grass_wway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L168-L186) floors incoming yield at 0.0001 Mg for the denominator and multiplies sediment and particulate N and P by the channel sediment delivery fraction. Soluble P and nitrate use the soluble delivery fraction. The literal bounds on `sed_frac` include 75 and 30 on a ratio and an assignment of 5 for a negative result. Those branches do not impose a 0–1 clamp and are suspect in the current SWAT+ source. [smp_grass_wway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L188-L223) deducts trapped sediment from the size classes in large-aggregate, sand, small-aggregate, silt and clay order. |
| Erosion, bacteria and water-volume loss | Not implemented | [smp_grass_wway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L147-L163) initializes degradation to zero and bounds deposition at zero from below. The constituent updates in [smp_grass_wway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L178-L186) and [smp_grass_wway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L232-L242) include no bacteria reduction or debit to runoff water. |
| Pesticide retention and soil return | Modified | [smp_grass_wway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L232-L240) uses side filtration for sorbed pesticide and soluble retention for dissolved pesticide. It credits surface soil once, then deducts both fractions a second time from the remaining pesticide export without a soil credit. This is a suspected mass-balance bug in the current SWAT+ source. |

### Changes from SWAT 2009

The transport-capacity power law carries over. The pinned implementation uses a different soluble-removal fit from equation 6:5.2.2 and feeds that estimate into equation 6:5.2.3 with sediment loading expressed in kg/m² for the day. It computes deposition without producing additional sediment through channel erosion. Its sediment and pesticide pathways diverge because sorbed pesticide uses side filtration alone while particulate nutrients follow total sediment delivery.

### Related literature

- Neitsch et al. (2011), SWAT 2009 theoretical documentation, printed pp. 410 and 421–422. Verified the geometry description and equations 6:5.2.1–6:5.2.3 against the original manual. Listed in the [theory bibliography](../../references.md). [TR-406](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=448)
- White and Arnold (2009), *Hydrological Processes* 23, 1602–1616. The manual attributes the side filtration approach to the filter strip study. The original article equations were unavailable for verification. Listed in the theory bibliography. [Article record](https://digitalcommons.unl.edu/usdaarsfacpub/1067/)
- Fiener and Auerswald (2006), *Soil & Tillage Research* 87, 48–58, is consistent with the source's abbreviated roughness attribution. The dissertation version, chapter 5, uses Manning roughness of 0.35 in its runoff modeling. Listed in the [theory bibliography](../../references.md). [Dissertation, Fig. 5.6](https://opus.bibliothek.uni-augsburg.de/opus4/files/43971/3-8322-2523-4_DOK_Fiener.pdf#page=83) · [Journal record](https://doi.org/10.1016/j.still.2005.02.035)
- Implementation safeguards: The flow gates, depth increment, celerity cap, effective-area factors, and most fallbacks are implementation settings in the cited source.
