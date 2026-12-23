# Fixed-efficiency BMPs

A fixed-efficiency best management practice (BMP) represents the effect of treatment on pollutant export from a hydrologic response unit (HRU). Apply the removal fraction to the load already generated for that day. The fraction describes the share removed from that load. It does not depend on storm size, treatment capacity, or how much material the practice removed on previous days.

$$
L_{\mathrm{out}} = (1-e)L_{\mathrm{in}}
$$

where $L_{\mathrm{in}}$ and $L_{\mathrm{out}}$ are daily loads before and after treatment (metric tonnes for HRU sediment and kg of the relevant element per hectare for nutrients), and $e$ is the dimensionless removal fraction from 0 to 1.

Separate fractions apply to sediment, sediment-bound phosphorus, dissolved phosphorus, sediment-bound organic nitrogen, and nitrate in surface runoff and lateral flow. The treatment leaves runoff depth and tile flow unchanged. It does not reduce bacterial loads.

Detention basins and wet ponds store water, retention can reduce discharge, and filters can trap solids. A fixed fraction can approximate a constituent removal when supporting data are available. It does not calculate storage, infiltration, residence time, or settling. A different treatment concept is to limit the discharge concentration. The same concentration limit permits a larger load when more water leaves the HRU.

$$
C = \frac{100M}{q}, \qquad M_{\max} = \frac{C_{\max}q}{100}
$$

where $C$ and $C_{\max}$ are the discharge concentration and its upper limit (mg/L), $M$ and $M_{\max}$ are the area-normalized daily load and maximum load (kg/ha), and $q$ is the discharge depth (mm over the day). The factor 100 converts kg/ha per mm to mg/L. To use the equation for sediment, first express the HRU total in kg/ha. This concentration relationship describes a treatment limit in principle.

### Source Code Implementation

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

The bacteria fraction is copied into HRU state and has no computational consumer in this commit. The routine also leaves surface runoff, lateral water flow and tile nitrate untouched. Its sediment-bound phosphorus reduction covers organic, active mineral and stable mineral phosphorus. Its soluble nitrogen reduction covers nitrate in surface runoff and lateral flow.

#### Dormant urban concentration limits

[hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L656-L667) forms `qdr` from surface outflow, lateral flow and tile flow. It calls the urban BMP routine if the sum of five concentration thresholds exceeds `1.e-6`. [allocate_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/allocate_parms.f90#L98-L99), [allocate_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/allocate_parms.f90#L137-L141), [zero0.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/zero0.f90#L51-L52) and [zero0.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/zero0.f90#L61-L69) allocate or reset the thresholds to zero. The pinned source has no reader, calibration setter or other nonzero assignment for those arrays. The urban land-use and urban database inputs therefore provide no detention, retention, filter or wet-pond efficiency for this routine.

Within [hru_urb_bmp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urb_bmp.f90#L9-L15) and [hru_urb_bmp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urb_bmp.f90#L20-L50), the gate requires `qdr > 0.1` mm. The routine assigns `100. / qdr` to an integer `xx` and uses it as the conversion factor. Sediment is converted from tonnes to kg and divided by HRU area. The tests use sediment, combined surface-plus-lateral nitrate, dissolved phosphorus, organic nitrogen and the sum of the three sediment-bound phosphorus pools.

[hru_urb_bmp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urb_bmp.f90#L29-L45)

```fortran
        if (sedppm > sed_con (j)) then
          sedyld(j) = sed_con(j) * hru(j)%area_ha / xx / 1000.
        endif

        if (solnppm > soln_con(j)) then
        surqno3(j) = soln_con(j) / xx
          latno3(j) = soln_con(j) / xx
        endif

        if (solpppm > solp_con(j)) then
          surqsolp(j) = solp_con(j) / xx
        endif

        if (sednppm > orgn_con(j)) then
          sedorgn(j) = orgn_con(j) / xx
        endif

```

The dormant branch has three suspected bugs in the current implementation. The integer conversion truncates the scale and becomes zero above 100 mm. On a combined nitrate exceedance, each component is assigned the entire allowed load, so the resulting sum can exceed the limit. The phosphorus exceedance branch writes the phosphorus-derived value to organic nitrogen and both mineral phosphorus pools while leaving organic phosphorus unchanged. These branches do not implement a reliable concentration cap.

#### Symbol and parameter mapping

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Incoming & remaining loads $L_{\text{in}}, L_{\text{out}}$ | `sedyld`, `sedminpa/ps`, `sedorgp`, `surqsolp`, `sedorgn`, `surqno3`, `latno3` | Reduced daily before HRU outflow routing in `smp_bmpfixed` |
| Removal fraction $e$ | `bmp_sed`, `bmp_pp`, `bmp_sp`, `bmp_pn`, `bmp_sn` | [`sed_eff`](../../../introduction-1/structural-practices/bmpuser.str/sed_eff.md), [`ptlp_eff`](../../../introduction-1/structural-practices/bmpuser.str/ptlp_eff.md), [`solp_eff`](../../../introduction-1/structural-practices/bmpuser.str/solp_eff.md), [`ptln_eff`](../../../introduction-1/structural-practices/bmpuser.str/ptln_eff.md), [`soln_eff`](../../../introduction-1/structural-practices/bmpuser.str/soln_eff.md); [`bact_eff`](../../../introduction-1/structural-practices/bmpuser.str/bact_eff.md) unused |
| Concentration & limit $C, C_{\max}$ | `sedppm`/`solnppm`/`solpppm`/`sednppm`, `*_con(j)` | Checked in dormant `hru_urb_bmp` (no active reader populates `*_con` thresholds) |
| Normalized & max load $M, M_{\max}$ | `sed_con / xx`, `soln_con / xx`, `solp_con / xx`, `orgn_con / xx` | Dormant concentration-cap assignments using integer `xx = 100. / qdr` in `hru_urb_bmp` (kg/ha) |
| Daily runoff depth $q$ | `qdr` | `qday + latq(j) + qtile` checked (`> 0.1` mm) in `hru_urb_bmp` (mm) |
| Record selector & flag | `bmp`, `fp`, `flag` -> `bmp_flag = 1` | [`bmp`](../../../introduction-1/landuse-and-management/landuse.lum/bmp.md), [`fp`](../../../introduction-1/decision-tables/lum.dtl/fp.md), [`name_bmpdb`](../../../introduction-1/structural-practices/bmpuser.str/name_bmpdb.md), [`flag`](../../../introduction-1/structural-practices/bmpuser.str/flag.md) |
| Urban setup | `urb_ro`, `urban.urb` | [`urb_ro`](../../../introduction-1/landuse-and-management/landuse.lum/urb_ro.md) and [`urban.urb`](../../../introduction-1/databases/urban.urb/README.md) (concentration limits not populated from these inputs) |

#### Equation-to-code status

| Equation or rule | Status | Pinned implementation |
| --- | --- | --- |
| Fixed remaining-load fraction | Direct | [smp_bmpfixed.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_bmpfixed.f90#L44-L59) multiplies the active sediment and nutrient loads by `1 - e`. |
| Named BMP and activation after lag and other treatments | SWAT+ addition | [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L106-L113) enables the BMP and [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L598-L621) determines when it runs. |
| Fixed removal of discharge or bacteria | Not implemented | [smp_bmpfixed.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_bmpfixed.f90#L44-L59) only changes sediment and nutrient loads. |
| Concentration-to-load relationship | Modified | [hru_urb_bmp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urb_bmp.f90#L20-L50) contains the conversion with an integer scale and the conditional assignments described above. |
| Concentration and runoff gates | Code-only safeguard | [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L664-L667) checks the sum of the thresholds. [hru_urb_bmp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urb_bmp.f90#L20-L23) checks daily discharge. |
| Named urban detention, retention, filter and wet-pond efficiencies | Not implemented | [hru_urb_bmp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urb_bmp.f90#L20-L50) uses concentration thresholds, with no active input path. |

### Changes from SWAT 2009

The SWAT 2009 generic conservation operation used scheduled percentage fields for sediment, particulate and soluble N and P, and bacteria. SWAT+ selects a named structural record through land use or a decision table, applies the five active efficiencies as fractions, and leaves the bacteria field unused. The concentration threshold-sum test and minimum runoff depth are implementation conditions in the SWAT+ urban BMP routine. The historical input format is documented in [SWAT 2009 Input/Output File Documentation, chapter 33, section 33.2.10](https://swat.tamu.edu/media/69398/ch33_input_ops.pdf#page=14), with the field definitions on the following page.

### Related literature

- Neitsch et al., *SWAT 2009 Input/Output File Documentation*, chapter 33, section 33.2.10, documents the original generic fixed-removal operation and its percentage inputs ([PDF](https://swat.tamu.edu/media/69398/ch33_input_ops.pdf#page=14); see also [theory bibliography](../../references.md)).
