# Seepage

Water ponded in a wetland, pond, or rice paddy infiltrates vertically into the underlying soil profile (when 1D hydrology is active) or exchanges with the regional groundwater table (when 2D groundwater modeling is enabled).

In 1D infiltration mode, potential daily seepage $V_{\text{seep,pot}}$ is governed by the effective hydraulic conductivity of the wetland bed $K_{\text{wet}}$ and the active wetted area $SA$, bounded by available standing storage:

$$V_{\text{seep,pot}} = \min\left(V_{\text{wet}}, \; 240 \, K_{\text{wet}} \, SA\right)$$

where $V_{\text{seep,pot}}$ is potential daily seepage volume ($\text{m}^3/\text{d}$), $V_{\text{wet}}$ is standing water storage after precipitation and irrigation ($\text{m}^3$), $K_{\text{wet}}$ is bed hydraulic conductivity ($\text{mm/hr}$), $SA$ is active wetted surface area ($\text{ha}$), and $240 = 24\text{ hr/d} \times 10\text{ m}^3/(\text{mm} \cdot \text{ha})$.

Because standing water infiltrates directly into the underlying soil layers rather than disappearing from the watershed, SWAT+ routes $V_{\text{seep,pot}}$ sequentially downward through soil layers $1 \dots N_{\text{ly}}$, capping each layer at saturation ($0.999 \, UL_l$) and each layer's percolation rate ($24 \, K_l$), then pushing any remaining excess volume `volex` upward back to standing water:

$$V_{\text{seep}} = \max\left(0, \; V_{\text{seep,pot}} - 10 \, A_{\text{hru}} \, V_{\text{ex}}\right)$$

where $V_{\text{seep}}$ is net daily infiltration volume entering the soil ($\text{m}^3/\text{d}$), $A_{\text{hru}}$ is HRU area ($\text{ha}$), and $V_{\text{ex}}$ is rejected excess depth ($\text{mm}$). Dissolved nitrate and phosphorus infiltrate proportionally with `seep / (seep + flo)`.

### Source Code Implementation

Seepage and soil-saturation limiting are implemented in [`wetland_control.f90#L99-L152`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L99-L152). For non-paddy wetlands, `wet_wat_d(j)%area_ha` equals `hru(j)%area_ha * wet_fr`; for `'paddy'` HRUs, `area_ha` stays `hru(j)%area_ha`. When `bsn_cc%gwflow == 1`, [`wetland_control.f90#L100-L101`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L100-L101) calls `gwflow_wetland(j)` instead. Net infiltrated depth `hru(j)%water_seep = wet_wat_d(j)%seep / wsa1` is later passed into soil infiltration (`inflpcp`) in [`hru_control.f90#L347`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L347).

```fortran
        !calculate seepage and groundwater interactions
        if(bsn_cc%gwflow == 1) then !rtb gwflow
          call gwflow_wetland(j)
        else !original seepage calculations
          !! infiltration of the standing water to the topsoil layer. 
          !! Any excess infiltration volume estimated here is reverted (back to waterbody) in swr_satexcess.
          wet_wat_d(j)%seep = min(wet(j)%flo, hru(j)%wet_hc * 24. * wet_wat_d(j)%area_ha * 10.) !m3   
        end if !check for gwflow
```

```fortran
          !update seepage volume
          wet_wat_d(j)%seep = max(0., wet_wat_d(j)%seep - volex * wsa1) !m3
        endif               
                
        wet(j)%flo = wet(j)%flo - wet_wat_d(j)%seep
        !wet_wat_d(j)%area_ha = hru(j)%area_ha 
        hru(j)%water_seep = wet_wat_d(j)%seep / wsa1   !mm=m3/(10*ha)
      
```

| Input | How SWAT+ uses it |
| --- | --- |
| [`k`](../../../../introduction-1/wetlands/hydrology.wet/k.md) | Wetland/paddy bed conductivity $K_{\text{wet}}$ ($\text{mm/hr}$) copied to `hru(j)%wet_hc` |
| [`gwflow`](../../../../introduction-1/basin-1/codes.bsn/gwflow.md) | Switches between soil-limited vertical seepage (`0`) and 2D `gwflow_wetland` (`1`) |
| [`hru_frac`](../../../../introduction-1/wetlands/hydrology.wet/hru_frac.md) | Unused; seepage uses `wet_wat_d%area_ha` and normalizes `water_seep` by full `hru%area_ha` |
