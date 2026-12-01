---
description: "Sediment-bound (organic) phosphorus mass deposited on the floodplain."
---

# fp_orgp

**Code reference:** `ch_sed_bud(ich)%fp_orgp` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L88); [calculation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_sediment3.f90#L137-L162); [assignment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L403)).

Sediment-associated (organic) phosphorus deposited on the floodplain (`fp_dep%sedp`) and subtracted from `ht1` when channel inflow exceeds `1.e-6` m³ and the overbank flow fraction $f_{\text{ob}}$ exceeds `0.05`:

$$
P_{\text{fp,org}} = E_{\text{trap}} \, f_{\text{ob}} \, r_{\text{P,enr}} \, P_{\text{in,sed}}
$$

where $P_{\text{fp,org}}$ (`kg`) is floodplain organic P deposition (`fp_orgp`), $E_{\text{trap}}$ is floodplain trapping efficiency, $f_{\text{ob}}$ is the overbank flow fraction, $r_{\text{P,enr}}$ is `p_dep_enr` from `sed_nut.cha`, and $P_{\text{in,sed}}$ (`kg`) is inflow particulate P (`ht1%sedp`).

**Unit:** kg (`kg/yr` in `_aa`). Note that the printed units row (`sdch_bud_hdr_units`) erroneously labels this column as `tons` ([`sd_channel_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L446)).

Monthly and yearly rows sum daily values (omitting any final partial month); average-annual rows divide the accumulated yearly total by `time%yrs_prt` ([`sd_channel_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L746-L816)).

[Back to the channel nutrient and sediment budget schema](channel-nutrient-sediment-budget.md).
