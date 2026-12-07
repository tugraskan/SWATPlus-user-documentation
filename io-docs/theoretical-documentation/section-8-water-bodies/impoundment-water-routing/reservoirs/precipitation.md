# Precipitation

Direct rainfall onto a reservoir's water surface adds fresh water volume in proportion to the daily precipitation depth and the current water surface area:

$$V_{\text{pcp}} = 10 \, R_{\text{day}} \, SA$$

where $V_{\text{pcp}}$ is daily direct precipitation added to the reservoir ($\text{m}^3$), $R_{\text{day}}$ is daily precipitation depth ($\text{mm}$), $SA$ is reservoir surface area at the start of the water-balance step ($\text{ha}$), and $10$ converts $\text{mm} \cdot \text{ha}$ to $\text{m}^3$.

### Source Code Implementation

When elevation lapse adjustment is enabled (`bsn_cc%lapse == 1`), [`res_control.f90#L49-L51`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L49-L51) calls `cli_lapse` (which only populates `ob%plaps` and `ob%tlaps`) without adding those offsets to `w`, so reservoirs ignore elevation lapse rates at `43ce5456`. In [`res_control.f90#L169-L178`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L169-L178), line 170 computes `res_wat_d(jres)%precip = 10. * wst(iwst)%weat%precip * res_wat_d(jres)%area_ha` using the beginning-of-day surface area, and line 178 adds it directly to `res(jres)%flo` prior to sequential deductions for outflow, evaporation, and seepage.

```fortran
        res_wat_d(jres)%evap = 10. * res_hyd(jres)%evrsv * wst(iwst)%weat%pet * res_wat_d(jres)%area_ha
        res_wat_d(jres)%precip = 10. * wst(iwst)%weat%precip * res_wat_d(jres)%area_ha
        if(bsn_cc%gwflow == 0) then !if gwflow active, seepage calculated via gwflow_reservoir (rtb gwflow)
          res_wat_d(jres)%seep = 240. * res_hyd(jres)%k * res_wat_d(jres)%area_ha
        else
          call gwflow_reservoir(jres)
        endif

        !! add precip to reservoir storage
        res(jres)%flo = res(jres)%flo + res_wat_d(jres)%precip

```

| Input | How SWAT+ uses it |
| --- | --- |
| [`area_ps`](../../../../introduction-1/reservoirs/hydrology.res/area_ps.md) | Shapes the area-volume curve determining daily reservoir surface area $SA$ |
| [`area_es`](../../../../introduction-1/reservoirs/hydrology.res/area_es.md) | Anchors the upper end of the area-volume curve determining $SA$ |
| [`vol_ps`](../../../../introduction-1/reservoirs/hydrology.res/vol_ps.md) | Principal volume scaling `br1`/`br2` for surface area $SA$ |
| [`vol_es-1`](../../../../introduction-1/reservoirs/hydrology.res/vol_es-1.md) | Emergency volume scaling `br1`/`br2` for surface area $SA$ |
| [`lapse`](../../../../introduction-1/basin-1/codes.bsn/lapse.md) | Ignored for reservoirs: `cli_lapse` runs in `res_control`, but `ob%plaps`/`ob%tlaps` are never applied to `w` |
