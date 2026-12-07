# Inflow

Wetlands, ponds, and paddies accumulate water from up to five pathways before infiltration, outflow, and evaporation are resolved: (1) surface runoff from upslope landscape units or HRUs, (2) tile drainage routed onto the HRU, (3) direct precipitation onto the HRU area, (4) scheduled or automatic paddy irrigation water, and (5) overbank floodwater diverted from an adjacent main channel:

$$V_{\text{in,tot}} = V_{\text{surf,up}} + V_{\text{tile,up}} + V_{\text{pcp}} + V_{\text{irr}} + V_{\text{ob,ch}}$$

where:
- $V_{\text{in,tot}}$ is total daily water added to standing wetland/paddy storage ($\text{m}^3/\text{d}$)
- $V_{\text{surf,up}}$ is incoming upland surface run-on ($\text{m}^3/\text{d}$)
- $V_{\text{tile,up}}$ is incoming tile drainage inflow ($\text{m}^3/\text{d}$)
- $V_{\text{pcp}}$ is direct precipitation on the impoundment ($\text{m}^3/\text{d}$)
- $V_{\text{irr}}$ is irrigation water applied to paddy/wetland standing water ($\text{m}^3/\text{d}$)
- $V_{\text{ob,ch}}$ is channel overbank water transferred into linked floodplain wetlands ($\text{m}^3/\text{d}$)

### Source Code Implementation

Upland inflows and local irrigation are combined across [`hru_control.f90#L272-L338`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L272-L338) and [`wetland_control.f90#L74-L81`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L74-L81). Before `wetland_control` executes, `hru_control` adds incoming surface and tile run-on into `wet(j)`, and [`wet_irrp.f90#L1-L112`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L1-L112) computes paddy irrigation demand `irrig(j)%applied` (note that [`wet_irrp.f90#L107-L108`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L107-L108) comments out `irrig(j)%eff` while [`time_control.f90#L236-L239`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_control.f90#L236-L239) resets `irrig(:)%eff = 0.` daily, leaving `irrig(j)%applied = 0.` at `43ce5456`, tracked in `MODEL_ISSUES.md`). Inside [`wetland_control.f90#L74-L81`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L74-L81), precipitation and `irrig(j)%applied` are converted from $\text{mm}$ to $\text{m}^3$ using `wsa1 = hru(j)%area_ha * 10.` (`hru_frac` is not used), along with nitrate mass in irrigation water. Separately, when an upstream or adjacent reach spills overbank, [`sd_channel_sediment3.f90#L182-L205`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L182-L205) transfers water up to `wet_ob(iihru)%evol - wet(iihru)%flo` directly into `wet(iihru)`.

```fortran
      !! add precipitation - mm*ha*10.=m3 (used same area for infiltration and soil evap)
      wet_wat_d(j)%precip = w%precip * wsa1 !m3
      wet_ob(j)%depth = wet_ob(j)%depth + w%precip / 1000.  !m  Jaehak 2022
      wet(j)%flo =  wet(j)%flo + wet_wat_d(j)%precip !m3
      
      !! add irrigation water to the paddy/wetland storage 
      wet(j)%flo =  wet(j)%flo + irrig(j)%applied * wsa1 !m3
      wet(j)%no3 = wet(j)%no3 + irrig(j)%no3 * irrig(j)%applied * wsa1 * 0.001 !kg
```

| Input | How SWAT+ uses it |
| --- | --- |
| [`init`](../../../../introduction-1/wetlands/wetland.wet/init.md) | Assigns initial water volume from `om_water.ini` scaled by principal volume `pvol` |
| [`vol`](../../../../introduction-1/initialization/om_water.ini/vol.md) | Initial standing water fraction in `om_water.ini` converted to $\text{m}^3$ via `res_convert_mass` |
| [`chan_surf.lin`](../../../../introduction-1/connectivity/chan_surf.lin.md) | Links main channels to receiving floodplain wetland HRUs for overbank inflows |
| [`hru_frac`](../../../../introduction-1/wetlands/hydrology.wet/hru_frac.md) | Ignored when converting inflows, precipitation, and irrigation across `wsa1 = 10 * hru_ha` |
