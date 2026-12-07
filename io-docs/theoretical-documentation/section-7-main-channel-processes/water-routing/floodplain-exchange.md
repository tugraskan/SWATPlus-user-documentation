# Floodplain Exchange

During high-flow events exceeding bankfull capacity, water spills over the main channel banks onto the adjacent floodplain. SWAT+ represents floodplain hydrology through two coupled mechanisms: (1) event-scale overbank partitioning and filling of hydrologically linked floodplain wetlands, and (2) temporary detention of post-routing storage volume above bankfull capacity on the floodplain compartment.

The overbank fraction $f_{\text{ob}}$ of daily inflow is modeled with a bounded Hill-type function of peak discharge relative to effective bankfull capacity:

$$f_{\text{ob}} = \min\left(1, \; \max\left(0, \; \frac{0.8 \, q_{\text{pk}}^3}{q_{\text{pk}}^3 + Q_{\text{bf}}^3}\right)\right)$$

where $f_{\text{ob}}$ is the fraction of reach inflow spilling overbank (dimensionless), $q_{\text{pk}}$ is daily peak discharge ($\text{m}^3/\text{s}$), and $Q_{\text{bf}}$ is effective bankfull discharge ($\text{m}^3/\text{s}$), equal to the bankfull rating-curve discharge scaled by the user bankfull multiplier.

When $f_{\text{ob}} > 0.05$, the overbank water volume $V_{\text{ob}} = f_{\text{ob}} \, V_{\text{in}}$ is available to deposit fine sediment across the floodplain and fill connected floodplain wetlands up to their available emergency storage capacity ($V_{\text{evol}} - V_{\text{wet}}$). Any water and associated sediment/nutrients transferred into a wetland are deducted from the reach inflow before downstream routing.

Separately, after reach outflow routing is completed, any remaining water volume exceeding main-channel bankfull storage $V_{\text{ch,bf}}$ is held in floodplain storage $V_{\text{fp}}$, which is carried forward into the next day's combined reach storage.

### Source Code Implementation

Overbank partitioning and wetland filling take place in [`sd_channel_sediment3.f90#L109-L205`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L109-L205), while post-routing channel/floodplain storage splitting happens in [`ch_rtmusk.f90#L172-L186`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L172-L186). Channel-to-wetland HRU connectivity is mapped from `chan_surf.lin` by [`sd_channel_surf_link.f90#L17-L70`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_surf_link.f90#L17-L70) and [`overbank_read.f90#L1-L76`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/overbank_read.f90#L1-L76).

Key implementation details in [`sd_channel_sediment3.f90#L111-L205`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L111-L205):
- **Active Hill equation:** Lines 131–138 overwrite the linear excess-discharge `fr_ob` calculation on lines 111–122 with the cubic Hill equation using `bf_flow = sd_ch(ich)%bankfull_flo * ch_rcurv(ich)%elev(2)%flo_rate`.
- **Overwritten `fp_inun_days`:** While line 77's old override of `fp_inun_days` is commented out, line 151 still **overwrites** `trap_eff` (from line 141) with `1. - exp(-fp_m2 / flovol_ob)` using `fp_m2 = 5. * chw * chl * 1000.`, so `fp_inun_days` has no effect on floodplain trapping.
- **Wetland filling:** Lines 182–205 loop over `sd_ch(ich)%fp%hru_tot`, filling each wetland up to `wet_ob(iihru)%evol - wet(iihru)%flo` and transferring proportional sediment and nutrients out of `ht1` and `tsin`.

```fortran
        do ihru = 1, sd_ch(ich)%fp%hru_tot
          iihru = sd_ch(ich)%fp%hru(ihru)
          ires= hru(iihru)%dbs%surf_stor
          !! fill wetland storage to emergency volume
          wet_fill = wet_ob(iihru)%evol - wet(iihru)%flo
          !! calculate overbank volume left to fill wetland
          flovol_ob = flovol_ob - wet_fill
          if (flovol_ob < 0.) then
            wet_fill = wet_fill + flovol_ob
            flovol_ob = 0.
          end if
          if (ires > 0 .and. wet_fill > 0.) then
            rto = wet_fill / ht1%flo
            rto = Min (1., rto)
            if (rto > 1.e-6) then
              wet(iihru) = wet(iihru) + rto * ht1
              wet_in_d(iihru) = wet_in_d(iihru) + rto * ht1
              hru(iihru)%wet_obank_in = (rto * ht1%flo) / (10. * hru(iihru)%area_ha)
              rto1 = 1. - rto
              ob(icmd)%tsin(:) = rto1 * ob(icmd)%tsin(:)
              ht1 = rto1 * ht1
            end if
          end if
        end do
```

| Input | How SWAT+ uses it |
| --- | --- |
| [`bankfull_flo`](../../../introduction-1/channels/hyd-sed-lte.cha/bankfull_flo.md) | Multiplies bankfull rating-curve discharge to define $Q_{\text{bf}}$ in `fr_ob` |
| [`fps`](../../../introduction-1/channels/hyd-sed-lte.cha/fps.md) | Floodplain cross-sectional side slope used for `p`, `a`, and `top_wid` at above-bankfull rating-curve stages |
| [`fpn`](../../../introduction-1/channels/hyd-sed-lte.cha/fpn.md) | Floodplain Manning's roughness used at above-bankfull rating-curve stages |
| [`wd`](../../../introduction-1/channels/hyd-sed-lte.cha/wd.md) | Sets `5*chw` floodplain width in `fp_m2` and bankfull channel storage volume |
| [`len`](../../../introduction-1/channels/hyd-sed-lte.cha/len.md) | Sets floodplain area `fp_m2` and reach storage capacities |
| [`fp_inun_days`](../../../introduction-1/channels/sed_nut.cha/fp_inun_days.md) | Ignored at runtime: line 141 `trap_eff` is overwritten on line 151 |
| [`chan_surf.lin`](../../../introduction-1/connectivity/chan_surf.lin.md) | Links reaches to receiving floodplain wetland HRUs |
| [`dp_es`](../../../introduction-1/wetlands/hydrology.wet/dp_es.md) | Defines wetland emergency volume ceiling `evol` for overbank filling |
