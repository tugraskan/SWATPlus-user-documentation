# Ponds, Wetlands, and Paddies

Ponds, depressional wetlands, and bunded rice paddies detain water directly on top of an HRU rather than sitting as separate reach nodes in the main channel network. Their water budget couples standing surface water with vertical soil-profile infiltration, canopy-attenuated evaporation, paddy irrigation additions, overbank floodwater transfers from adjacent channels, and either weir-controlled or decision-table outflow.

Topics covered in this section:
- [Surface Area](surface-area.md) — quadratic depth-volume scaling, emergency/principal capacities, and flat-paddy assumptions.
- [Inflow](inflow.md) — HRU run-on, tile inflow, paddy irrigation, and channel overbank filling.
- [Precipitation](precipitation.md) — direct rainfall additions over the HRU wetland area.
- [Evaporation](evaporation.md) — canopy-shaded free-surface evaporation prior to soil evaporation.
- [Seepage](seepage.md) — soil-saturation-constrained vertical infiltration and groundwater exchange.
- [Outflow](outflow/README.md) — paddy weir discharge and decision-table wetland release.

### Source Code Implementation

Wetland geometry and initial storage are set in [`wet_initial.f90#L130-L219`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L130-L219) after reading `hydrology.wet` in [`wet_read_hyd.f90#L1-L101`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_read_hyd.f90#L1-L101). Each day inside [`hru_control.f90#L272-L352`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L272-L352), standing-water evaporation runs first in [`et_act.f90#L139-L200`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L139-L200) (`#L307`), followed by wetland precipitation, irrigation, seepage, outflow, and sediment updates in [`wetland_control.f90#L55-L236`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L55-L236) (`#L338`). Note that `43ce5456` contains indexing issues in `wet_read_hyd` (`wet_hyd(ires)`/`soil(ires)`) and `et_act` (`ihyd = wet_dat(ires)%hyd`) logged in `MODEL_ISSUES.md`.

| Input | How SWAT+ uses it |
| --- | --- |
| [`wetland.wet`](../../../../introduction-1/wetlands/wetland.wet/README.md) | Maps each wetland HRU to initial state, hydrology, release rules, sediment, nutrients, and weir records |
| [`hydrology.wet`](../../../../introduction-1/wetlands/hydrology.wet/README.md) | Sets principal/emergency depths and area fractions, bed conductivity, evaporation coefficient, and quadratic coefficients |
| [`res_rel.dtl`](../../../../introduction-1/decision-tables/res_rel.dtl/README.md) | Governs outflow for non-paddy wetlands in `wetland_control` |
| [`weir.res`](../../../../introduction-1/reservoirs/weir.res/README.md) | Defines weir crest height, width, discharge coefficient, and exponent for paddy HRUs |
