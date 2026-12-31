# Seepage

Water can move from a reservoir into the material beneath it. The simple seepage model treats that loss as vertical drainage at the effective hydraulic conductivity of the bed. It assumes a unit hydraulic gradient and uses the carried water surface area as a proxy for seepage area.

$$
V_{\text{seep}} = 240 K_{\text{res}} SA \qquad \text{8:1.1.7}
$$

where:

- $V_{\text{seep}}$ is seepage volume over one day ($\text{m}^3$).
- $K_{\text{res}}$ is effective bed hydraulic conductivity ($\text{mm h}^{-1}$).
- $SA$ is water surface area ($\text{ha}$).
- $240$ combines 24 hours per day with 10 cubic meters per millimeter over one hectare.

Seepage cannot exceed the water left after outflow and evaporation.

A spatial groundwater model can instead calculate lateral exchange across connected cells. Water moves toward lower hydraulic head. Net exchange is a loss when the reservoir supplies groundwater and a gain when groundwater supplies the reservoir.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Bed seepage | 8:1.1.7 | Direct in `res_control` when `bsn_cc%gwflow == 0`, acting on water volume only; the loss is then limited to the storage remaining after precipitation, outflow, and evaporation |
| Gridded groundwater exchange | — | Optional cell-level exchange in `gwflow_reservoir` when `gwflow == 1` and `gw_res_flag == 1`, returning signed `res_wat_d%seep`; see known implementation issues below |

Equation 8:1.1.7 is evaluated when [`bsn_cc%gwflow`](../../../../introduction-1/basin-1/codes.bsn/gwflow.md) `== 0`; otherwise `gwflow_reservoir` is called and the [k](../../../../introduction-1/reservoirs/hydrology.res/k.md) value in hydrology.res is not used:

[res_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L171-L175)

```fortran
        if(bsn_cc%gwflow == 0) then !if gwflow active, seepage calculated via gwflow_reservoir (rtb gwflow)
          res_wat_d(jres)%seep = 240. * res_hyd(jres)%k * res_wat_d(jres)%area_ha
        else
          call gwflow_reservoir(jres)
        endif
```

After precipitation, outflow, and evaporation, `seep` is deducted and positive seepage is capped at remaining storage:

[res_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L195-L199)

```fortran
        res(jres)%flo = res(jres)%flo - res_wat_d(jres)%seep
        if (res(jres)%flo < 0.) then
          res_wat_d(jres)%seep = res_wat_d(jres)%seep + res(jres)%flo
          res(jres)%flo = 0.
        end if
```

When `gwflow == 1` and `gw_res_flag == 1`, Darcy exchange is computed across each connected cell (configured in [`rescell.gw`](../../../../introduction-1/gwflow/rescell.gw/README.md)):

[gwflow_reservoir.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_reservoir.f90#L64-L67)

```fortran
              head_diff = gw_resv_info(res_id)%elev(k) - gw_state(cell_id)%head
              res_K = gw_resv_info(res_id)%hydc(k)
              res_thick = gw_resv_info(res_id)%thck(k)
              Q = res_K * (head_diff / res_thick) * (res_thick * conn_length)
```

[`gwflow_reservoir.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_reservoir.f90#L70-L81) skips an outward transfer exceeding current storage and limits inward transfer by cell storage, transfers dissolved mass when enabled ([`gwflow_reservoir.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_reservoir.f90#L103-L205)), and stores signed net exchange in `res_wat_d%seep` ([`gwflow_reservoir.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_reservoir.f90#L215)).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Seepage volume $V_{\text{seep}}$ | `res_wat_d(jres)%seep` | `240. * k * area_ha` (1D) or net `gwflow_reservoir` flux, with a loss limited to available storage (m³) |
| Bed hydraulic conductivity $K_{\text{res}}$ | `res_hyd(jres)%k` | [k](../../../../introduction-1/reservoirs/hydrology.res/k.md) (mm/h) |
| Water surface area $SA$ | `res_wat_d(jres)%area_ha` | Carried surface area from [Surface Area](surface-area.md) (ha) |
| Conversion factor | `240.` | `24 h/d * 10 m³/(mm·ha)` |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (2)</summary>

* **Reservoir water level does not affect groundwater exchange:** `res_stage` is read, but the reservoir head is set to the cell's ground elevation ([`gwflow_read.f90#L1146-L1155`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_read.f90#L1146-L1155)). Bed thickness also cancels out of the flux ([`gwflow_reservoir.f90#L64-L67`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_reservoir.f90#L64-L67)) (from source reading).
* **Reservoir and groundwater can record different seepage volumes:** groundwater cells are updated before outflow and evaporation are removed ([`gwflow_reservoir.f90#L70-L86`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_reservoir.f90#L70-L86)). When the reservoir runs low, its seepage is then reduced but the groundwater amount is not ([`res_control.f90#L195-L199`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L195-L199)) (from source reading).

</details>

### Changes from SWAT 2009

- Equation 8:1.1.7 is retained, and SWAT+ limits the loss to the water remaining in storage.
- SWAT+ adds a spatial groundwater option for head-driven exchange across connected cells.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §8:1.1.4, Eq. 8:1.1.7, p. 517. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=546)
