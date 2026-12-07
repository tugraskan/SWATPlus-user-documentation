# Outflow

Surface outflow from an HRU-embedded pond, wetland, or paddy occurs either through physical weir overtopping (for bunded rice paddies) or through conditional decision-table release rules (for natural or managed wetlands and ponds). Outflow released from standing water becomes surface runoff leaving the HRU toward the downstream routing network.

Detailed formulation and code behavior are covered in [Wetland and Paddy Outflow](wetland-outflow.md).

### Source Code Implementation

In [`wetland_control.f90#L179-L204`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L179-L204), outflow computation branches on the hydrology record name `wet_dat_c(ires)%hyd`: `'paddy'` HRUs call [`res_weir_release.f90#L1-L132`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_weir_release.f90#L1-L132), whereas all other wetlands evaluate decision table `dtbl_res(irel)` through `conditions` and [`res_hydro.f90#L103-L353`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L103-L353). Released outflow `ht2%flo` is converted to runoff depth `surfq(j) = ht2%flo / wsa1` ([`wetland_control.f90#L196`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L196)), which is reconciled inside [`hru_control.f90#L627-L635`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L627-L635).

| Input | How SWAT+ uses it |
| --- | --- |
| [`hyd`](../../../../../introduction-1/wetlands/wetland.wet/hyd.md) | Switches between `'paddy'` weir discharge and decision-table wetland release |
| [`rel`](../../../../../introduction-1/wetlands/wetland.wet/rel.md) | Points non-paddy wetlands to a decision table in `res_rel.dtl` |
| [`weir`](../../../../../introduction-1/wetlands/wetland.wet/weir.md) | Unread trailing token in `wetland.wet`; paddy weir ID `iweir` is updated via `management.sch` |
| [`res_rel.dtl`](../../../../../introduction-1/decision-tables/res_rel.dtl/README.md) | Supplies conditional outflow rules for non-paddy wetlands and ponds |
| [`weir.res`](../../../../../introduction-1/reservoirs/weir.res/README.md) | Supplies weir crest height, width, discharge coefficient, and exponent for paddy discharge |
