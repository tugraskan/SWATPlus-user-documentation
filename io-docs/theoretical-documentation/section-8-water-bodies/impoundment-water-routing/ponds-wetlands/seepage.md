# Seepage

Standing water can infiltrate through the bed of a pond, wetland, or rice paddy into the soil below. In the conductivity-based calculation, the bed's effective saturated hydraulic conductivity sets the potential depth of drainage under a unit hydraulic gradient. Water can pass through the bed faster when conductivity is higher or when more of the bed is wetted.

$$
V_{\text{pot}} = 240 K_{\text{bed}} SA \qquad \text{8:1.2.10}
$$

where $V_{\text{pot}}$ is potential seepage volume over one day ($\text{m}^3$), $K_{\text{bed}}$ is effective saturated bed hydraulic conductivity ($\text{mm h}^{-1}$), and $SA$ is the wetted surface area ($\text{ha}$), used as a proxy for bed area. The factor of 240 combines 24 hours in the daily step with 10 cubic metres per millimetre over one hectare. For a paddy the wetted area is taken as the full hydrologic response unit. For other wetlands it varies with storage.

The initial seepage estimate is capped at the water standing after precipitation and irrigation have been added, before the daily release. This volume is expressed as an equivalent depth over the full response unit for the soil calculation. When that depth exceeds 0.1 mm, the model tests whether the soil can accept the water. From the top down, each layer temporarily receives the incoming depth. Only water above 99.9% of the layer's saturated storage is passed down, up to the layer's saturated conductivity multiplied by 24 hours. In a second pass from the bottom up, the model checks for water above full saturation. Water rejected at the top stays in surface storage.

$$
V_{\text{seep}} = \max\!\left(0,\;\min(V_{\text{pond}},V_{\text{pot}})-10A_{\text{HRU}}D_{\text{rej}}\right)
$$

where $V_{\text{seep}}$ is daily seepage after the soil acceptance check ($\text{m}^3$), $V_{\text{pond}}$ is standing volume before seepage ($\text{m}^3$), $V_{\text{pot}}$ is potential bed drainage ($\text{m}^3$), $A_{\text{HRU}}$ is full hydrologic response unit area ($\text{ha}$), and $D_{\text{rej}}$ is the rejected soil water depth ($\text{mm}$), taken as zero when the check is skipped. The resulting seepage is supplied to soil water routing. The model transfers a share of the wetland nutrient mass to the top layer using the fraction of standing volume that seeps.

$$
f_{\text{seep}} =
\begin{cases}
V_{\text{seep}}/V_{\text{before}}, & V_{\text{before}} > 0.01\,\text{m}^3,\\
0, & V_{\text{before}} \le 0.01\,\text{m}^3.
\end{cases}
$$

where $f_{\text{seep}}$ is the dimensionless fraction of wetland nutrient mass transferred to the top soil layer, $V_{\text{seep}}$ is the seepage volume deducted from standing storage ($\text{m}^3$), and $V_{\text{before}}$ is the standing volume immediately before that deduction ($\text{m}^3$), including any groundwater inflow.

### Groundwater interaction

With the spatial groundwater model and wetland exchange enabled, the difference between the wetland surface elevation and the water table in each connected cell determines the direction of flow. Flow increases with the head difference and the overlap area, and decreases as the bed gets thicker.

$$
Q = K_{\text{bed,day}} A_{\text{cell}} \frac{H_{\text{wet}}-H_{\text{gw}}}{B}
$$

where:

- $Q$ is the signed daily flow rate through the bed ($\text{m}^3\,\text{d}^{-1}$), positive toward the soil and negative into the wetland.
- $K_{\text{bed,day}}$ is the bed hydraulic conductivity ($\text{m}\,\text{d}^{-1}$).
- $A_{\text{cell}}$ is the wetted area assigned to the cell ($\text{m}^2$).
- $H_{\text{wet}}$ is wetland stage, calculated from the response unit elevation and water depth over the wetted area ($\text{m}$).
- $H_{\text{gw}}$ is the groundwater head in the cell ($\text{m}$).
- $B$ is the effective bed thickness ($\text{m}$).

Inflow from each cell is limited by its available groundwater storage and is added to the wetland. The sum of outward flows is capped by the resulting ponded volume and sent through the same soil acceptance check.

### Source Code Implementation

