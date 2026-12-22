# Grassed Waterways

A grassed waterway conveys concentrated field runoff through a shallow vegetated channel. The model uses a trapezoidal cross section with nominal side slopes of eight horizontal units per unit of vertical rise. Grassed sides above the flowing water act as filters. Suspended sediment remaining after side filtration can settle in the channel when its concentration exceeds the transport capacity.

Peak flow, cross-section area, and hydraulic radius determine the flow depth and velocity. The waterway uses the trapezoidal geometry of a [main channel](../../section-7-main-channel-processes/water-routing/channel-characteristics.md) with 8:1 side slopes, together with [Manning's equation](../../section-7-main-channel-processes/water-routing/flow-rate-and-velocity.md).

At the waterway peak velocity, the capacity relation gives the maximum suspended sediment concentration the modeled flow can carry.

$$
C_{\mathrm{cap}} = k_{\mathrm{sed}} v^{1.5} \qquad \text{6:5.2.1}
$$

where:

- $C_{\mathrm{cap}}$ is the transport capacity ($\text{Mg/m}^3$).
- $k_{\mathrm{sed}}$ is the empirical transport coefficient, on the same concentration scale for a velocity of 1 m/s.
- $v$ is the peak flow velocity (m/s).

The unsubmerged sides act as a filter for sheet flow. Their area follows from the depth that remains above the water surface.

$$
A_{\mathrm{side}} = 0.2\times 8.06\times 1000\,(d_{\mathrm{bf}}-y)\,L_{\mathrm{w}} \qquad \text{6:5.2.2}
$$

where:

- $A_{\mathrm{side}}$ is the effective filtering area ($\text{m}^2$).
- $d_{\mathrm{bf}}$ is the bankfull depth (m).
- $y$ is the flow depth (m).
- $L_{\mathrm{w}}$ is the waterway length (km).

The factor of 1000 converts kilometers to meters. The factor of 8.06 is the length of an 8:1 side slope per unit of depth. The factor of 0.2 reflects concentrated flow, which leaves only part of the side slope effective. Before this reduction, the side area is limited to 10% of the HRU area.

Removal of soluble pollutants on the sides is estimated from the runoff loading over this area.

$$
E_{\mathrm{sol}} = 95.6 - 10.79\ln(D_{\mathrm{s}}) \qquad \text{6:5.2.3}
$$

where:

- $E_{\mathrm{sol}}$ is the soluble pollutant removal (%).
- $D_{\mathrm{s}}$ is the daily runoff loading over the effective filtering area (mm).

The side-slope sediment regression combines sediment loading and soluble removal.

$$
E_{\mathrm{sed}} = 79.0 - 1.04 L_{\mathrm{s}} + 0.213 E_{\mathrm{sol}} \qquad \text{6:5.2.4}
$$

where:

- $E_{\mathrm{sed}}$ is the sediment removal by side filtration (%).
- $L_{\mathrm{s}}$ is the daily sediment load over the effective filtering area ($\text{kg/m}^2$).
- $E_{\mathrm{sol}}$ is the soluble pollutant removal (%).

Both removal estimates are limited to the range of 0 to 95%.

When the flow is sufficient for channel deposition, the model subtracts the mass carried above capacity.

$$
M_{\mathrm{dep}} = M_{\mathrm{in}}-V C_{\mathrm{cap}} \qquad \text{6:5.2.5}
$$

where:

- $M_{\mathrm{dep}}$ is the deposited sediment (Mg).
- $M_{\mathrm{in}}$ is the sediment entering the wetted channel after side filtration (Mg).
- $V$ is the daily runoff volume through the waterway ($\text{m}^3$).
- $C_{\mathrm{cap}}$ is the transport capacity ($\text{Mg/m}^3$).

No sediment is deposited when the incoming load is below the capacity.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 6:5.2.1 Transport capacity | $C_{\mathrm{cap}} = k_{\mathrm{sed}} v^{1.5}$ | **Direct**. [smp_grass_wway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L147-L166) uses the 1.5 exponent and subtracts excess sediment only when the three-hour mean flow exceeds 0.0001 m³/s. The unit labels in source comments use `mg`, while the mass arithmetic uses Mg. |
| 6:5.2.2 Effective filtering area | $A_{\mathrm{side}} = 0.2\times 8.06\times 1000\,(d_{\mathrm{bf}}-y)\,L_{\mathrm{w}}$ | **SWAT+ addition**. [smp_grass_wway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L107-L120) uses 8.06 times remaining side depth times length in meters, caps that area at 10% of the HRU and scales it to 20% of the capped area. The loading setup requires more than 0.000001 m², but the regression test admits any positive area. In the gap the logarithm can use a zero initial loading or a value retained from a previous call. This is a suspected bug in the current SWAT+ source. |
| 6:5.2.3 Soluble pollutant removal | $E_{\mathrm{sol}} = 95.6 - 10.79\ln(D_{\mathrm{s}})$ | **Modified**. [smp_grass_wway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L124-L137) evaluates the runoff-depth-only fit and clips it to 0–95%. The conductivity-dependent regression appears as a comment. |
| 6:5.2.4 Sediment removal on the sides | $E_{\mathrm{sed}} = 79.0 - 1.04 L_{\mathrm{s}} + 0.213 E_{\mathrm{sol}}$ | **Modified**. [smp_grass_wway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L117-L138) uses kg/m² accumulated for the day and the active soluble estimate, then clips sediment removal to 0–95%. |
| 6:5.2.5 Channel deposition | $M_{\mathrm{dep}} = M_{\mathrm{in}}-V C_{\mathrm{cap}}$ | **Direct**. Deposition is limited to the sediment entering the channel. [smp_grass_wway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L154-L166) |
| Trapezoidal geometry and discharge | Not an equation | **Direct**. [ttcoef_wway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ttcoef_wway.f90#L64-L90) and [smp_grass_wway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L84-L102) use the stated trapezoid relations under normal geometry. |
| Classical Manning equation | Not an equation | **Modified**. [qman.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/qman.f90#L15-L21) uses exponent 0.6666 and adds 0.001 to the roughness denominator. |
| Sediment bounds, particle sizes and nutrients | Not an equation | **Modified**. [smp_grass_wway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L168-L186) floors incoming yield at 0.0001 Mg for the denominator and multiplies sediment and particulate N and P by the channel sediment delivery fraction. Soluble P and nitrate use the soluble delivery fraction. The literal bounds on `sed_frac` include 75 and 30 on a ratio and an assignment of 5 for a negative result. Those branches do not impose a 0–1 clamp and are suspect in the current SWAT+ source. [smp_grass_wway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L188-L223) deducts trapped sediment from the size classes in large-aggregate, sand, small-aggregate, silt and clay order. |
| Erosion, bacteria and water-volume loss | Not an equation | **Not implemented**. [smp_grass_wway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L147-L163) initializes degradation to zero and bounds deposition at zero from below. The constituent updates in [smp_grass_wway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L178-L186) and [smp_grass_wway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L232-L242) include no bacteria reduction or debit to runoff water. |
| Pesticide retention and soil return | Not an equation | **Modified**. [smp_grass_wway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L232-L240) uses side filtration for sorbed pesticide and soluble retention for dissolved pesticide. It credits surface soil once, then deducts both fractions a second time from the remaining pesticide export without a soil credit. This is a suspected mass-balance bug in the current SWAT+ source. |

[scen_read_grwway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/scen_read_grwway.f90#L38-L47) reads grassed-waterway records, with field order defined in [mgt_operations_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operations_module.f90#L47-L56). [landuse_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/landuse_read.f90#L124-L131) resolves the record name, and [structure_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_init.f90#L26-L28) passes it to [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L70-L103) for initialization. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L607-L621) runs it after the filter strip and before fixed-efficiency treatment when those practices are present.

Inputs and state used on this page:

- Waterway record link: `grww` matched to `grwaterway_db%name`. Input: [grww](../../../introduction-1/landuse-and-management/landuse.lum/grww.md), [name](../../../introduction-1/structural-practices/grassedww.str/name_grwdb.md)
- Grassed-waterway activation flag: `grwat_i = 1` on matched record (`flag` parsed positionally). Input: [flag](../../../introduction-1/structural-practices/grassedww.str/flag.md); HRU setup sets active flag
- Manning roughness: `grwat_n` (default `0.35` if nonpositive). Input: [mann](../../../introduction-1/structural-practices/grassedww.str/mann.md) and runtime fallback
- Longitudinal slope: `grwat_s` (m/m; defaults to $0.75 S_{\mathrm{HRU}}$ if nonpositive). Input: [slp](../../../introduction-1/structural-practices/grassedww.str/slp.md) and runtime fallback

#### Flow, side filtration, and channel deposition

[ttcoef_wway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ttcoef_wway.f90#L64-L90) computes bottom width, geometry, bankfull discharge and bankfull wave celerity. Despite its name, `vel_bf` stores discharge here. [smp_grass_wway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L75-L102) requires more than 0.001 mm of runoff, converts the daily volume to a mean rate over 10,800 seconds and computes peak flow as twice that rate divided by 1.5 times the waterway time of concentration. The latter adds channel travel time to overland travel time in [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L93-L95). Below or at bankfull discharge, the routine tests depths in 0.01 m steps. Above bankfull it uses bankfull area and depth. [smp_grass_wway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L140-L145) uses a velocity of 0.001 m/s at small cross-sectional area, otherwise capping peak velocity at bankfull wave celerity.

[`smp_grass_wway.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L107-L138) computes the filtering area and the two removal estimates:

```fortran
        !! Calculate sediment losses in sheetflow at waterway sides
        !! calculate area of sheeflow in m^2 assume *:1 side slope 8.06 = (8^2+1^2)^.5
        sf_area = (hru(j)%lumv%grwat_d - rchdep) * 8.06 * hru(j)%lumv%grwat_l * 1000.
        !! limit area of sheet flow to 10% of hru area
        sf_area =  Min(0.1 * hru(j)%area_ha * 10000., sf_area)

        !! Adjust Area to account for flow nonuniformities White and Arnold 2009 found half of flow in VFS
        !!handled by 10% of VFS area. Waterways likely even more concentrated Assume only 20% of sideslope acts as filters
        if (sf_area > 1.e-6) then
          sf_area = sf_area * 0.20
          !! calculate runoff depth over sheetflow area in mm
          sf_depth = surfq(j)  * hru(ihru)%area_ha * 10000. / sf_area
          !! Calculate sediment load on sheetflow area kg/m2
          sf_sed = sedin * 1000. / sf_area
          !! Calculate runoff and sediment losses taken from mostly from filter.f
        end if

        if (sf_area > 0.) then
          !! surq_remove = 75.8 - 10.8 * Log(sf_depth) + 25.9 * Log(sol_k(1,j))
          !! Simpler form derived from vfsmod simulations. r2 = 0.57 Publication pending White and Arnold 2008
          surq_remove = 95.6 - 10.79 * Log(sf_depth)
          if (surq_remove > 95.) surq_remove = 95.
          if (surq_remove < 0.) surq_remove = 0.

          sed_remove = 79.0 - 1.04 * sf_sed + 0.213 * surq_remove
          if (sed_remove > 95.) sed_remove = 95.
          if (sed_remove < 0.) sed_remove = 0.
        else
          sed_remove = 0
          surq_remove = 0
        endif
        sedint = sedin * (1. - sed_remove / 100.)
```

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

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Sediment transport coefficient $k_{\mathrm{sed}}$ | `grwat_spcon` (default `0.005` if nonpositive) | Input ([sed_co](../../../introduction-1/structural-practices/grassedww.str/sed_co.md)) and runtime fallback |
| Bankfull depth $d_{\mathrm{bf}}$ and top width | `grwat_d` (m), `grwat_w` (m); depth reset to `3/64 * grwat_w` if invalid | Input ([dp](../../../introduction-1/structural-practices/grassedww.str/dp.md), [wd](../../../introduction-1/structural-practices/grassedww.str/wd.md)) and runtime check |
| Waterway length $L_{\mathrm{w}}$ | `grwat_l` (km; defaults to $\sqrt{A_{\mathrm{HRU}} / 100}$ if nonpositive) | Input ([len](../../../introduction-1/structural-practices/grassedww.str/len.md)) and runtime fallback |
| $C_{\mathrm{cap}}$ ($\text{Mg/m}^3$), $v$ (m/s) | `cych`, `vc` | Velocity is limited to the bankfull wave celerity |
| $A_{\mathrm{side}}$ ($\text{m}^2$), $y$ (m) | `sf_area`, `rchdep` | Depth is found in 0.01 m steps |
| $D_{\mathrm{s}}$ (mm), $L_{\mathrm{s}}$ ($\text{kg/m}^2$) | `sf_depth`, `sf_sed` | Runoff and sediment spread over `sf_area` |
| $E_{\mathrm{sol}}$, $E_{\mathrm{sed}}$ (%) | `surq_remove`, `sed_remove` | Limited to 0–95% |
| $M_{\mathrm{dep}}$, $M_{\mathrm{in}}$ (Mg) | `depnet`, `sedint` | Zero when three-hour mean flow is at or below 0.0001 $\text{m}^3/\text{s}$ |
| $V$ ($\text{m}^3$) | `chflow_day` | Daily runoff depth times HRU area |

### Changes from SWAT 2009

The transport-capacity power law carries over from SWAT 2009, which gives the capacity in $\text{mg/m}^3$. SWAT 2009 estimates soluble removal from both runoff loading and the saturated conductivity of the surface soil (equation 6:5.2.2). SWAT+ uses a fit based on runoff loading alone. SWAT 2009 gives the sediment loading in kg/ha/day, while SWAT+ uses $\text{kg/m}^2$ for the day. SWAT+ computes deposition without channel erosion in the waterway. Sorbed pesticide uses side filtration alone, while particulate nutrients follow total sediment delivery.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:5.2, Eq. 6:5.2.1–6:5.2.3 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- White MJ and Arnold JG. 2009. Development of a simplistic vegetative filter strip model for sediment and nutrient retention at the field scale. _Hydrol. Process._ 23, 1602-1616.
- Fiener, P., and K. Auerswald. 2006. Seasonal variation of grassed waterway effectiveness in reducing runoff and sediment delivery from agricultural watersheds in temperate Europe. _Soil and Tillage Research_ 87(1):48–58. [doi:10.1016/j.still.2005.02.035](https://doi.org/10.1016/j.still.2005.02.035).
