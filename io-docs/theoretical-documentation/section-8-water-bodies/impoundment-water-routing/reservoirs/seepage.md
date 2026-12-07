# Seepage

Water percolates vertically through the bottom sediments of a reservoir in proportion to effective bed hydraulic conductivity $K_{\text{res}}$ and wetted surface area $SA$, or exchanges bidirectionally when spatially explicit 2D groundwater modeling is enabled:

$$V_{\text{seep}} = \min\left(V_{\text{avail}}, \; 240 \, K_{\text{res}} \, SA\right)$$

where:
- $V_{\text{seep}}$ is daily reservoir seepage loss ($\text{m}^3$)
- $V_{\text{avail}}$ is storage remaining after inflow, precipitation, outflow, and evaporation ($\text{m}^3$)
- $K_{\text{res}}$ is effective hydraulic conductivity of the reservoir bottom ($\text{mm/hr}$)
- $SA$ is reservoir surface area ($\text{ha}$)
- $240 = 24\text{ hr/d} \times 10\text{ m}^3/(\text{mm} \cdot \text{ha})$

### Source Code Implementation

In [`res_control.f90#L171-L199`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L171-L199), line 172 computes `240. * res_hyd(jres)%k * res_wat_d(jres)%area_ha` whenever `bsn_cc%gwflow == 0` (otherwise calling `gwflow_reservoir(jres)`). Seepage is deducted last from `res(jres)%flo` on lines 194–199, ensuring outflow and evaporation take priority and capping `res_wat_d(jres)%seep` so storage never becomes negative.

```fortran
        if(bsn_cc%gwflow == 0) then !if gwflow active, seepage calculated via gwflow_reservoir (rtb gwflow)
          res_wat_d(jres)%seep = 240. * res_hyd(jres)%k * res_wat_d(jres)%area_ha
        else
          call gwflow_reservoir(jres)
        endif
```

```fortran
        !! subtract seepage from reservoir storage
        res(jres)%flo = res(jres)%flo - res_wat_d(jres)%seep
        if (res(jres)%flo < 0.) then
          res_wat_d(jres)%seep = res_wat_d(jres)%seep + res(jres)%flo
          res(jres)%flo = 0.
        end if
```

| Input | How SWAT+ uses it |
| --- | --- |
| [`k`](../../../../introduction-1/reservoirs/hydrology.res/k.md) | Effective bed hydraulic conductivity $K_{\text{res}}$ ($\text{mm/hr}$) |
| [`gwflow`](../../../../introduction-1/basin-1/codes.bsn/gwflow.md) | Selects 1D conductivity seepage (`0`) or 2D `gwflow_reservoir` (`1`) |
| [`area_ps`](../../../../introduction-1/reservoirs/hydrology.res/area_ps.md) | Shapes the area-volume curve supplying $SA$ for seepage |
| [`area_es`](../../../../introduction-1/reservoirs/hydrology.res/area_es.md) | Shapes the area-volume curve supplying $SA$ for seepage |
