# Wetland and Paddy Outlet Calculations

Wetland release may follow a configured operating rule. Paddy weir release depends on ponding depth above the crest and the available volume. A weir controls how quickly ponded water can leave the HRU.

### Source Code Implementation

[wetland_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L174-L193) evaluates the non-paddy decision conditions and applies the reservoir release routine. The paddy branch uses [res_weir_release](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_weir_release.f90#L51-L98) to handle water above emergency storage and discharge above the weir crest, limiting discharge to available volume. The routine also has a daily integration pathway ([res_weir_release](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_weir_release.f90#L100-L122)).
