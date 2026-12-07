# Precipitation

Precipitation falling directly onto an HRU-embedded pond, wetland, or paddy enters standing water storage immediately at the start of the daily wetland water balance:

$$V_{\text{pcp}} = 10 \, R_{\text{day}} \, A_{\text{hru}}$$

where $V_{\text{pcp}}$ is daily direct precipitation added to standing storage ($\text{m}^3$), $R_{\text{day}}$ is daily precipitation depth ($\text{mm}$), $A_{\text{hru}}$ is full HRU area ($\text{ha}$), and $10$ converts $\text{mm} \cdot \text{ha}$ to $\text{m}^3$.

Because the entire HRU area is treated as the receiving footprint for direct rainfall, standing water depth increases directly by $R_{\text{day}} / 1000$ ($\text{m}$).

### Source Code Implementation

In [`wetland_control.f90#L57-L78`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L57-L78), `wsa1 = hru(j)%area_ha * 10.` is computed once at the start of the subroutine (ignoring `wet_hyd%frac` / `hru_frac` and independent of dynamic `wet_fr`). Lines 75–77 compute `wet_wat_d(j)%precip = w%precip * wsa1`, increment `wet_ob(j)%depth` by `w%precip / 1000.`, and add `wet_wat_d(j)%precip` to `wet(j)%flo`.

```fortran
      !! add precipitation - mm*ha*10.=m3 (used same area for infiltration and soil evap)
      wet_wat_d(j)%precip = w%precip * wsa1 !m3
      wet_ob(j)%depth = wet_ob(j)%depth + w%precip / 1000.  !m  Jaehak 2022
      wet(j)%flo =  wet(j)%flo + wet_wat_d(j)%precip !m3
      
```

| Input | How SWAT+ uses it |
| --- | --- |
| [`hru_frac`](../../../../introduction-1/wetlands/hydrology.wet/hru_frac.md) | Not applied; `wetland_control` uses the full HRU area `wsa1 = 10 * hru%area_ha` |
| [`hyd`](../../../../introduction-1/wetlands/wetland.wet/hyd.md) | Identifies hydrology parameters for the wetland/paddy HRU |
