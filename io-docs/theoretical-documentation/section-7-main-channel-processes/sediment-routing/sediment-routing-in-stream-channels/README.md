# Sediment Routing in Stream Channels

Sediment routing in a stream reach tracks suspended sediment entering from upstream reaches, hillslopes, and channel erosion against losses to floodplain deposition, wetland filling, in-channel deposition, and transmission seepage:

$$\Delta M_{\text{sed}} = M_{\text{sed,in}} - M_{\text{sed,fp}} - M_{\text{sed,wet}} + M_{\text{sed,bank}} - M_{\text{sed,dep}} - M_{\text{sed,out}} - M_{\text{sed,tloss}}$$

where:
- $\Delta M_{\text{sed}}$ is net change in reach suspended sediment storage ($\text{t}$)
- $M_{\text{sed,in}}$ is incoming sediment from upstream channels and lateral inflows ($\text{t}$)
- $M_{\text{sed,fp}}$ is sediment deposited on the floodplain during overbank events ($\text{t}$)
- $M_{\text{sed,wet}}$ is sediment diverted into connected floodplain wetlands ($\text{t}$)
- $M_{\text{sed,bank}}$ is cohesive bank erosion added to the stream ($\text{t}$)
- $M_{\text{sed,dep}}$ is eroded bank sediment redeposited within the channel ($\text{t}$)
- $M_{\text{sed,out}}$ is sediment transported out of the reach in routed outflow ($\text{t}$)
- $M_{\text{sed,tloss}}$ is sediment lost proportionally with channel transmission seepage ($\text{t}$)

Once net sediment load enters water routing, suspended sediment is treated as well-mixed within total available reach water $V_{\text{tot}}$, so both outflow and transmission losses remove sediment in proportion to the fractional water volumes leaving main-channel storage:

$$M_{\text{sed,out}} = M_{\text{sed,tot}} \, \frac{V_{\text{out}}}{V_{\text{tot}}}$$

where $M_{\text{sed,out}}$ is routed sediment outflow ($\text{t}$), $M_{\text{sed,tot}}$ is total available suspended sediment in reach water ($\text{t}$), $V_{\text{out}}$ is routed water outflow ($\text{m}^3$), and $V_{\text{tot}}$ is total available reach water ($\text{m}^3$).

### Source Code Implementation

All sediment source/sink terms prior to storage routing are computed in [`sd_channel_sediment3.f90#L63-L305`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L63-L305), after which [`ch_rtmusk.f90#L164-L214`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L164-L214) mixes remaining `ht1%sed` with `ch_stor%sed` and `fp_stor%sed` and partitions `ht2%sed` and transmission-loss `tloss%sed` proportionally to water volume ratios (`outflo / tot_stor%flo` and `trans_loss / ch_stor%flo`).

```fortran
      rto = bank_ero%flo / ht1%flo
      ob(icmd)%tsin(:) = (1. - rto) * ob(icmd)%tsin(:)
      ht1 = ht1 + bank_ero

      !! calculate channel deposition based on fall velocity - SWRRB book
      !! assume particle size = 0.03 mm -- median silt size
      !vel_fall = 411. * sd_ch(ich)%part_size ** 2     ! m/h
      !dep_fall = vel_fall * rcurv%ttime
      !! assume bankfull flow depth
      !if (dep_fall < sd_ch(ich)%chd) then
      !  del_rto = 1. - .5 * dep_fall / sd_ch(ich)%chd
      !else
      !  del_rto = .5 * sd_ch(ich)%chd / dep_fall
      !end if
      !ch_dep%sed = (1. - del_rto) * ht1%sed
      !ch_dep%orgn = sd_ch(ich)%n_dep_enr * (1. - del_rto) * ht1%orgn
      !ch_dep%sedp = sd_ch(ich)%p_dep_enr * (1. - del_rto) * ht1%sedp
      !rto = ch_dep%flo / ht1%flo
      !ob(icmd)%tsin(:) = (1. - rto) * ob(icmd)%tsin(:)
      !ht1 = ht1 - ch_dep
      
      !! calculate channel deposition as the bedload fraction of bank erosion 
      ch_dep%sed = sd_ch(ich)%wash_bed_fr * bank_ero%sed
      ch_dep%orgn = sd_ch(ich)%n_dep_enr * sd_ch(ich)%wash_bed_fr * bank_ero%orgn
      ch_dep%sedp = sd_ch(ich)%p_dep_enr * sd_ch(ich)%wash_bed_fr * bank_ero%sedp
      ht1 = ht1 - ch_dep
      
```

| Input | How SWAT+ uses it |
| --- | --- |
| [`cha_sed`](../../../../introduction-1/channels/channel-lte.cha/cha_sed.md) | Read into `sd_dat%sedc` at [`sd_channel_read.f90#L222`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_read.f90#L222) but unused; `sed_nut.cha` is matched via `cha_hyd` (`sd_dat%hydc`) at [`#L283-L289`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_read.f90#L283-L289) |
| [`d50`](../../../../introduction-1/channels/hyd-sed-lte.cha/d50.md) | Median bed particle size ($\text{mm}$) for bed critical velocity $v_{\text{cr,bed}}$ |
| [`clay`](../../../../introduction-1/channels/hyd-sed-lte.cha/clay.md) | Bank clay content ($\%$) controlling bank cohesion critical velocity |
| [`dry_bd`](../../../../introduction-1/channels/hyd-sed-lte.cha/dry_bd.md) | Bulk density ($\text{t/m}^3$) converting bank and bed erosion volumes to mass |
| [`erod_fact`](../../../../introduction-1/channels/hyd-sed-lte.cha/erod_fact.md) | **Overwritten** to `w_yr = 0.02` on line 226 of `sd_channel_sediment3` |
| [`cov_fact`](../../../../introduction-1/channels/hyd-sed-lte.cha/cov_fact.md) | **Overwritten** to `cov = 1.0` on line 213 of `sd_channel_sediment3` |
| [`eq_slp`](../../../../introduction-1/channels/hyd-sed-lte.cha/eq_slp.md) | Unused (`vcr_coef` assignment on line 210 is commented out) |
| [`pk_rto`](../../../../introduction-1/channels/sed_nut.cha/pk_rto.md) | Scales daily peak discharge $q_{\text{pk}}$ driving overbank flow and bank/bed shear |
| [`fp_inun_days`](../../../../introduction-1/channels/sed_nut.cha/fp_inun_days.md) | Unused (`trap_eff` on line 141 is overwritten on line 151) |
| [`n_dep_enr`](../../../../introduction-1/channels/sed_nut.cha/n_dep_enr.md) | Organic N enrichment ratio applied to floodplain and channel deposition |
| [`p_dep_enr`](../../../../introduction-1/channels/sed_nut.cha/p_dep_enr.md) | Particulate P enrichment ratio applied to floodplain and channel deposition |
| [`arc_len_fr`](../../../../introduction-1/channels/sed_nut.cha/arc_len_fr.md) | Parsed into `sd_ch` but never used in bank erosion calculations |
| [`bed_exp`](../../../../introduction-1/channels/sed_nut.cha/bed_exp.md) | Exponent on $(v_c / v_{\text{cr,bed}})$ for `ebtm_m` (diagnostic only; `bed_ero` not routed) |
| [`wash_bed_fr`](../../../../introduction-1/channels/sed_nut.cha/wash_bed_fr.md) | Scales channel deposition fraction of `bank_ero` (and unused `bed_ero`) |
