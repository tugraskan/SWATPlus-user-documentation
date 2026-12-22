# Sediment Outflow from Water Bodies

Released water carries suspended sediment at the concentration remaining after settling. Physically, outgoing sediment cannot exceed the suspended mass available in storage.

$$
M_{\text{out}} = \frac{C_f V_{\text{out}}}{10^6} \qquad \text{8:2.3.1}
$$

where:

- $M_{\text{out}}$ is the sediment mass transported out of the water body with outflow during the day (metric tons).
- $C_f$ is the suspended sediment concentration remaining after [settling](settling.md) ($\text{mg/L}$).
- $V_{\text{out}}$ is the outflow volume supplied to the sediment routine ($\text{m}^3$).
- $10^6$ converts milligrams per liter times cubic meters to metric tons.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 8:2.3.1 Outgoing suspended sediment load | $M_{\text{out}} = C_f V_{\text{out}} / 10^6$ | **Guarded and storage-capped in `res_sediment`** (`abs(ht2%flo) >= 1.e-30` and `Min(wbody%sed, ...)`; reservoir uses pre-capped `ht2%flo` and skips on `ctbl_*`; wetland dry flush overwrites via MUSLE) |

Outgoing load is driven by the [reservoir release](../impoundment-water-routing/reservoirs/outflow/README.md) or [wetland outlet](../impoundment-water-routing/ponds-wetlands/outflow/README.md) volume `ht2%flo` and post-settling concentration `sed_ppm`. [`res_sediment.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_sediment.f90#L55-L59) computes `ht2%sed` (setting `0.` when outflow is below `1.e-30` m³), caps it at `wbody%sed`, and subtracts it from storage (the storage cap can bind when `sed_ppm` hits its `1.e-6` mg/L floor, when reservoir `ht2%flo` is uncapped, or when wetland `wet(j)%flo` was already reduced by `ht2%flo` before `res_sediment` runs):

```fortran
        !! compute sediment leaving reservoir - ppm -> t, above and at or below nsed, not more than is stored
        !! (ht2%flo today's outflow can be ~0/denormal -> guard the multiply)
        ht2%sed = 0.
        if (abs(ht2%flo) >= 1.e-30) ht2%sed = Min(wbody%sed, sed_ppm * ht2%flo / 1000000.)
        wbody%sed = Max(0., wbody%sed - ht2%sed)
```

In [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L161-L185), `res_sediment` runs on the `rel_tbl == "d"` branch before `ht2%flo` is capped against available reservoir storage plus direct precipitation ([`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L178-L185)), whereas the `ctbl_*` condition-table branch (`res_rel_conds`, [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L162-L166)) skips `res_sediment` and leaves `ht2%sed = 0.` from [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L40). In [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L208-L236), `res_sediment` runs after `ht2%flo` has been deducted from `wet(j)%flo`; if initial depth was below `0.0001` m and `ht2%flo > 0.`, a subsequent dry-flush MUSLE calculation overwrites `wet(j)%sed`, `sedyld(j)`, and `ht2%sed` (and [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L253) then adds `ht2%sed + sedyld(j) * bypass` with `bypass = 1.` from [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L25)).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Outgoing sediment mass $M_{\text{out}}$ | `ht2%sed` | Computed in `res_sediment` (or wetland dry-flush overwrite; metric tons) |
| Post-settling concentration $C_f$ | `sed_ppm` | Settled concentration from [settling](settling.md) (mg/L) |
| Outflow water volume $V_{\text{out}}$ | `ht2%flo` | Pre-cap reservoir release ([Reservoir Outflow](../impoundment-water-routing/reservoirs/outflow/README.md)) or wetland/paddy discharge ([Wetland Outflow](../impoundment-water-routing/ponds-wetlands/outflow/README.md); $\text{m}^3$) |

### Changes from SWAT 2009

SWAT+ retains SWAT 2009 equation 8:2.3.1 (scaling concentration in mg/L by $10^{-6}$ to metric tons per $\text{m}^3$) and adds a denormal outflow guard (`abs(ht2%flo) >= 1.e-30`) and storage cap (`Min(wbody%sed, ...)`). Unlike SWAT 2009's uniform water-body calculation, SWAT+ evaluates sediment outflow before reservoir release capping on the decision-table path, skips it on the `ctbl_*` condition-table path, and overrides it with a MUSLE dry-flush calculation in initially dry wetlands.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §8:2.3, Eq. 8:2.3.1. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=566)
