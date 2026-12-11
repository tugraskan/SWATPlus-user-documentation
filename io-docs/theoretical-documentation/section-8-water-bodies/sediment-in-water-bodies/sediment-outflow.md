# Sediment Outflow from Water Bodies

Released water carries suspended sediment at the concentration remaining after settling. Outgoing sediment is limited to the available suspended mass.

$$
M_{\text{out}}=\min\left(M_{\text{store}},\frac{C_f V_{\text{out}}}{10^6}\right)
\qquad \text{8:2.3.1}
$$

where $M_{\text{out}}$ and $M_{\text{store}}$ are the released and available sediment masses in metric tonnes, $C_f$ is the suspended concentration after [settling](settling.md) in mg/L, and $V_{\text{out}}$ is the release volume in m$^3$ supplied to the sediment routine.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 8:2.3.1 Outgoing suspended sediment load | $M_{\text{out}} = \min(M_{\text{store}}, C_f V_{\text{out}} / 10^6)$ | **Guarded in `res_sediment`** (`abs(ht2%flo) >= 1.e-30`; reservoir uses pre-capped `ht2%flo` and skips on `ctbl_*`; wetland dry flush overwrites via MUSLE) |

Outgoing load is driven by the [reservoir release](../impoundment-water-routing/reservoirs/outflow/README.md) or [wetland outlet](../impoundment-water-routing/ponds-wetlands/outflow/README.md) volume `ht2%flo` and post-settling concentration `sed_ppm`. [`res_sediment.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_sediment.f90#L55-L59) computes `ht2%sed` (setting `0.` when outflow is below `1.e-30` m³), caps it at `wbody%sed`, and subtracts it from storage:

```fortran
        !! compute sediment leaving reservoir - ppm -> t, above and at or below nsed, not more than is stored
        !! (ht2%flo today's outflow can be ~0/denormal -> guard the multiply)
        ht2%sed = 0.
        if (abs(ht2%flo) >= 1.e-30) ht2%sed = Min(wbody%sed, sed_ppm * ht2%flo / 1000000.)
        wbody%sed = Max(0., wbody%sed - ht2%sed)
```

In [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L161-L191), `res_sediment` runs on the `rel_tbl == "d"` branch before `ht2%flo` is capped against available reservoir storage (`res(jres)%flo`), whereas the `ctbl_*` condition-table branch (`res_rel_conds`, [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L162-L165)) skips `res_sediment` and leaves `ht2%sed = 0.`. In [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L208-L236), `res_sediment` runs after `ht2%flo` has been deducted from `wet(j)%flo`; if initial depth was below `0.0001` m and `ht2%flo > 0.`, a subsequent dry-flush MUSLE calculation overwrites `wet(j)%sed`, `sedyld(j)`, and `ht2%sed` (and [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L253) adds `ht2%sed + sedyld(j)`).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Outgoing sediment mass $M_{\text{out}}$ | `ht2%sed` | Computed in `res_sediment` (or wetland dry-flush overwrite; t) |
| Available sediment mass $M_{\text{store}}$ | `wbody%sed` after settling | Post-settling stored mass inside `res_sediment` (t) |
| Post-settling concentration $C_f$ | `sed_ppm` | Settled concentration from [settling](settling.md) (mg/L) |
| Outflow water volume $V_{\text{out}}$ | `ht2%flo` | Pre-cap reservoir release or wetland/paddy discharge ($\text{m}^3$) |
| Release table selector | `rel` | [`rel` in `reservoir.res`](../../../introduction-1/reservoirs/reservoir.res/rel.md) / [`rel` in `wetland.wet`](../../../introduction-1/wetlands/wetland.wet/rel.md) -> [`res_rel.dtl`](../../../introduction-1/decision-tables/res_rel.dtl/README.md) or [`res_conds.dat`](../../../introduction-1/reservoirs/res_conds.dat/README.md) |
| Weir rating & schedule | `res_weir(iweir)` | [`weir.res`](../../../introduction-1/reservoirs/weir.res/README.md) and [`management.sch`](../../../introduction-1/landuse-and-management/management.sch/README.md) |
| Sediment record selector | `sed` | [`sed` in `reservoir.res`](../../../introduction-1/reservoirs/reservoir.res/sed.md) / [`sed` in `wetland.wet`](../../../introduction-1/wetlands/wetland.wet/sed.md) -> [`sediment.res`](../../../introduction-1/reservoirs/sediment.res/README.md) ([`nsed`](../../../introduction-1/reservoirs/sediment.res/nsed.md), [`d50`](../../../introduction-1/reservoirs/sediment.res/d50.md)) |
