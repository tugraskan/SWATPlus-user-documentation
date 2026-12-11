# Seepage

Water can move from a reservoir into the material beneath it. The simple seepage model treats that loss as vertical drainage at the effective hydraulic conductivity of the bed. It assumes a unit hydraulic gradient and uses the carried water surface area as a proxy for seepage area.

$$
V_{\text{pot}} = 240 K_{\text{res}} SA \qquad \text{8:1.1.8}
$$

where $V_{\text{pot}}$ is potential seepage volume over one day ($\text{m}^3$), $K_{\text{res}}$ is effective bed hydraulic conductivity ($\text{mm h}^{-1}$), and $SA$ is water surface area ($\text{ha}$). The factor of 240 combines 24 hours per day with 10 cubic metres per millimetre over one hectare.

$$
V_{\text{seep}} = \min(V_{\text{avail}}, V_{\text{pot}}) \qquad \text{8:1.1.9}
$$

where $V_{\text{seep}}$ is actual seepage over one day ($\text{m}^3$), $V_{\text{avail}}$ is water remaining after inflow, any withdrawals, rain, outflow, and evaporation ($\text{m}^3$), and $V_{\text{pot}}$ is potential daily seepage ($\text{m}^3$).

A spatial groundwater model can instead calculate lateral exchange across connected cells. Water moves toward lower hydraulic head. Net exchange is a loss when the reservoir supplies groundwater and a gain when groundwater supplies the reservoir.

### Source Code Implementation

| Process / Equation | Relationship to current SWAT+ code |
| --- | --- |
| 8:1.1.8 Potential bed seepage $V_{\text{pot}}$ | Direct in `res_control` when `bsn_cc%gwflow == 0`, acting on water volume only. |
| 8:1.1.9 Availability cap $V_{\text{seep}}$ | Direct. Positive net seepage is deducted and floored at zero storage after precipitation, outflow, and evaporation. |
| Gridded groundwater exchange (`gwflow == 1`) | Optional cell-level exchange in `gwflow_reservoir` when `gw_res_flag == 1`, returning signed `res_wat_d%seep`. |

[`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L171-L175) evaluates equation 8:1.1.8 when `bsn_cc%gwflow == 0` and otherwise calls `gwflow_reservoir`:

```fortran
        if(bsn_cc%gwflow == 0) then !if gwflow active, seepage calculated via gwflow_reservoir (rtb gwflow)
          res_wat_d(jres)%seep = 240. * res_hyd(jres)%k * res_wat_d(jres)%area_ha
        else
          call gwflow_reservoir(jres)
        endif
```

After precipitation, outflow, and evaporation, [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L194-L199) deducts `seep` and caps positive seepage at remaining storage:

```fortran
        !! subtract seepage from reservoir storage
        res(jres)%flo = res(jres)%flo - res_wat_d(jres)%seep
        if (res(jres)%flo < 0.) then
          res_wat_d(jres)%seep = res_wat_d(jres)%seep + res(jres)%flo
          res(jres)%flo = 0.
        end if
```

When `gwflow == 1` and `gw_res_flag == 1`, [`gwflow_reservoir.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_reservoir.f90#L63-L67) computes Darcy exchange across each connected cell using configured reservoir-cell elevation `elev(k)` rather than reservoir stage (and multiplying by `res_thick` while dividing by `res_thick`, so bed thickness cancels):

```fortran
              !exchange volume (m3/day) using Darcy's Law
              head_diff = gw_resv_info(res_id)%elev(k) - gw_state(cell_id)%head
              res_K = gw_resv_info(res_id)%hydc(k)
              res_thick = gw_resv_info(res_id)%thck(k)
              Q = res_K * (head_diff / res_thick) * (res_thick * conn_length)
```

[`gwflow_reservoir.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_reservoir.f90#L70-L76) skips an outward transfer exceeding current storage and limits inward transfer by cell storage, transfers dissolved mass when enabled ([`gwflow_reservoir.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_reservoir.f90#L103-L205)), and stores signed net exchange in `res_wat_d%seep` ([`gwflow_reservoir.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_reservoir.f90#L210-L217)). Because cell updates occur before `res_control` deducts outflow and evaporation, capping positive seepage at line 197 can leave reservoir and groundwater balances using different volumes.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Potential seepage $V_{\text{pot}}$ | `res_wat_d(jres)%seep` on calculation | `240. * k * area_ha` (1D) or net `gwflow_reservoir` flux (m³) |
| Bed hydraulic conductivity $K_{\text{res}}$ | `res_hyd(jres)%k` | [k](../../../../introduction-1/reservoirs/hydrology.res/k.md) (mm/h) |
| Water surface area $SA$ | `res_wat_d(jres)%area_ha` | Carried surface area from [Surface Area](surface-area.md) using [area_ps](../../../../introduction-1/reservoirs/hydrology.res/area_ps.md) and [area_es](../../../../introduction-1/reservoirs/hydrology.res/area_es.md) (ha) |
| Conversion factor | `240.` | `24 h/d * 10 m³/(mm·ha)` |
| Available storage $V_{\text{avail}}$ | `res(jres)%flo` before seepage | Storage after inflow, withdrawals, precipitation, outflow, and evaporation (m³) |
| Actual seepage $V_{\text{seep}}$ | `res_wat_d(jres)%seep` after cap | Deducted volume floored at zero reservoir storage (m³) |
| Gridded groundwater switch | `bsn_cc%gwflow` | [gwflow](../../../../introduction-1/basin-1/codes.bsn/gwflow.md) (`0` = 1D seepage; `1` = `gwflow_reservoir`) |
| Gridded reservoir cell properties | `gw_resv_info(res_id)%elev`, `%hydc`, `%thck` | [rescell.gw](../../../../introduction-1/gwflow/rescell.gw/README.md) |

### Changes from SWAT 2009

SWAT 2009 used the bed-conductivity loss in equation 8:1.1.7. SWAT+ retains this calculation and offers a groundwater option for head-driven exchange across connected cells. [SWAT 2009 theoretical documentation, §8:1.1.4](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=547)

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*, TR-406, §8:1.1.4, Eq. 8:1.1.7. [SWAT 2009 theory](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=547)
