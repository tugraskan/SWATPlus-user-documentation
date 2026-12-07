# Sediment in Water Bodies

Reservoirs and wetland surface stores receive sediment with inflow. SWAT+ estimates a mixed suspended sediment concentration from the stored mass and water volume. Some sediment settles, and part of the remaining suspended load leaves in released water.

* [Sediment mass balance and initial storage](mass-balance.md)
* [Sediment settling and its inputs](settling.md)
* [Sediment outflow](sediment-outflow.md)

### Source Code Implementation

The [reservoir sediment selector](../../../introduction-1/reservoirs/reservoir.res/sed.md) and the [wetland sediment selector](../../../introduction-1/wetlands/wetland.wet/sed.md) both point to named records in [sediment.res](../../../introduction-1/reservoirs/sediment.res/README.md). The selected record supplies the equilibrium concentration and median particle diameter used by the settling calculation. Initial sediment concentration comes from a separate [initial water record](../../../introduction-1/initialization/om_water.ini/sed.md).

[res_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L134-L166) calls [res_sediment](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_sediment.f90#L1-L64) only on the reservoir decision-table branch (`rel_tbl == "d"`), before [res_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L168-L205) adds precipitation and deducts release, evaporation, and seepage; the `ctbl_*` condition-table branch ([res_rel_conds](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L162-L165)) does not call `res_sediment`. By contrast, [wetland_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L180-L208) applies seepage and deducts wetland or paddy release before calling [res_sediment](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_sediment.f90#L1-L64), and then runs a separate dry-flush check at [wetland_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L227-L236).
