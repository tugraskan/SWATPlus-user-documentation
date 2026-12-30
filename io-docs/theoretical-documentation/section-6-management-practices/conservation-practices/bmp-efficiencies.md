# Fixed-efficiency BMPs

A fixed-efficiency best management practice (BMP) represents pollutant removal by applying a constant fractional efficiency directly to the daily load leaving a hydrologic response unit (HRU). The fraction depends neither on storm size, storage capacity, nor cumulative material captured on previous days:

$$
L_{\mathrm{out}} = (1 - e) L_{\mathrm{in}}
$$

where:

* $L_{\mathrm{in}}$ is the daily constituent load entering the practice (metric tons for HRU sediment yield; kg/ha for nutrients),
* $L_{\mathrm{out}}$ is the daily load leaving the practice in the same units, and
* $e$ is the dimensionless removal fraction (0–1).

Separate fractions represent sediment, particulate phosphorus (active mineral, stable mineral, and organic), dissolved phosphorus, particulate organic nitrogen, and soluble nitrate (surface runoff and lateral flow). Runoff volume and tile flow remain unchanged, and bacterial loads are unaffected by this multiplier formulation.

By contrast, retention ponds, detention basins, and filters can also be conceptualized using an effluent concentration cap rather than a fixed fractional reduction. Under a constant concentration ceiling, allowable daily mass scales linearly with daily discharge depth:

$$
C = \frac{100 M}{q}, \qquad M_{\max} = \frac{C_{\max} q}{100}
$$

where:

