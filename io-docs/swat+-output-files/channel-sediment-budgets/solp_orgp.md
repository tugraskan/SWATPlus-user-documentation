---
description: "Phosphorus transferred from soluble to organic phosphorus when qual2e = 1."
---

# solp_orgp

**Code reference:** `ch_sed_bud(ich)%solp_orgp` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L93); [calculation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L214-L220); [assignment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L408)).

Mass of phosphorus transferred from `solp` to `sedp` (`ch_trans%solp`) when `ht1%flo > 1.e-6` and `bsn_cc%qual2e == 1` (otherwise `0`):

$$
P_{\text{tr}} = \min\!\left(P_{\text{sol,1}}, \; \left(1 - e^{-k_{\text{P}} \, t_{\text{tr}}}\right) P_{\text{sed,1}}\right)
$$

where $P_{\text{tr}}$ (`kg`) is `solp_orgp`, $k_{\text{P}}$ is `p_sol_part` from `sed_nut.cha`, $t_{\text{tr}}$ (`hr`) is `rcurv%ttime`, and $P_{\text{sed,1}}$, $P_{\text{sol,1}}$ (`kg`) are `ht1%sedp` and `ht1%solp`. When active, the routine also overwrites `ht2%sedp = ht1%sedp + ch_trans%sedp` and `ht2%solp = ht1%solp - ch_trans%solp`.

**Unit:** kg (`kg/yr` in `_aa`). Note that the printed units row (`sdch_bud_hdr_units`) erroneously labels this column as `tons` ([`sd_channel_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L451)).

Monthly and yearly rows sum daily values (omitting any final partial month); average-annual rows divide the accumulated yearly total by `time%yrs_prt` ([`sd_channel_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L746-L816)).

[Back to the channel nutrient and sediment budget schema](channel-nutrient-sediment-budget.md).
