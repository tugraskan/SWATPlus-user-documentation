# Seepage

Standing water can infiltrate through the bed of a pond, wetland, or rice paddy into the soil below. In the conductivity-based calculation, the bed's effective saturated hydraulic conductivity sets the potential depth of drainage under a unit hydraulic gradient. Water can pass through the bed faster when conductivity is higher or when more of the bed is wetted.

$$
V_{\text{pot}} = 240 K_{\text{bed}} SA \qquad \text{8:1.2.16}
$$

where:

- $V_{\text{pot}}$ is potential seepage volume over one day ($\text{m}^3$).
- $K_{\text{bed}}$ is effective saturated bed hydraulic conductivity ($\text{mm h}^{-1}$).
- $SA$ is the wetted surface area ($\text{ha}$), used as a proxy for bed area.
- $240$ combines 24 hours in the daily step with 10 cubic meters per millimeter over one hectare.

For a paddy the wetted area is taken as the full hydrologic response unit. For other wetlands it varies with storage.

The initial seepage estimate is capped at the water standing after precipitation and irrigation have been added, before the daily release. This volume is expressed as an equivalent depth over the full response unit for the soil calculation. When that depth exceeds 0.1 mm, the model tests whether the soil can accept the water. From the top down, each layer temporarily receives the incoming depth. Only water above 99.9% of the layer's saturated storage is passed down, up to the layer's saturated conductivity multiplied by 24 hours. In a second pass from the bottom up, the model checks for water above full saturation. Water rejected at the top stays in surface storage.

$$
V_{\text{seep}} = V_{\text{lim}} - 10 A_{\text{HRU}} D_{\text{rej}} \qquad \text{8:1.2.17}
$$

where:

- $V_{\text{seep}}$ is daily seepage after the soil acceptance check ($\text{m}^3$).
- $V_{\text{lim}}$ is the potential bed drainage, limited to the water standing before seepage ($\text{m}^3$).
- $A_{\text{HRU}}$ is full hydrologic response unit area ($\text{ha}$).
- $D_{\text{rej}}$ is the rejected soil water depth ($\text{mm}$), taken as zero when the check is skipped.

Seepage is never negative.

The resulting seepage is supplied to soil water routing. The model transfers a share of the wetland nutrient mass to the top layer using the fraction of standing volume that seeps.

$$
f_{\text{seep}} = \frac{V_{\text{seep}}}{V_{\text{before}}} \qquad \text{8:1.2.18}
$$

where:

- $f_{\text{seep}}$ is the dimensionless fraction of wetland nutrient mass transferred to the top soil layer.
- $V_{\text{seep}}$ is the seepage volume deducted from standing storage ($\text{m}^3$).
- $V_{\text{before}}$ is the standing volume immediately before that deduction ($\text{m}^3$), including any groundwater inflow.

No nutrient mass is transferred when there is no standing water.

### Groundwater interaction

With the spatial groundwater model and wetland exchange enabled, the difference between the wetland surface elevation and the water table in each connected cell determines the direction of flow. Flow increases with the head difference and the overlap area, and decreases as the bed gets thicker.

$$
Q = K_{\text{bed,day}} A_{\text{cell}} \frac{H_{\text{wet}}-H_{\text{gw}}}{B} \qquad \text{8:1.2.19}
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

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Potential bed seepage | 8:1.2.16 | Direct when `gwflow == 0` (`hru(j)%wet_hc * 24. * wet_wat_d(j)%area_ha * 10.`) |
| Net seepage after soil check | 8:1.2.17 | Direct in `wetland_control` when proposed seepage depth exceeds `0.1` mm; see known implementation issues below |
| Seepage mass transfer fraction | 8:1.2.18 | Guarded by `0.01` m³ floor (`wet_wat_d(j)%seep + wet(j)%flo > 0.01` in `wetland_control`); see known implementation issues below |
| Darcy groundwater exchange | 8:1.2.19 | Active when `bsn_cc%gwflow == 1` and `gw_wet_flag == 1` in `gwflow_wetland`; see known implementation issues below |

[`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L52-L99) initializes `wsa1` as `10 * hru(j)%area_ha`, adds precipitation and irrigation, and computes `wet_wat_d(j)%area_ha` (using bounded `wet_fr` when `hyd /= 'paddy'`, or full HRU area for `'paddy'`). `wetland_control` selects either `gwflow_wetland` or the storage-capped conductivity estimate before release is calculated ([`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L168-L193)):

[wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L100-L106)

```fortran
        if(bsn_cc%gwflow == 1) then !rtb gwflow
          call gwflow_wetland(j)
        else !original seepage calculations
          !! infiltration of the standing water to the topsoil layer.
          !! Any excess infiltration volume estimated here is reverted (back to waterbody) in swr_satexcess.
          wet_wat_d(j)%seep = min(wet(j)%flo, hru(j)%wet_hc * 24. * wet_wat_d(j)%area_ha * 10.) !m3
        end if !check for gwflow
```

[`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L108-L139) applies the two-pass soil acceptance check using `swst(20)`. `wetland_control` then finalizes `wet_wat_d(j)%seep`, deducts it from `wet(j)%flo`, sets `hru(j)%water_seep`, and computes `seep_rto` above `0.01` m³:

[wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L134-L146)

```fortran
          wet_wat_d(j)%seep = max(0., wet_wat_d(j)%seep - volex * wsa1) !m3
        endif

        wet(j)%flo = wet(j)%flo - wet_wat_d(j)%seep
        !wet_wat_d(j)%area_ha = hru(j)%area_ha
        hru(j)%water_seep = wet_wat_d(j)%seep / wsa1   !mm=m3/(10*ha)

        ! calculate dissolved nutrient infiltration Jaehak 2022
        if (wet_wat_d(j)%seep + wet(j)%flo > 0.01)then
          seep_rto = wet_wat_d(j)%seep / (wet_wat_d(j)%seep + wet(j)%flo)
        else
          seep_rto = 0.
        endif
```

[`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L147-L165) apportions nitrate, ammonium, soluble phosphorus, organic nitrogen, and sediment-associated phosphorus to the top soil layer. [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L344-L360) passes `hru(j)%water_seep` as `inflpcp` to soil routing, where [`swr_satexcess.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_satexcess.f90#L81-L111) can return further saturation excess to ponded storage or runoff while leaving `wet_wat_d(j)%seep` unchanged. The parsed HRU drainage fraction (`wet_hyd%frac`, [hru_frac](../../../../introduction-1/wetlands/hydrology.wet/hru_frac.md)) is unused in seepage.

When `bsn_cc%gwflow == 1` and `gw_wet_flag == 1`, `gwflow_wetland` computes bed conductivity and cell-level groundwater inflow by Darcy's law:

[gwflow_wetland.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_wetland.f90#L65-L72)

```fortran
            wet_k = hru(hru_id)%wet_hc * 24 / 1000. !mm/hr --> m/day
            wet_area = hru_cells_fract(hru_id,icell) * (wet_wat_d(hru_id)%area_ha * 10000.) !m2

            !compute groundwater inflow to wetland, if water table > wetland stage (Darcy's law)
            gw_inflow = 0.
            if(wt > wet_stage) then !groundwater inflow to wetland

              gw_inflow = wet_area * wet_k * ((wt-wet_stage)/wet_thick(ires)) !m3/day
```

[`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_read.f90#L1164-L1171) initializes the bed thickness `wet_thick` to `0.25` m, and [`wet_read_hyd.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_read_hyd.f90#L73-L97) reads `gwflow.wetland` overrides.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Potential bed seepage $V_{\text{pot}}$ | `hru(j)%wet_hc * 24. * wet_wat_d(j)%area_ha * 10.` | Conductivity branch in `wetland_control` ($\text{m}^3$) |
| Saturated bed conductivity $K_{\text{bed}}$ | `hru(j)%wet_hc` | [k](../../../../introduction-1/wetlands/hydrology.wet/k.md) via `wet_initial` (or `actions` / `mgt_sched` puddling; $\text{mm h}^{-1}$) |
| Wetted surface area $SA$ | `wet_wat_d(j)%area_ha` | Bounded quadratic area for non-paddies, full HRU for `'paddy'` (ha) |
| Net seepage volume $V_{\text{seep}}$ | `wet_wat_d(j)%seep` | Capped potential/gwflow seepage after upward `swst` rejection ($\text{m}^3$) |
| Limited potential seepage $V_{\text{lim}}$ | `wet_wat_d(j)%seep` before the soil check | Potential seepage limited to `wet(j)%flo` ($\text{m}^3$) |
| HRU area $A_{\text{HRU}}$ | `hru(j)%area_ha` | [hru-data.hru](../../../../introduction-1/hydrologic-response-units/hru-data.hru/README.md) via `wsa1 = hru(j)%area_ha * 10.` (ha) |
| Rejected soil depth $D_{\text{rej}}$ | `volex` | Upward saturation-excess depth returned in `wetland_control` (mm) |
| Mass transfer fraction $f_{\text{seep}}$ | `seep_rto` | Ratio `wet_wat_d%seep / (wet_wat_d%seep + wet%flo)` when sum `> 0.01` |
| Standing volume before deduction $V_{\text{before}}$ | `wet_wat_d(j)%seep + wet(j)%flo` | Total wetland storage before seepage subtraction ($\text{m}^3$) |
| Darcy cell exchange $Q$ | `gw_inflow` or `wet_seep` component | Head-driven rate in `gwflow_wetland` when [gwflow](../../../../introduction-1/basin-1/codes.bsn/gwflow.md) `== 1` ($\text{m}^3\,\text{d}^{-1}$) |
| Daily bed conductivity $K_{\text{bed,day}}$ | `wet_k` | `hru(hru_id)%wet_hc * 24 / 1000.` ($\text{m}\,\text{d}^{-1}$) |
| Overlapping cell wetted area $A_{\text{cell}}$ | `wet_area` | `hru_cells_fract * wet_wat_d%area_ha * 10000.` ($\text{m}^2$) |
| Wetland stage & cell head $H_{\text{wet}}, H_{\text{gw}}$ | `wet_stage`, `wt` | HRU elevation + depth (`wet_stage`) and `gwflow` cell head (m) |
| Effective bed thickness $B$ | `wet_thick(ires)` | Default `0.25` m in `gwflow_read` |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (6)</summary>

* **Absorbed water can still be counted as rejected:** in the upward pass, `volex` is not cleared when a layer absorbs it, which lowers `seep` ([`wetland_control.f90#L123-L135`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L123-L135)) (from source reading).
* **Reported seepage can repeat the previous day:** `wet_wat_d(j)%seep` is set only when water is ponded, and the output routine does not clear it ([`wetland_control.f90#L83`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L83), [`wetland_output.f90#L34`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_output.f90#L34)) (from source reading).
* **A bed-thickness override can miss its wetland:** `gwflow.wetland` values are stored by HRU number but read with the wetland data number `ires`, and only the outward branch guards against a nonpositive thickness ([`gwflow_wetland.f90#L37-L42`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_wetland.f90#L37-L42), [`gwflow_wetland.f90#L126-L131`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_wetland.f90#L126-L131)) (from source reading).
* **Groundwater inflow adds solute to both sides:** the same positive mass is booked to the aquifer cell instead of being removed ([`gwflow_wetland.f90#L103-L122`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_wetland.f90#L103-L122)) (from source reading).
* **Heat is removed for more than the exchanged water:** heat flux uses all available groundwater `gwvol_avail`, not `gw_inflow` ([`gwflow_wetland.f90#L92-L99`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_wetland.f90#L92-L99)) (from source reading).
* **The conductivity fallback can read the wrong soil:** when `k` in `hydrology.wet` is zero or less, the reader uses the soil of the HRU whose number equals the record's row number ([`wet_read_hyd.f90#L63`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_read_hyd.f90#L63)) (from source reading).

</details>

### Changes from SWAT 2009

- SWAT 2009 Eq. 8:1.2.10 calculated seepage from bed conductivity and water surface area.
- SWAT+ retains that formula as the uncapped conductivity estimate (Eq. 8:1.2.16), caps loss by ponded storage and a soil acceptance check (Eq. 8:1.2.17), routes accepted seepage into the HRU soil profile with proportional nutrient transfer (Eq. 8:1.2.18), and adds an optional Darcy groundwater-exchange path (Eq. 8:1.2.19).

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §8:1.2.5, Eq. 8:1.2.10, p. 524. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=553)
- Sakaguchi, A., S. Eguchi, T. Kato, M. Kasuya, K. Ono, A. Miyata, and N. Tase. (2014b). Development and evaluation of a paddy module for improving hydrological simulation in SWAT. *Agricultural Water Management*, 137, 116–122. [DOI](https://doi.org/10.1016/j.agwat.2014.01.009)
- Bailey, R. T., K. Bieger, J. G. Arnold, and D. D. Bosch. (2020). A New Physically-Based Spatially-Distributed Groundwater Flow Module for SWAT+. *Hydrology*, 7(4), 75. [DOI](https://doi.org/10.3390/hydrology7040075)