[`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L52-L105) initializes `wsa1` as `10 * hru(j)%area_ha` and adds precipitation and irrigation using that full area. For wetland hydrology names other than `'paddy'`, it computes `wet_wat_d(j)%area_ha` from the full area times `wet_fr`, bounded from `0.01` to `1.`. The `'paddy'` name retains the full area. The conductivity branch caps `hru(j)%wet_hc * 24. * wet_wat_d(j)%area_ha * 10.` against standing storage before release is calculated in [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L168-L193).

[`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L99-L106) calls `gwflow_wetland(j)` when `bsn_cc%gwflow == 1`. [`gwflow_wetland.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_wetland.f90#L37-L89) requires `gw_wet_flag == 1` and connected cells for exchange. It distributes the wetted area by cell overlap fraction and books inflow as an aquifer withdrawal. [`gwflow_wetland.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_wetland.f90#L101-L149) adds nitrate and soluble phosphorus to the wetland on inflow when solute transport is enabled. It adds water to the wetland and returns the capped outward volume for soil infiltration. When the exchange flag is off, seepage retains its stored value and the bed-conductivity branch is skipped.

[`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_read.f90#L1164-L1171) initializes bed thickness to `0.25` m. [`wet_read_hyd.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_read_hyd.f90#L73-L97) stores overrides from `gwflow.wetland` by HRU index. [`gwflow_wetland.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_wetland.f90#L37-L42) sets `ires` from the wetland database pointer, and [`gwflow_wetland.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_wetland.f90#L64-L83) and [`gwflow_wetland.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_wetland.f90#L126-L131) use `wet_thick(ires)`. An override can therefore affect a different wetland or be missed. For a nonpositive thickness the outward branch uses `0.10` m. The inflow branch divides by the stored thickness without that safeguard.

[`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L108-L139) applies the soil acceptance check to both estimates using temporary layer storage `swst`. In the upward pass, `volex` is left unchanged when the receiving layer stays below or at saturation. Excess already absorbed by that layer can be carried further upward and counted as rejection. The temporary array is declared as `swst(20)` in [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L45-L52), so this check can access it out of bounds for profiles with more than 20 model layers. Once the estimate is deducted from storage, [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L141-L165) apportions nitrate, ammonium, soluble phosphorus, organic nitrogen, and sediment-associated phosphorus to the top soil layer. [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L344-L360) supplies `hru(j)%water_seep` as `inflpcp` and calls soil water routing. During that routing, [`swr_satexcess.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_satexcess.f90#L81-L111) can return further excess to storage or send it to outflow when the weir height is below `0.001` m. It adjusts the HRU seepage depth while leaving the earlier wetland seepage volume in place.

The groundwater inflow water budget records a withdrawal, but the solute budget stores the transferred mass with a positive sign in [`gwflow_wetland.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_wetland.f90#L103-L122). [`gwflow_simulate.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_simulate.f90#L282-L299) adds that term to the cell source total, and [`gwflow_solute.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_solute.f90#L98-L117) adds the total in the cell mass update. With heat transport on, [`gwflow_wetland.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_wetland.f90#L89-L99) computes the heat withdrawal using the cell's available volume rather than the volume transferred.

On dry days, the ponding branch leaves `wet_wat_d(j)%seep` unchanged. [`wetland_output.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_output.f90#L19-L34) can carry that value forward in the wetland output, even though the HRU seepage depth is reset in [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L69-L83).

| Input | How SWAT+ uses it |
| --- | --- |
| [`k`](../../../../introduction-1/wetlands/hydrology.wet/k.md) | Provides the initial bed conductivity `hru(j)%wet_hc` in [`wet_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L127-L134). For nonpositive entries, [`wet_read_hyd.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_read_hyd.f90#L53-L63) uses first-layer conductivity from the soil array at the hydrology row index. Puddling can replace `wet_hc` through [`actions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L965-L974) or [`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L592-L600). |
| [`gwflow`](../../../../introduction-1/basin-1/codes.bsn/gwflow.md) | Selects the cell exchange routine at `1`. Exchange requires its own wetland flag. With the basin switch off, the bed-conductivity estimate is used. |
| [`hru_frac`](../../../../introduction-1/wetlands/hydrology.wet/hru_frac.md) | Read into `frac` in [`wet_read_hyd.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_read_hyd.f90#L53-L58) and declared in [`reservoir_data_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/reservoir_data_module.f90#L82-L96). It is unused in the seepage calculation. The wetted area comes from the storage-area relation or full paddy area. |

### Changes from SWAT 2009

SWAT 2009 calculated seepage from bed conductivity and water surface area. SWAT+ retains equation 8:1.2.10 as the uncapped conductivity estimate, then limits the loss by ponded storage and tests soil acceptance. The spatial groundwater option supplies a head-driven estimate and can also add groundwater to the wetland. [SWAT 2009 Theoretical Documentation, p. 524](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=553).

### Related literature

Sakaguchi et al. (2014b) introduced a potential percolation rate for ponded rice paddies in a modified SWAT model. [Development and evaluation of a paddy module for improving hydrological simulation in SWAT](https://doi.org/10.1016/j.agwat.2014.01.009).

Bailey et al. (2020) describe the cell-based SWAT+ groundwater balance and Darcy exchange across a surface-water bed. Their paper illustrates streambed exchange. [A New Physically-Based Spatially-Distributed Groundwater Flow Module for SWAT+](https://doi.org/10.3390/hydrology7040075).
