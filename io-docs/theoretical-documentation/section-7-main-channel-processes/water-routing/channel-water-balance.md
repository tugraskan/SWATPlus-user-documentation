# Channel Water Balance

Water storage in a stream reach and its connected floodplain satisfies daily mass conservation across all inflows, internal exchanges, abstractions, and outflows.

$$\Delta V_{\text{reach}} = V_{\text{in}} + V_{\text{aqu}} + V_{\text{pcp}} + V_{\text{trans}} - V_{\text{wet}} - V_{\text{out}} - V_{\text{tloss}} - V_{\text{evap}}$$

where:
- $\Delta V_{\text{reach}}$ is net change in combined channel and floodplain storage ($\text{m}^3$)
- $V_{\text{in}}$ is upstream, overland, and tile inflow volume ($\text{m}^3$)
- $V_{\text{aqu}}$ is shallow aquifer and groundwater exchange inflow ($\text{m}^3$)
- $V_{\text{pcp}}$ is direct precipitation on the channel water surface ($\text{m}^3$)
- $V_{\text{trans}}$ is water transfer additions ($\text{m}^3$)
- $V_{\text{wet}}$ is overbank water diverted into linked floodplain wetlands ($\text{m}^3$)
- $V_{\text{out}}$ is routed outflow leaving the reach ($\text{m}^3$)
- $V_{\text{tloss}}$ is transmission loss through the channel bed ($\text{m}^3$)
- $V_{\text{evap}}$ is free-surface evaporation loss ($\text{m}^3$)

After routed outflow $V_{\text{out}}$ is removed from available storage, remaining reach water is partitioned between the active main channel (up to bankfull volume $V_{\text{bf}}$) and the floodplain compartment (any volume exceeding $V_{\text{bf}}$). Transmission losses and evaporation are then deducted sequentially from main-channel storage only.

### Source Code Implementation

Channel initial storage is assigned during reach initialization via [`sd_hydsed_init.f90#L214-L245`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L214-L245) (referencing `om_water.ini`). On every simulation day, [`sd_channel_control3.f90#L62-L175`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L62-L175) accumulates `ht1` from `ob(icmd)%hin`, water transfers (`ob(icmd)%trans` if $> 10^{-6}$), 1D aquifer baseflow (`aqu_inflo`), and optional 2D `gwflow` terms (`gwflow_channel_exch`, `gwflow_canal`, `gwflow_tile`, `gwflow_satexcess` when `bsn_cc%gwflow == 1`). Note that at [`sd_channel_control3.f90#L126`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L126), `rto = aqu_inflo / ht1%flo` executes without a zero guard on `ht1%flo` when `aqu_inflo > 1.e-6`.

Next, [`sd_channel_sediment3.f90#L100-L205`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L100-L205) adds direct channel precipitation (`10. * precip * (chl * chw / 10.)`) to `ht1%flo` and `tsin` and diverts overbank water into linked floodplain wetlands (`wet_fill`). Finally, [`ch_rtmusk.f90#L78-L231`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L78-L231) combines incoming water with `ch_stor` and `fp_stor`, routes outflow across substeps, partitions remaining water into `ch_stor` (up to `elev(2)%vol_ch`) and `fp_stor` ([`ch_rtmusk.f90#L172-L186`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L172-L186)), and deducts `trans_loss` and `evap` from `ch_stor`. Note that `ob(icmd)%hd(2)%flo = perc` (recharge outflow) is commented out at [`sd_channel_control3.f90#L496`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L496).

```fortran
          ch_rcurv(jrch)%in1 = ch_rcurv(jrch)%in2
          ch_rcurv(jrch)%out1 = ch_rcurv(jrch)%out2
          
          !! partition channel and flood plain based on bankfull volume
          if (tot_stor(jrch)%flo > ch_rcurv(jrch)%elev(2)%vol_ch) then
            !! fill channel to bank full if below
            rto = (tot_stor(jrch)%flo - ch_rcurv(jrch)%elev(2)%vol_ch) / tot_stor(jrch)%flo
            fp_stor(jrch) = rto * tot_stor(jrch)
            ch_stor(jrch) = (1. - rto) * tot_stor(jrch)
          else
            ch_stor(jrch) = tot_stor(jrch)
            fp_stor(jrch) = hz
          end if
        
          tot_stor(jrch) = ch_stor(jrch) + fp_stor(jrch)
```

| Input | How SWAT+ uses it |
| --- | --- |
| [`cha_ini`](../../../introduction-1/channels/channel-lte.cha/cha_ini.md) | Links each channel to its initial water storage record |
| [`vol`](../../../introduction-1/initialization/om_water.ini/vol.md) | Sets initial reach storage volume via `om_water.ini` |
| [`len`](../../../introduction-1/channels/hyd-sed-lte.cha/len.md) | Reach length $L$ used in storage capacity, precip area, seepage, and evaporation |
| [`wd`](../../../introduction-1/channels/hyd-sed-lte.cha/wd.md) | Top bankfull width used for precip area, seepage, and evaporation area |
| [`rte_cha`](../../../introduction-1/basin-1/codes.bsn/rte_cha.md) | Selects Variable Storage (`0`) or Muskingum (`1`) outflow equation in `ch_rtmusk` |
| [`gwflow`](../../../introduction-1/basin-1/codes.bsn/gwflow.md) | Enables 2D groundwater-channel exchanges when set to `1` |
| [`evrch`](../../../introduction-1/basin-1/parameters.bsn/evap_adj.md) | Scales channel potential evaporation loss |
