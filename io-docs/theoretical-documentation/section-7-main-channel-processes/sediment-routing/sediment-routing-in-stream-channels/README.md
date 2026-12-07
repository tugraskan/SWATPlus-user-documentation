# Sediment Routing in Stream Channels

A reach receives sediment with water from upstream reaches and other connected contributors. During overbank flow, some of that sediment settles on the floodplain and some of the remaining load can enter connected wetlands. Bank erosion then supplies fresh sediment, a fraction of which settles in the channel. These exchanges act on the daily incoming load before it enters reach storage.

### Daily suspended sediment budget

The daily mass balance combines those exchanges with downstream export and seepage, assuming the full adjusted daily load enters reach storage.

$$
\Delta M = M_{\text{in}} - M_{\text{fp}} - M_{\text{wet}} + M_{\text{bank}} - M_{\text{dep}} - M_{\text{out}} - M_{\text{seep}}
$$

where

- $\Delta M$ is the change in suspended sediment stored in the channel and floodplain water over the day ($\text{t}$).
- $M_{\text{in}}$ is the incoming daily sediment load before the reach exchanges ($\text{t}$).
- $M_{\text{fp}}$ is sediment deposited on the floodplain ($\text{t}$).
- $M_{\text{wet}}$ is sediment carried into connected wetlands ($\text{t}$).
- $M_{\text{bank}}$ is sediment eroded from the bank ($\text{t}$).
- $M_{\text{dep}}$ is fresh bank sediment redeposited within the channel ($\text{t}$).
- $M_{\text{out}}$ is sediment routed downstream ($\text{t}$).
- $M_{\text{seep}}$ is sediment removed with transmission seepage ($\text{t}$).

During wetland filling, the transferred water takes the same fraction of the post-deposition suspended load. The wetland's available storage up to its emergency volume and the overbank water available for diversion limit the transfer. Potential bed incision is a separate diagnostic. [Bank, Bed Erosion, and Floodplain Deposition](../bank-bed-erosion-and-floodplain-deposition.md)

### Downstream export and seepage

At each water-routing step, the incoming portion mixes with water and sediment already in the reach. The downstream outflow takes the same fraction of sediment as of water.

$$
M_{\text{out},i} = M_{\text{mix}} \frac{V_{\text{out},i}}{V_{\text{mix}}} \qquad \text{7:2.2.35}
$$

where $M_{\text{out},i}$ is sediment exported in routing step $i$ ($\text{t}$), $M_{\text{mix}}$ is the mixed sediment mass immediately before outflow ($\text{t}$), $V_{\text{out},i}$ is outflow in that step ($\text{m}^3$), and $V_{\text{mix}}$ is the mixed water volume before outflow ($\text{m}^3$).

After outflow, water and suspended sediment still in the reach are partitioned between the channel and floodplain using the bankfull storage volume. Transmission seepage removes a proportion of the remaining **channel** load after the final routing step.

$$
M_{\text{seep}} = M_{\text{ch}} \frac{V_{\text{seep}}}{V_{\text{ch}}}
$$

where $M_{\text{seep}}$ is sediment removed with seepage ($\text{t}$), $M_{\text{ch}}$ is suspended sediment in the channel before seepage ($\text{t}$), $V_{\text{seep}}$ is the seepage volume ($\text{m}^3$), and $V_{\text{ch}}$ is the remaining channel water volume before seepage ($\text{m}^3$).

Evaporation reduces channel water volume, which can raise the concentration of the sediment left in storage. Water retained above bankfull may hold suspended sediment. That suspended mass remains available for routing on later days, alongside the floodplain deposition accounted for earlier in the daily budget.

### Source Code Implementation

