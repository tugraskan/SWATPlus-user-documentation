# Sediment Outflow from Water Bodies

Released water carries suspended sediment at the concentration remaining after settling. Outgoing sediment is limited to the available suspended mass.

$$
M_{\text{out}}=\min\left(M_{\text{store}},\frac{C_f V_{\text{out}}}{10^6}\right)
\qquad \text{8:2.3.1}
$$

where $M_{\text{out}}$ and $M_{\text{store}}$ are the released and available sediment masses in metric tonnes, $C_f$ is the suspended concentration after [settling](settling.md) in mg/L, and $V_{\text{out}}$ is the release volume in m$^3$ supplied to the sediment routine.

### Source Code Implementation

| Input | How SWAT+ uses it |
| --- | --- |
| [rel in reservoir.res](../../../introduction-1/reservoirs/reservoir.res/rel.md) or [rel in wetland.wet](../../../introduction-1/wetlands/wetland.wet/rel.md) | Selects the [res\_rel.dtl](../../../introduction-1/decision-tables/res_rel.dtl/README.md) decision table (or [res\_conds.dat](../../../introduction-1/reservoirs/res_conds.dat/README.md) condition table for reservoirs) that computes $V_{\text{out}}$. |
| [weir.res](../../../introduction-1/reservoirs/weir.res/README.md) and [management.sch](../../../introduction-1/landuse-and-management/management.sch/README.md) | Supply weir geometry (`c`, `k`, `w`, `h`) and paddy weir operations (`iweir`) for paddy outflow and weir-based decision-table releases. |
| [sed in reservoir.res](../../../introduction-1/reservoirs/reservoir.res/sed.md) or [sed in wetland.wet](../../../introduction-1/wetlands/wetland.wet/sed.md) | Selects the [sediment.res](../../../introduction-1/reservoirs/sediment.res/README.md) record whose [nsed](../../../introduction-1/reservoirs/sediment.res/nsed.md) and [d50](../../../introduction-1/reservoirs/sediment.res/d50.md) determine $C_f$. |

The outgoing load is driven by the [reservoir release](../impoundment-water-routing/reservoirs/outflow/README.md) or [wetland outlet](../impoundment-water-routing/ponds-wetlands/outflow/README.md) volume `ht2%flo` and the concentration remaining after settling. [res_sediment](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_sediment.f90#L55-L59) sets `ht2%sed = 0.` unless `abs(ht2%flo) >= 1.e-30`, multiplies `sed_ppm` by `ht2%flo / 1000000.`, caps the outgoing mass at `wbody%sed`, and subtracts `ht2%sed` from `wbody%sed`.

In [res_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L161-L191), `res_sediment` runs on the `rel_tbl == "d"` branch before `ht2%flo` is capped against available reservoir storage (`res(jres)%flo`), whereas the `ctbl_*` branch (`res_rel_conds`, [res_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L162-L165)) skips `res_sediment` and leaves `ht2%sed = 0.`. In [wetland_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L208-L236), `res_sediment` runs after `ht2%flo` has been deducted from `wet(j)%flo`; if `dep_init < 0.0001` m and `ht2%flo > 0.`, a subsequent dry-flush MUSLE calculation overwrites `wet(j)%sed`, `sedyld(j)`, and `ht2%sed` (and [wetland_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L253) adds `ht2%sed + sedyld(j)`).
