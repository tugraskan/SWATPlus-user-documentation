# Aquifer-Channel Linkage

Stream reaches interact bidirectionally or unidirectionally with underlying groundwater systems depending on watershed configuration. In standard 1D groundwater mode, shallow aquifers discharge baseflow directly into linked downstream reaches. When spatially explicit 2D groundwater flow is enabled, reaches exchange water across the streambed according to head gradients and also receive canal, tile, and saturation-excess fluxes.

Total daily aquifer water entering a reach is added directly to incoming channel hydrograph volume prior to sediment transport and storage routing:

$$V_{\text{in,tot}} = V_{\text{in}} + V_{\text{aqu}}$$

where $V_{\text{in,tot}}$ is total inflow volume entering reach processing ($\text{m}^3/\text{d}$), $V_{\text{in}}$ is upstream and lateral surface/tile hydrograph volume ($\text{m}^3/\text{d}$), and $V_{\text{aqu}}$ is groundwater discharge supplied from linked aquifers ($\text{m}^3/\text{d}$).

When aquifer water enters an otherwise dry reach or mixes with surface inflows, associated dissolved nutrient concentrations are mixed into the incoming reach water mass before storage routing.

### Source Code Implementation

Channel-aquifer connectivity (`aqu_cha.lin`) is initialized in [`aqu2d_init.f90#L23-L79`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu2d_init.f90#L23-L79); 1D shallow aquifer outflow (`aqu_d(iaq)%flo`, capped only by `aqu_d(iaq)%stor` at [`aqu_1d_control.f90#L113`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu_1d_control.f90#L113)) is computed in [`aqu_1d_control.f90#L110-L120`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu_1d_control.f90#L110-L120) and distributed across linked channels using `aqu_dat(iaq)%bf_max` in [`aqu_1d_control.f90#L282-L304`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu_1d_control.f90#L282-L304). Inside [`sd_channel_control3.f90#L118-L151`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L118-L151), aquifer inflow `aqu_inflo` is added to `ht1` first; if `bsn_cc%gwflow == 1`, SWAT+ additionally calls `gwflow_channel_exch`, `gwflow_canal`, `gwflow_tile`, and `gwflow_satexcess`.

Two implementation caveats exist in [`sd_channel_control3.f90#L126-L496`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L126-L496):
- At [`sd_channel_control3.f90#L126`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L126), `rto = aqu_inflo / ht1%flo` computes the groundwater dilution ratio without checking `ht1%flo > 0.` (only `aqu_inflo > 1.e-6` is guarded).
- At [`sd_channel_control3.f90#L496`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L496), deep percolation recharge outflow assignment (`!ob(icmd)%hd(2)%flo = perc`) is commented out, so channel transmission losses do not feed a downstream recharge hydrograph through that object pointer.

```fortran
      if (sd_ch(ich)%aqu_link > 0) then
        iaq = sd_ch(ich)%aqu_link
        iaq_ch = sd_ch(ich)%aqu_link_ch
        if (aq_ch(iaq)%ch(iaq_ch)%flo_fr > 0.) then
          chsd_d(ich)%aqu_in = (aq_ch(iaq)%ch(iaq_ch)%flo_fr * aq_ch(iaq)%hd%flo) / 86400.
          chsd_d(ich)%aqu_in_mm = (aq_ch(iaq)%ch(iaq_ch)%flo_fr * aq_ch(iaq)%hd%flo) / (10. * ob(icmd)%area_ha)
          !! add aquifer flow to inflow
          aqu_inflo = aq_ch(iaq)%ch(iaq_ch)%flo_fr * aq_ch(iaq)%hd%flo
          rto = aqu_inflo / ht1%flo
          ob(icmd)%tsin(:) = (1. + rto) * ob(icmd)%tsin(:)
          ht1 = ht1 + aq_ch(iaq)%ch(iaq_ch)%flo_fr * aq_ch(iaq)%hd
          !rtb salt
          do isalt=1,cs_db%num_salts
            gw_salt_in = aq_ch(iaq)%ch(iaq_ch)%flo_fr * aq_chcs(iaq)%hd(1)%salt(isalt) !kg
            chsalt_d(ich)%salt(isalt)%gw_in = gw_salt_in !kg
            hcs1%salt(isalt) = hcs1%salt(isalt) + gw_salt_in !kg
          end do
          !rtb cs
          do ics=1,cs_db%num_cs
            gw_cs_in = aq_ch(iaq)%ch(iaq_ch)%flo_fr * aq_chcs(iaq)%hd(1)%cs(ics) !kg
            chcs_d(ich)%cs(ics)%gw_in = gw_cs_in !kg
            hcs1%cs(ics) = hcs1%cs(ics) + gw_cs_in !kg
          end do
          aq_ch(iaq)%ch(iaq_ch)%flo_fr = 0.
        end if
      end if
      
      !if gwflow is active, calulate aquifer interactions (ht1 is updated)
      if(bsn_cc%gwflow.eq.1) then
        call gwflow_channel_exch(ich) !channel <--> groundwater
        call gwflow_canal(ich) !channel --> canal seepage
        call gwflow_tile(ich) !groundwater --> channel
        call gwflow_satexcess(ich) !groundwater --> channel
      end if
```

| Input | How SWAT+ uses it |
| --- | --- |
| [`aqu_cha.lin`](../../../introduction-1/connectivity/aqu_cha.lin.md) | Maps 1D aquifer units to receiving main channels in `aqu2d_init` |
| [`flo_max`](../../../introduction-1/aquifers/aquifer.aqu/flo_max.md) | Reference baseflow rate (`aqu_dat(iaq)%bf_max`, $\text{mm}$) at which all linked channels in `aqu_cha.lin` receive groundwater flow (`contrib_len = aq_ch(iaq)%len_tot * aqu_d(iaq)%flo / aqu_dat(iaq)%bf_max`, [`aqu_1d_control.f90#L282-L304`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu_1d_control.f90#L282-L304)); not an upper cap on daily discharge |
| [`gwflow`](../../../introduction-1/basin-1/codes.bsn/gwflow.md) | Enables 2D groundwater-channel exchange routines when set to `1` |
