# Sediment Routing

Sediment transport in the main channel network tracks suspended sediment eroded from upland areas and deposited into or entrained from floodplains, stream banks, and channel beds during daily routing.

Topics covered in this subchapter:

- [Sediment Routing in Stream Channels](sediment-routing-in-stream-channels/README.md) — daily sediment budget, transport, deposition, wetland sediment diversion, and reach outflow.
- [Bank, Bed Erosion, and Floodplain Deposition](bank-bed-erosion-and-floodplain-deposition.md) — physical equations governing overbank trapping, cohesive bank retreat, channel deposition, and non-cohesive bed incision.

### Source Code Implementation

Channel sediment processes execute inside [`sd_channel_control3.f90#L167-L170`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L167-L170) by calling [`sd_channel_sediment3.f90#L1-L327`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L1-L327) immediately prior to water routing in [`ch_rtmusk.f90#L1-L254`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L1-L254). Unlike legacy Bagnold/stream-power channel sediment modules, active `chandeg` reaches evaluate overbank floodplain trapping, wetland diversion, cohesive bank erosion, in-channel deposition, and diagnostic bed erosion before proportionally routing remaining suspended sediment in `ch_rtmusk`.

Key implementation notes in [`sd_channel_sediment3.f90#L76-L298`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L76-L298):
- Legacy overrides on lines 76–79 (`bankfull_flo`, `fp_inun_days`, `d50`, `bed_exp`) are commented out in `43ce5456`.
- Runtime overwrites remain active for `trap_eff` (line 151, ignoring `fp_inun_days`), bank cover `cov = 1.0` (line 213, ignoring `cov_fact`), and bank erodibility `w_yr = 0.02` (line 226, ignoring `erod_fact`).
- Bed erosion is computed into `bed_ero%sed` and morphological outputs, but `ht1 = ht1 + bed_ero` on lines 297–298 is commented out so bed erosion does not enter the routed sediment yield.

| Input | How SWAT+ uses it |
| --- | --- |
| [`hyd-sed-lte.cha`](../../../introduction-1/channels/hyd-sed-lte.cha/README.md) | Provides `d50`, `clay`, `dry_bd`, `bankfull_flo`, `sinu`, `chw`, `chd`, `chl` (`erod_fact`, `cov_fact`, `eq_slp` overridden/unused) |
| [`sed_nut.cha`](../../../introduction-1/channels/sed_nut.cha/README.md) | Provides `pk_rto`, `n_dep_enr`, `p_dep_enr`, `wash_bed_fr`, `bed_exp` (`fp_inun_days`, `arc_len_fr` unused) |
