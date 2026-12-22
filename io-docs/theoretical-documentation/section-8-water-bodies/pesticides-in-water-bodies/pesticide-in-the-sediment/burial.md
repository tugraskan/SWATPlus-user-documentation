# Burial

Pesticide in the sediment layer may be lost permanently from the active layer by burial:

$$pst_{\text{bur}} = v_b \cdot SA \cdot \frac{pst_{\text{lksed}}}{V_{\text{tot}}} \qquad \text{8:4.2.15}$$

where:

- $pst_{\text{bur}}$ is the amount of pesticide removed from sediment via burial ($\text{mg pst}$),
- $v_b$ is the burial velocity ($\text{m/day}$),
- $SA$ is the water body surface area ($\text{m}^2$),
- $pst_{\text{lksed}}$ is the pesticide mass in sediment ($\text{mg pst}$), and
- $V_{\text{tot}}$ is the active sediment-layer volume ($\text{m}^3$), defined in [resuspension](resuspension.md) as the product of surface area and active sediment depth.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 8:4.2.15 Benthic pesticide burial | $pst_{\text{bur}} = v_b \cdot SA \cdot \frac{pst_{\text{lksed}}}{V_{\text{tot}}}$ | **Directly implemented in `res_pest`** after substituting $V_{\text{tot}} = SA \cdot D_{\text{sed}}$ (canceling $SA$), evaluating `ben_bury * tpest2 / ben_act_dep` capped at `tpest2`, deducting from `tpest2`, and logging `bury` (`#L162-L170`) |

