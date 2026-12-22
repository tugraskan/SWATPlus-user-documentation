# Resuspension

Pesticide in the sediment layer is available for resuspension into the overlying water column:

$$pst_{\text{rsp,wtr}} = v_r \cdot SA \cdot \frac{pst_{\text{lksed}}}{V_{\text{tot}}} \qquad \text{8:4.2.11}$$

where:

- $pst_{\text{rsp,wtr}}$ is the mass of pesticide resuspended ($\text{mg pst}$),
- $v_r$ is the resuspension velocity ($\text{m/day}$),
- $SA$ is the water body surface area ($\text{m}^2$),
- $pst_{\text{lksed}}$ is the mass of pesticide in the sediment ($\text{mg pst}$), and
- $V_{\text{tot}}$ is the sediment-layer volume ($\text{m}^3$).

The volume of the active sediment layer is defined as:

$$V_{\text{tot}} = SA \cdot D_{\text{sed}} \qquad \text{8:4.2.12}$$

where:

- $V_{\text{tot}}$ is the sediment-layer volume ($\text{m}^3$),
- $SA$ is the water body surface area ($\text{m}^2$), and
- $D_{\text{sed}}$ is the depth of the active sediment layer ($\text{m}$).

Mass resuspended from sediment is added to the water layer.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 8:4.2.11 Benthic pesticide resuspension | $pst_{\text{rsp,wtr}} = v_r \cdot SA \cdot \frac{pst_{\text{lksed}}}{V_{\text{tot}}}$ | **Directly implemented in `res_pest`** after substituting $V_{\text{tot}} = SA \cdot D_{\text{sed}}$ (canceling $SA$), evaluating `aq_resus * tpest2 / ben_act_dep` capped at `tpest2`, moving mass to `tpest1`, and logging `resus` (`#L111-L121`) |
| 8:4.2.12 Active sediment volume | $V_{\text{tot}} = SA \cdot D_{\text{sed}}$ | **Canceled algebraically in `res_pest`** (not stored separately; only `ben_act_dep` enters `#L112`) |

In [`res_pest.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90), substituting Equation 8:4.2.12 into Equation 8:4.2.11 cancels the surface area $SA$, leaving the daily fraction resuspended equal to the ratio of resuspension velocity to active sediment depth, capped at the available benthic mass `tpest2`:

[res_pest.f90#L111-L121](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L111-L121)

```fortran
        !! determine pesticide resuspended into lake water
        resuspst = pestdb(ipest_db)%aq_resus * tpest2 / pestdb(ipest_db)%ben_act_dep
        if (resuspst > tpest2) then
          resuspst = tpest2
          tpest2 = 0.
          tpest1 = tpest1 + resuspst
        else
          tpest2 = tpest2 - resuspst
          tpest1 = tpest1 + resuspst
        end if
        respst_d(jres)%pest(ipst)%resus = resuspst
```

By source reading, four code-level behaviors affect reservoir pesticide resuspension:

- **Execution gating and sequential order:** Reservoir pesticide routing is invoked only for reservoirs ([`res_control.f90#L217-L220`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L217-L220), once the reservoir operational date at [`res_control.f90#L43-L44`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L43-L44) is reached; the wetland call is commented out at [`wetland_control.f90#L247`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L247)) and executes only when stored volume `res(jres)%flo > 1.` cubic meters ([`res_pest.f90#L40`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L40)). Within the daily loop, resuspension runs immediately after settling ([`res_pest.f90#L99-L109`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L99-L109)), so `tpest2` already includes the day's settled mass, and transfers `resuspst` into `tpest1` prior to diffusion, benthic decay, burial, and reservoir outflow ([`res_pest.f90#L123-L190`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L123-L190)).
- **Missing zero and negative guards on `ben_act_dep` and `aq_resus`:** The derived-type default for `pestdb(ipest_db)%ben_act_dep` is `0.` ([`pesticide_data_module.f90#L17`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pesticide_data_module.f90#L17)), and [`res_pest.f90#L112`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L112) divides by `ben_act_dep` without a positive guard (or a `tpest2 > 0.` guard). Setting `ben_act_dep == 0.` causes division by zero (`Inf` or `NaN` even when `tpest2 == 0.`), whereas negative `ben_act_dep` or `aq_resus` yields an unguarded negative flux because only an upper cap (`resuspst > tpest2`) is checked ([`res_pest.f90#L113-L120`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L113-L120)).
- **Calibration support:** Both `pst_aq_resus` ([`cal_parm_select.f90#L666-L668`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L666-L668)) and `pst_ben_act_dep` ([`cal_parm_select.f90#L678-L680`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L678-L680)) update `pestdb%aq_resus` and `pestdb%ben_act_dep`, which `res_pest` reads directly each day.
- **Unit comment mismatch:** Comments in [`res_pest.f90#L16-L17`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L16-L17) and [`reservoir_module.f90#L8`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/reservoir_module.f90#L8) label `tpest1`, `tpest2`, and `resuspst` as `mg pst`, whereas [`res_pesticide_module.f90#L13`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pesticide_module.f90#L13) and [`res_pesticide_module.f90#L53`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pesticide_module.f90#L53) declare and output `respst_d(jres)%pest(ipst)%resus` (`resuspend_kg`) in `kg` with no conversion factor.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $pst_{\text{rsp,wtr}}$ | `respst_d(jres)%pest(ipst)%resus` (`resuspst`, capped at `tpest2`) | Moved from `tpest2` to `tpest1` and logged in [`res_pest.f90#L112-L121`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L112-L121) |
| $v_r$ | `pestdb(ipest_db)%aq_resus` ($\text{m/day}$) | Input column [aq\_resus](../../../../introduction-1/databases/pesticide.pes/aq_resus.md) in `pesticide.pes` |
| $SA$ | Canceled algebraically (`res_wat_d(jres)%area_ha * 10000.` cancels in $SA / V_{\text{tot}}$) | Eliminated upon substituting Equation 8:4.2.12 into Equation 8:4.2.11 in [`res_pest.f90#L112`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L112) |
| $pst_{\text{lksed}}$ | `tpest2` (after settling) | Initialized from `res_benthic(jres)%pest(ipst)` at [`res_pest.f90#L49`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L49) and incremented by settling at [`res_pest.f90#L99-L109`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L99-L109) |
| $V_{\text{tot}}$ | Implicit `SA * pestdb(ipest_db)%ben_act_dep` (cancels $SA$) | Not stored separately; only active depth enters [`res_pest.f90#L112`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L112) |
| $D_{\text{sed}}$ | `pestdb(ipest_db)%ben_act_dep` ($\text{m}$) | Input column [ben\_act\_dep](../../../../introduction-1/databases/pesticide.pes/ben_act_dep.md) in `pesticide.pes` |

### Changes from SWAT 2009

SWAT+ retains Equations 8:4.2.11–8:4.2.12 (former SWAT 2009 Equations 8:4.2.10–8:4.2.11) (canceling $SA$ algebraically and capping daily resuspension at available benthic mass `tpest2`), moves the resuspension velocity and active sediment depth from per-reservoir `.lwq` inputs (`LKPST_RSP`, `LKSPST_ACT`) to the shared `pesticide.pes` database (`aq_resus`, `ben_act_dep`), and restricts execution to reservoirs with stored volume `> 1` cubic meter.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §8:4.2.3, Eqs. 8:4.2.10–8:4.2.11. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=586)
- Chapra, S. C. (1997). *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
