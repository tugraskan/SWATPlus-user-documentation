# Impoundment Water Routing

The daily water balance of an impoundment tracks storage volume $V$ in response to inflow, direct precipitation, evaporation, bed seepage, and surface outflow:

$$V = V_{\text{stored}} + V_{\text{flowin}} + V_{\text{pcp}} - V_{\text{evap}} - V_{\text{seep}} - V_{\text{flowout}}$$

where:
- $V$ is end-of-day impoundment water volume ($\text{m}^3$)
- $V_{\text{stored}}$ is beginning-of-day impoundment water volume ($\text{m}^3$)
- $V_{\text{flowin}}$ is surface inflow, run-on, or irrigation volume entering the impoundment ($\text{m}^3$)
- $V_{\text{pcp}}$ is direct precipitation volume falling onto the water surface ($\text{m}^3$)
- $V_{\text{evap}}$ is evaporation loss from the free water surface ($\text{m}^3$)
- $V_{\text{seep}}$ is downward seepage through the impoundment bed ($\text{m}^3$)
- $V_{\text{flowout}}$ is surface outflow discharged from the impoundment ($\text{m}^3$)

Subchapters organize water routing separately for:
- [Ponds and Wetlands](ponds-wetlands/README.md) — HRU-embedded depressional wetlands, ponds, and bunded rice paddies.
- [Reservoirs](reservoirs/README.md) — stream-network reservoirs with principal/emergency storage-area curves and controlled or uncontrolled releases.

### Source Code Implementation

Standalone reservoirs execute [`res_control.f90#L43-L206`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L43-L206), adding inflow (`ht1`), updating 60-month inflow/demand memory, evaluating release via decision tables ([`res_hydro.f90#L103-L353`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L103-L353)) or legacy condition tables ([`res_rel_conds.f90#L1-L72`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_rel_conds.f90#L1-L72)), computing `res_sediment` (in the decision-table branch), and sequentially capping outflow, evaporation, and seepage against available storage.

HRU-embedded wetlands and paddies evaluate standing-water evaporation first in [`et_act.f90#L139-L200`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L139-L200) ([`hru_control.f90#L307`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L307)) and then execute [`wetland_control.f90#L55-L236`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L55-L236) at [`hru_control.f90#L338-L347`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L338-L347), adding precipitation and irrigation, updating surface area, deducting soil-constrained seepage (`wet_hc` and soil `ul` saturation cap, or `gwflow_wetland`), discharging over a weir ([`res_weir_release.f90#L1-L132`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_weir_release.f90#L1-L132)) for `'paddy'` or via [`res_hydro.f90#L103-L353`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L103-L353) otherwise, and calling `res_sediment`.

| Input | How SWAT+ uses it |
| --- | --- |
| [`reservoir.res`](../../../introduction-1/reservoirs/reservoir.res/README.md) | Configures standalone network reservoirs routed by `res_control` |
| [`wetland.wet`](../../../introduction-1/wetlands/wetland.wet/README.md) | Configures HRU-embedded ponds, wetlands, and paddies routed by `wetland_control` |
| [`res_rel.dtl`](../../../introduction-1/decision-tables/res_rel.dtl/README.md) | Supplies conditional release rules evaluated by `conditions` and `res_hydro` |
