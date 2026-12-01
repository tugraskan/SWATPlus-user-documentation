---
description: "Nitrogen transferred from nitrate to organic nitrogen when qual2e = 1."
---

# no3_orgn

**Code reference:** `ch_sed_bud(ich)%no3_orgn` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L92); [calculation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L205-L212); [assignment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L407)).

Mass of nitrogen transferred from `no3` to `orgn` (`ch_trans%no3`) when `ht1%flo > 1.e-6` and `bsn_cc%qual2e == 1` (otherwise `0`):

$$
N_{\text{tr}} = \min\!\left(N_{\text{no3,1}}, \; \left(1 - e^{-k_{\text{N}} \, t_{\text{tr}}}\right) N_{\text{org,1}}\right)
$$

where $N_{\text{tr}}$ (`kg`) is `no3_orgn`, $k_{\text{N}}$ is `n_sol_part` from `sed_nut.cha`, $t_{\text{tr}}$ (`hr`) is `rcurv%ttime`, and $N_{\text{org,1}}$, $N_{\text{no3,1}}$ (`kg`) are `ht1%orgn` and `ht1%no3`. When active, the routine also overwrites `ht2%orgn = ht1%orgn + ch_trans%orgn` and `ht2%no3 = ht1%no3 - ch_trans%no3`.

**Unit:** kg (`kg/yr` in `_aa`). Note that the printed units row (`sdch_bud_hdr_units`, struct field `no3_orgp`) erroneously labels this column as `tons` ([`sd_channel_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L450)).

Monthly and yearly rows sum daily values (omitting any final partial month); average-annual rows divide the accumulated yearly total by `time%yrs_prt` ([`sd_channel_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L746-L816)).

[Back to the channel nutrient and sediment budget schema](channel-nutrient-sediment-budget.md).
