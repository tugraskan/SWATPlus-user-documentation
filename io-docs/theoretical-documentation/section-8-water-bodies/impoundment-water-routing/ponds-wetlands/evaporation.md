# Evaporation

Standing water in ponds, wetlands, and paddies evaporates prior to soil-profile evaporation, modulated by vegetative canopy shading (Sakaguchi et al., 2014b). When standing water is present and cumulative leaf area index $\text{LAI} \le 4.0$, potential ponded evaporation $E_{\text{wet,max}}$ decreases linearly with canopy cover:

$$E_{\text{wet,max}} = \begin{cases} \eta_{\text{wet}} \left(1 - \dfrac{\text{LAI}}{4}\right) E_0, & \text{LAI} \le 4.0 \\[6pt] 0, & \text{LAI} > 4.0 \end{cases}$$

where $E_{\text{wet,max}}$ is canopy-attenuated maximum evaporation depth from standing water ($\text{mm/d}$), $\eta_{\text{wet}}$ is the wetland evaporation coefficient, $\text{LAI}$ is total HRU leaf area index ($\text{m}^2/\text{m}^2$), and $E_0$ is daily potential evapotranspiration ($\text{mm/d}$).

After snow sublimation is satisfied, remaining evaporative demand `esleft` is withdrawn from standing water depth $V_{\text{wet}} / (10 \, A_{\text{hru}})$ first; only if standing water is exhausted does remaining `esleft` extract water from soil layers.

### Source Code Implementation

Unlike reservoirs (which evaporate inside `res_control`), wetland and paddy evaporation is computed in [`et_act.f90#L139-L200`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L139-L200) **before** `wetland_control` runs ([`hru_control.f90#L307`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L307) vs. [`#L338`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L338)), removing water from beginning-of-day `wet(j)%flo` alongside HRU canopy `pcom(j)%lai_sum` and soil evaporation demand `esleft`. Note that [`et_act.f90#L142-L143`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L142-L143) indexes `wet_hyd(ihyd)` using `ihyd = wet_dat(ires)%hyd` (a database pointer rather than HRU index `j`; logged in `MODEL_ISSUES.md`). Water removed from `wet(j)%flo` is recorded in both `wet_wat_d(j)%evap` ($\text{m}^3$) and `hru(j)%water_evap` ($\text{mm}$).

```fortran
        if (wet(j)%flo > 0.) then !wetlands water evaporation reduced by canopy Jaehak 2022
        
          if (pcom(j)%lai_sum <= 4.0) then 
            ihyd = wet_dat(ires)%hyd
            es_max = wet_hyd(ihyd)%evrsv * (1.-pcom(j)%lai_sum / 4.) * pet !adapted from Sakaguchi et al. 2014
          else
            es_max = 0.
          endif

```

```fortran
        !! compute evaporation from the standing water in wetlands/paddies Jaehak 2026
        wet_wat_d(j)%evap = 0.
        if (wet(j)%flo > 0.) then
          wetvol_mm = wet(j)%flo / (10. *  hru(j)%area_ha)    !mm=m3/(10.*ha)
          !! take all soil evap from wetland storage before taking from soil
          if (wetvol_mm >= esleft) then
            wetvol_mm = wetvol_mm - esleft
            wet_wat_d(j)%evap = esleft * (10. *  hru(j)%area_ha) !m3
            esleft = 0.
          else
            esleft = esleft - wetvol_mm
            wet_wat_d(j)%evap = wetvol_mm * (10. *  hru(j)%area_ha)
            wetvol_mm = 0.
          endif
          wet(j)%flo = 10. * wetvol_mm * hru(j)%area_ha
          hru(j)%water_evap = wet_wat_d(j)%evap / (10. * hru(j)%area_ha)  !mm=m3/(10*ha)

        endif
```

| Input | How SWAT+ uses it |
| --- | --- |
| [`evap`](../../../../introduction-1/wetlands/hydrology.wet/evap.md) | Wetland evaporation coefficient `evrsv` scaling $(1 - \text{LAI}/4) \, E_0$ in `et_act` |
| [`hyd`](../../../../introduction-1/wetlands/wetland.wet/hyd.md) | Supplies `ihyd` in `et_act` line 142 (`wet_dat(ires)%hyd`) |