In [`res_pest.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90), substituting $V_{\text{tot}} = SA \cdot D_{\text{sed}}$ into Equation 8:4.2.15 cancels $SA$, leaving daily burial as the ratio of burial velocity to active sediment depth times remaining benthic mass `tpest2`, capped at `tpest2`:

[res_pest.f90#L162-L170](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L162-L170)

```fortran
        !! determine pesticide lost from sediment by burial
        bury = pestdb(ipest_db)%ben_bury * tpest2 / pestdb(ipest_db)%ben_act_dep
        if (bury > tpest2) then
          bury = tpest2
          tpest2 = 0.
        else
          tpest2 = tpest2 - bury
        end if
        respst_d(jres)%pest(ipst)%bury = bury
```

By source reading, four code-level behaviors affect reservoir pesticide burial:

- **Execution gating and sequential order:** Reservoir pesticide routing runs only for reservoirs ([`res_control.f90#L217-L220`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L217-L220), once the operational date at [`res_control.f90#L43-L44`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L43-L44) is reached; the wetland call is commented out at [`wetland_control.f90#L247`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L247)) when stored volume `res(jres)%flo > 1.` cubic meters ([`res_pest.f90#L40`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L40)). Burial executes at the end of benthic sediment transformations using `tpest2` remaining after settling ([`res_pest.f90#L99-L109`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L99-L109)), resuspension ([`res_pest.f90#L111-L121`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L111-L121)), diffusion ([`res_pest.f90#L123-L143`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L123-L143)), and benthic decay ([`res_pest.f90#L145-L160`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L145-L160)), prior to reservoir outflow ([`res_pest.f90#L172-L190`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L172-L190)).
- **Missing zero and negative guards on `ben_act_dep` and `ben_bury`:** The derived-type default for `pestdb(ipest_db)%ben_act_dep` is `0.` ([`pesticide_data_module.f90#L17`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pesticide_data_module.f90#L17)), and [`res_pest.f90#L163`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L163) divides by `ben_act_dep` without a positive guard (or `tpest2 > 0.` guard). Setting `ben_act_dep == 0.` causes division by zero (`Inf` or `NaN` even when `tpest2 == 0.`), whereas `ben_act_dep < 0.` or `ben_bury < 0.` yields an unguarded negative flux because only an upper cap (`bury > tpest2`) is checked ([`res_pest.f90#L164-L169`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L164-L169)).
- **Calibration support:** Both `pst_ben_bury` ([`cal_parm_select.f90#L674-L676`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L674-L676)) and `pst_ben_act_dep` ([`cal_parm_select.f90#L678-L680`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L678-L680)) modify `pestdb%ben_bury` and `pestdb%ben_act_dep`, which `res_pest` reads directly each day.
- **Unit comment mismatch:** Comments in [`res_pest.f90#L17`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L17) and [`reservoir_module.f90#L11`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/reservoir_module.f90#L11) label `tpest2` and `bury` as `mg pst`, whereas [`res_pesticide_module.f90#L17`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pesticide_module.f90#L17) and [`res_pesticide_module.f90#L57`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pesticide_module.f90#L57) declare and print `respst_d(jres)%pest(ipst)%bury` (`bury_benth_kg`) in `kg` with no conversion factor.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $pst_{\text{bur}}$ | `respst_d(jres)%pest(ipst)%bury` (`bury`, capped at `tpest2`) | Deducted from `tpest2` and logged in [`res_pest.f90#L163-L170`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L163-L170) |
| $v_b$ | `pestdb(ipest_db)%ben_bury` ($\text{m/day}$) | Input column [ben\_bury](../../../../introduction-1/databases/pesticide.pes/ben_bury.md) in `pesticide.pes` |
| $SA$ | Canceled algebraically (`res_wat_d(jres)%area_ha * 10000.` cancels in $SA / V_{\text{tot}}$) | Eliminated upon substituting $V_{\text{tot}} = SA \cdot D_{\text{sed}}$ in [`res_pest.f90#L163`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L163) |
| $pst_{\text{lksed}}$ | `tpest2` (remaining benthic mass after settling, resuspension, diffusion, and benthic decay) | Initialized from `res_benthic(jres)%pest(ipst)` at [`res_pest.f90#L49`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L49) and updated through [`res_pest.f90#L160`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L160) |
| $V_{\text{tot}}$ | Implicit `SA * pestdb(ipest_db)%ben_act_dep` (cancels $SA$) | Not stored separately; uses input column [ben\_act\_dep](../../../../introduction-1/databases/pesticide.pes/ben_act_dep.md) in `pesticide.pes` at [`res_pest.f90#L163`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L163) |

### Changes from SWAT 2009

SWAT+ retains Equation 8:4.2.15 (former SWAT 2009 Equation 8:4.2.14) (canceling $SA$ via $V_{\text{tot}} = SA \cdot D_{\text{sed}}$ and capping daily burial at `tpest2`) while replacing the SWAT 2009 per-reservoir `.lwq` sediment pesticide inputs (legacy Table 8:4-2) with shared `pesticide.pes` database parameters and `sediment.res` properties, gated to reservoirs with stored volume `> 1` cubic meter. In particular, `LKPST_MIX` supplied $v_d$ directly in `.lwq`, whereas SWAT+ computes `aq_mix` from `mol_wt` and `bd`.

| SWAT 2009 `.lwq` variable | SWAT+ Fortran / input mapping | SWAT+ input file(s) |
| --- | --- | --- |
| `LKPST_KOC` | [soil\_ads](../../../../introduction-1/databases/pesticide.pes/soil_ads.md) (`pestdb%koc`) and [carbon](../../../../introduction-1/reservoirs/sediment.res/carbon.md) (`res_sed%carbon`) | `pesticide.pes`, `sediment.res` |
| `LKSPST_REA` | [ben\_hlife](../../../../introduction-1/databases/pesticide.pes/ben_hlife.md) (`pestdb%ben_hlife`, precomputed into `pestcp%decay_b`) | `pesticide.pes` |
| `LKPST_RSP` | [aq\_resus](../../../../introduction-1/databases/pesticide.pes/aq_resus.md) (`pestdb%aq_resus`) | `pesticide.pes` |
| `LKSPST_ACT` | [ben\_act\_dep](../../../../introduction-1/databases/pesticide.pes/ben_act_dep.md) (`pestdb%ben_act_dep`) | `pesticide.pes` |
| `LKPST_MIX` | [mol\_wt](../../../../introduction-1/databases/pesticide.pes/mol_wt.md) (`pestdb%mol_wt`) and [bd](../../../../introduction-1/reservoirs/sediment.res/bd.md) (`res_sed%bd`) | `pesticide.pes`, `sediment.res` |
| `LKSPST_BRY` | [ben\_bury](../../../../introduction-1/databases/pesticide.pes/ben_bury.md) (`pestdb%ben_bury`) | `pesticide.pes` |

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §8:4.2.5, Eq. 8:4.2.14. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=588)
- Chapra, S. C. (1997). *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