[`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L82-L106) calculates `peakrate` from the pre-rainfall daily volume and interpolates the rating curve for `vel`. It then adds direct precipitation to `ht1%flo` and scales `tsin`. [`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L131-L162) estimates overbank volume using the post-rainfall inflow and subtracts `fp_dep`. [`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L181-L205) visits linked floodplain HRUs in order. A qualifying wetland receives `rto * ht1`, and the same fraction is removed from `ht1` and `tsin`. The available overbank volume is adjusted before testing the wetland pointer and positive fill. An already overfull wetland can therefore increase the volume available to a later entry.

[`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L234-L271) adds `bank_ero` and subtracts `ch_dep` from `ht1`. The addition of `bed_ero` is commented out. [`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L275-L298)

[`ch_rtmusk.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L90-L124) adds a fraction of `ht1` to `tot_stor` at each routing step. In the single-step path, the nominal `inflo = ht1%flo` assignment is immediately overwritten by `tsin(irtstep) / substeps`. The inflow fraction is clamped to the range zero to one, so when that time-series volume is less than `ht1%flo`, only a proportional share of the adjusted load enters storage. [`ch_rtmusk.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L139-L186) uses Muskingum or variable-storage routing to estimate water outflow, applies equation 7:2.2.35 to the mixed storage each step, and accumulates the routed load in `ht2`. The bankfull partition then divides the residual storage.

[`ch_rtmusk.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L192-L227) caps `trans_loss` at the remaining channel volume and reduces the whole `ch_stor` hydrograph by the corresponding fraction. The printed seepage value is set to zero when `gwflow` is active even though the proportional storage deduction is outside that reporting guard. Evaporation reduces `ch_stor%flo` alone. [`hydrograph_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hydrograph_module.f90#L1440-L1476) guards hydrograph multiplication against underflow, which can zero very small terms in the mass balance.

| Input | How SWAT+ uses it |
| --- | --- |
| [`cha_hyd`](../../../../introduction-1/channels/channel-lte.cha/cha_hyd.md) | Matches the names in both the hydraulic and sediment–nutrient lookup tables. [`sd_channel_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_read.f90#L275-L289) |
| [`cha_sed`](../../../../introduction-1/channels/channel-lte.cha/cha_sed.md) | Read into `sd_dat%sedc`. Sediment–nutrient lookup uses `sd_dat%hydc`. [`sd_channel_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_read.f90#L218-L224) [`sd_channel_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_read.f90#L283-L289) |
| [`d50`](../../../../introduction-1/channels/hyd-sed-lte.cha/d50.md) | Median bed grain diameter for the potential incision calculation. |
| [`clay`](../../../../introduction-1/channels/hyd-sed-lte.cha/clay.md) | Sets the clay-dependent bank critical velocity. |
| [`dry_bd`](../../../../introduction-1/channels/hyd-sed-lte.cha/dry_bd.md) | Converts eroded bank or bed volume to mass. |
| [`erod_fact`](../../../../introduction-1/channels/hyd-sed-lte.cha/erod_fact.md) | The bank-erosion routine overwrites `w_yr` with `0.02`. |
| [`cov_fact`](../../../../introduction-1/channels/hyd-sed-lte.cha/cov_fact.md) | The bank-erosion routine overwrites `cov` with `1.0`. |
| [`eq_slp`](../../../../introduction-1/channels/hyd-sed-lte.cha/eq_slp.md) | Stored as `vcr_coef`. The erosion equations leave it unused. |
| [`pk_rto`](../../../../introduction-1/channels/sed_nut.cha/pk_rto.md) | Multiplies the drainage-area peak-flow adjustment. The adjusted peak drives the rating-curve velocity, floodplain trapping, and bank retreat. |
| [`fp_inun_days`](../../../../introduction-1/channels/sed_nut.cha/fp_inun_days.md) | Evaluated in a logarithmic trapping expression that is overwritten before deposition. |
| [`n_dep_enr`](../../../../introduction-1/channels/sed_nut.cha/n_dep_enr.md) | Scales organic nitrogen deposited on the floodplain and in the channel. |
| [`p_dep_enr`](../../../../introduction-1/channels/sed_nut.cha/p_dep_enr.md) | Scales sediment-bound phosphorus deposited on the floodplain and in the channel. |
| [`arc_len_fr`](../../../../introduction-1/channels/sed_nut.cha/arc_len_fr.md) | The bank mass calculation uses the full reach length. |
| [`bed_exp`](../../../../introduction-1/channels/sed_nut.cha/bed_exp.md) | Sets the exponent of the velocity ratio in the diagnostic incision calculation. |
| [`wash_bed_fr`](../../../../introduction-1/channels/sed_nut.cha/wash_bed_fr.md) | Sets the deposited fraction of fresh bank sediment and scales the bed-erosion diagnostic. |

### Changes from SWAT 2009

The proportional outflow equation is retained from the physics-based routing discussion, where it is numbered 7:2.2.35. The same relation appears as equation 7:2.2.7 in the simplified Bagnold method. SWAT+ first adjusts the daily incoming load for floodplain trapping, wetland diversion, bank erosion, and redeposition of fresh bank material, then applies the outflow ratio to mixed storage at each routing step. [SWAT 2009 theoretical documentation, §7:2.2](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=486)

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute Technical Report 406, pp. 458–459. Source of the proportional outflow equation number. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=486)