* $C$ is the daily discharge concentration (mg/L),
* $C_{\max}$ is the target maximum effluent concentration (mg/L),
* $M$ is the area-normalized daily load (kg/ha),
* $M_{\max}$ is the maximum allowable daily load (kg/ha), and
* $q$ is the daily runoff depth (mm), with the factor 100 converting (kg/ha)/mm to mg/L (sediment yield must first be converted from metric tons to kg/ha).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Fixed remaining-load fraction | $L_{\mathrm{out}} = (1 - e) L_{\mathrm{in}}$ | Direct in [`smp_bmpfixed.f90#L44-L59`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_bmpfixed.f90#L44-L59) for five active efficiencies (`sed`, `pp`, `sp`, `pn`, `sn`) with no bounds or percent conversion. |
| Named BMP configuration and execution order | SWAT+ addition | Read in [`scen_read_bmpuser.f90#L42-L45`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/scen_read_bmpuser.f90#L42-L45), enabled unconditionally (`bmp_flag = 1`) in [`structure_set_parms.f90#L106-L113`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L106-L113), and called after lag, filter strip, and grassed waterway in [`hru_control.f90#L618-L621`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L618-L621). |
| Bacteria efficiency and runoff reduction | Not implemented | `bmp_bac` is copied at [`structure_set_parms.f90#L113`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L113) but never read in `smp_bmpfixed` (suspected gap); runoff and tile nitrate are untouched. |
| Concentration-cap relationship | $C$, $M_{\max}$ | Dormant and modified (suspected defects): [`hru_urb_bmp.f90#L20-L51`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urb_bmp.f90#L20-L51) is never populated by any reader; uses integer `xx = 100. / qdr`, mis-assigns combined NO3 caps, and overwrites `sedorgn` in the `orgp_con` branch. |
| Runoff and threshold-sum gates | Code-only safeguard | [`hru_control.f90#L664-L667`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L664-L667) checks `sum(*_con) > 1.e-6`; [`hru_urb_bmp.f90#L21`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urb_bmp.f90#L21) checks `qdr(j) > 0.1` mm. |
| Urban detention, retention, filter, and pond efficiencies | Not implemented | Neither `landuse.lum` nor `urban.urb` populates the `*_con` threshold arrays. |

#### Fixed-efficiency upland reductions

Named records are matched from land use in [`landuse_read.f90#L133-L140`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/landuse_read.f90#L133-L140) and applied at initialization in [`structure_init.f90#L30-L32`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_init.f90#L30-L32), or dynamically via decision-table action `user_def_bmp` in [`actions.f90#L1235-L1250`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1235-L1250) (where an unmatched non-`"null"` pointer can still call the setter with zero or prior `istr1`). Input values are fractions (e.g., `0.25` for 25% removal); `smp_bmpfixed` applies them directly:

[`smp_bmpfixed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_bmpfixed.f90#L44-L59)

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

#### Dormant urban concentration limits

The arrays `sed_con`, `soln_con`, `solp_con`, `orgn_con`, and `orgp_con` are allocated and zeroed in [`allocate_parms.f90#L98-L99`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/allocate_parms.f90#L98-L99), [`#L137-L141`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/allocate_parms.f90#L137-L141), [`zero0.f90#L51-L52`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/zero0.f90#L51-L52), and [`#L61-L69`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/zero0.f90#L61-L69), with no active input reader or setter in `43ce5456`. Even if populated, `hru_urb_bmp` contains three suspected defects (integer `xx = 100. / qdr` truncating to `0` above 100 mm, assigning the full nitrate cap to both `surqno3` and `latno3`, and overwriting `sedorgn` rather than `sedorgp` under `orgp_con`):

[`hru_urb_bmp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urb_bmp.f90#L29-L45)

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

In the immediately following `if (sedpppm > orgp_con(j))` block ([`hru_urb_bmp.f90#L46-L50`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urb_bmp.f90#L46-L50)), the routine overwrites `sedorgn(j)` instead of `sedorgp(j)`:

[`hru_urb_bmp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urb_bmp.f90#L47-L50)

```fortran
        sedorgn(j)= orgp_con(j) / xx
          sedminpa(j)= orgp_con(j) / xx
        sedminps(j)= orgp_con(j) / xx
        endif
```

All suspected defects noted above—unused `bmp_bac`, unmatched `user_def_bmp` index, and the three `hru_urb_bmp` defects—are recorded in [MODEL_ISSUES.md](../../../../MODEL_ISSUES.md).

#### Input parameter mapping

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Incoming and remaining loads $L_{\mathrm{in}}, L_{\mathrm{out}}$ | `sedyld`, `sedminpa/ps`, `sedorgp`, `surqsolp`, `sedorgn`, `surqno3`, `latno3` | Reduced daily in `smp_bmpfixed` |
| Removal fraction $e$ | `bmp_sed`, `bmp_pp`, `bmp_sp`, `bmp_pn`, `bmp_sn` (`bmp_bac` unused) | [`sed_eff`](../../../introduction-1/structural-practices/bmpuser.str/sed_eff.md), [`ptlp_eff`](../../../introduction-1/structural-practices/bmpuser.str/ptlp_eff.md), [`solp_eff`](../../../introduction-1/structural-practices/bmpuser.str/solp_eff.md), [`ptln_eff`](../../../introduction-1/structural-practices/bmpuser.str/ptln_eff.md), [`soln_eff`](../../../introduction-1/structural-practices/bmpuser.str/soln_eff.md), [`bact_eff`](../../../introduction-1/structural-practices/bmpuser.str/bact_eff.md) |
| Record selector and flag | `bmp`, `fp`, `name`, `flag` (`bmp_flag = 1`) | [`bmp`](../../../introduction-1/landuse-and-management/landuse.lum/bmp.md), [`fp`](../../../introduction-1/decision-tables/lum.dtl/fp.md), [`name`](../../../introduction-1/structural-practices/bmpuser.str/name_bmpdb.md), [`flag`](../../../introduction-1/structural-practices/bmpuser.str/flag.md) |
| Concentration caps $C, C_{\max}, M, M_{\max}, q$ | `*_con(j)`, `qdr` | Dormant `hru_urb_bmp` (no reader populates `*_con` from [`urb_ro`](../../../introduction-1/landuse-and-management/landuse.lum/urb_ro.md) or [`urban.urb`](../../../introduction-1/databases/urban.urb/README.md)) |

### Changes from SWAT 2009

* SWAT 2009 scheduled generic conservation-practice removals as percentage inputs in `.ops` management files; SWAT+ assigns named structural records (`bmpuser.str`) through land use or decision tables (`user_def_bmp`) and reads efficiencies as 0–1 fractions.
* SWAT+ executes fixed-efficiency reductions after surface lagging, edge-of-field filter strips, and grassed waterways, before HRU outflow routing.
* SWAT+ retains the concentration-threshold urban BMP routine (`hru_urb_bmp`) behind a threshold-sum check and `qdr > 0.1` mm gate, with no active input path populating the thresholds.

### Related literature

* Neitsch et al. (2010), *SWAT 2009 Input/Output File Documentation*, chapter 33, section 33.2.10, documents the original generic fixed-removal operation and its percentage inputs ([PDF](https://swat.tamu.edu/media/69398/ch33_input_ops.pdf#page=14); included in the [theory references](../../references.md)).
