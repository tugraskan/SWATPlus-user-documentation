# Fixed-efficiency BMPs

A fixed-efficiency best management practice (BMP) represents the effect of treatment on pollutant export from a hydrologic response unit (HRU). The removal fraction applies to the load already generated for that day. The fraction describes the share removed from that load. It does not depend on storm size, treatment capacity, or how much material the practice removed on previous days.

$$
L_{\mathrm{out}} = (1-e)L_{\mathrm{in}} \qquad \text{6:6.1.1}
$$

where:

- $L_{\mathrm{out}}$ is the daily load after treatment (metric tons for sediment, kg/ha for nutrients).
- $e$ is the removal fraction, from 0 to 1 (dimensionless).
- $L_{\mathrm{in}}$ is the daily load before treatment (same units as $L_{\mathrm{out}}$).

Separate fractions apply to sediment, sediment-bound phosphorus, dissolved phosphorus, sediment-bound organic nitrogen, and nitrate in surface runoff and lateral flow. The treatment leaves runoff depth and tile flow unchanged. It does not reduce bacterial loads.

Detention basins and wet ponds store water, retention can reduce discharge, and filters can trap solids. A fixed fraction can approximate a constituent removal when supporting data are available. It does not calculate storage, infiltration, residence time, or settling. Another treatment concept limits the discharge concentration, which permits a larger load when more water leaves the HRU. SWAT+ has no active input for such limits.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 6:6.1.1 Fixed-efficiency removal | $L_{\mathrm{out}} = (1-e)L_{\mathrm{in}}$ | **Direct**. [smp_bmpfixed.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_bmpfixed.f90#L44-L59) multiplies the active sediment and nutrient loads by `1 - e`. |
| Named BMP and activation after lag and other treatments | Not an equation | **SWAT+ addition**. [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L106-L113) enables the BMP and [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L598-L621) determines when it runs. |
| Fixed removal of discharge or bacteria | Not an equation | **Not implemented**. [smp_bmpfixed.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_bmpfixed.f90#L44-L59) only changes sediment and nutrient loads. |
| Concentration-to-load relationship | Not an equation | **Not implemented**. The routine exists, but no active input supplies the concentration limits. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L664-L667) |
| Named urban detention, retention, filter and wet-pond efficiencies | Not an equation | **Not implemented**. [hru_urb_bmp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urb_bmp.f90#L20-L50) uses concentration thresholds, with no active input path. |

#### Upland load reductions

[scen_read_bmpuser.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/scen_read_bmpuser.f90#L42-L45) reads the named record into the BMP database. [landuse_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/landuse_read.f90#L133-L139) resolves the land-use pointer, and [structure_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_init.f90#L30-L32) applies the named setup. The decision-table action `user_def_bmp` can apply a record during the simulation through [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1235-L1249). The shared setter in [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L106-L113) sets `bmp_flag` to `1` and copies all six efficiencies, including the bacteria field. The reader and setter apply no percent conversion or bounds to the active fractions. For example, use `0.25` for 25% removal.

[hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L598-L621) applies surface and subsurface lag, the edge-of-field filter routines and the grassed waterway before testing the fixed-BMP flag. The fixed BMP acts on the resulting loads before HRU outflow routing. The assignments in [smp_bmpfixed.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_bmpfixed.f90#L44-L59) implement the same multiplier for each listed constituent.

```fortran
      !! Subtract reductions from sediment, nutrients, bacteria, NOT SURFACE RUNOFF to protect water balance
      !! Sediment
      sedyld(j) = sedyld(j) * (1. - hru(j)%lumv%bmp_sed)

      !! Particulate Phosphorus
      sedminpa(j) = sedminpa(j) * (1. - hru(j)%lumv%bmp_pp)
      sedminps(j) = sedminps(j) * (1. - hru(j)%lumv%bmp_pp)
      sedorgp(j) = sedorgp(j) * (1. - hru(j)%lumv%bmp_pp)
      !! Soluble Phosphorus
      surqsolp(j) = surqsolp(j) * (1. - hru(j)%lumv%bmp_sp)

      !! Particulate Nitrogen
      sedorgn(j) = sedorgn(j) * (1. - hru(j)%lumv%bmp_pn)
      !! Soluble Nitrogen
      surqno3(j) = surqno3(j) * (1. - hru(j)%lumv%bmp_sn)
      latno3(j) = latno3(j) * (1. - hru(j)%lumv%bmp_sn)
```

The bacteria fraction is copied into HRU state and has no computational consumer in the current SWAT+ source. The routine also leaves surface runoff, lateral water flow and tile nitrate untouched. Its sediment-bound phosphorus reduction covers organic, active mineral and stable mineral phosphorus. Its soluble nitrogen reduction covers nitrate in surface runoff and lateral flow.

#### Dormant urban concentration limits

[hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L656-L667) forms `qdr` from surface outflow, lateral flow and tile flow. It calls the urban BMP routine if the sum of five concentration thresholds exceeds `1.e-6`. [allocate_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/allocate_parms.f90#L98-L99), [allocate_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/allocate_parms.f90#L137-L141), [zero0.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/zero0.f90#L51-L52) and [zero0.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/zero0.f90#L61-L69) allocate or reset the thresholds to zero. The current code has no reader, calibration setter or other nonzero assignment for those arrays. The urban land-use and urban database inputs therefore provide no detention, retention, filter or wet-pond efficiency for this routine.

The dormant branch in [hru_urb_bmp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urb_bmp.f90#L20-L50) also has three suspected bugs. The integer conversion factor `xx` truncates the scale and becomes zero above 100 mm. On a combined nitrate exceedance, each component is assigned the entire allowed load, so the resulting sum can exceed the limit. The phosphorus branch writes the phosphorus-derived value to organic nitrogen and both mineral phosphorus pools while leaving organic phosphorus unchanged.

#### Symbol and parameter mapping

- Record selector & flag: `bmp`, `fp`, `flag` -> `bmp_flag = 1`. [`bmp`](../../../introduction-1/landuse-and-management/landuse.lum/bmp.md), [`fp`](../../../introduction-1/decision-tables/lum.dtl/fp.md), [`name_bmpdb`](../../../introduction-1/structural-practices/bmpuser.str/name_bmpdb.md), [`flag`](../../../introduction-1/structural-practices/bmpuser.str/flag.md)

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Incoming & remaining loads $L_{\mathrm{in}}, L_{\mathrm{out}}$ | `sedyld`, `sedminpa/ps`, `sedorgp`, `surqsolp`, `sedorgn`, `surqno3`, `latno3` | Reduced daily before HRU outflow routing in `smp_bmpfixed` |
| Removal fraction $e$ | `bmp_sed`, `bmp_pp`, `bmp_sp`, `bmp_pn`, `bmp_sn` | [`sed_eff`](../../../introduction-1/structural-practices/bmpuser.str/sed_eff.md), [`ptlp_eff`](../../../introduction-1/structural-practices/bmpuser.str/ptlp_eff.md), [`solp_eff`](../../../introduction-1/structural-practices/bmpuser.str/solp_eff.md), [`ptln_eff`](../../../introduction-1/structural-practices/bmpuser.str/ptln_eff.md), [`soln_eff`](../../../introduction-1/structural-practices/bmpuser.str/soln_eff.md); [`bact_eff`](../../../introduction-1/structural-practices/bmpuser.str/bact_eff.md) unused |

### Changes from SWAT 2009

The SWAT 2009 generic conservation operation used scheduled percentage fields for sediment, particulate and soluble nitrogen and phosphorus, and bacteria (SWAT 2009 Input/Output File Documentation, section 33.2.10). SWAT+ selects a named structural record through land use or a decision table, applies the five active efficiencies as fractions, and leaves the bacteria field unused.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 6. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Neitsch, S.L., Arnold, J.G., Kiniry, J.R., Williams, J.R., 2010. Soil and Water Assessment Tool Input/Output File Documentation. Grassland, Soil and Water Research Service, Temple, TX.
