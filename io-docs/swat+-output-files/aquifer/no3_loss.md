---
description: "Nitrate removed by the first-order aquifer loss calculation"
---

# no3_loss

**Code reference:** `aqu_d(iaq)%no3_loss` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aquifer_module.f90#L49); [loss calculation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L161-L163)).

Nitrate removed by first-order decay/denitrification after adding `no3_rchg` and subtracting `no3_lat`:

$$N_{\text{loss}} = N_{\text{st,pre}} \left(1 - \exp\!\left(-\frac{0.693}{t_{1/2,\text{N}} + 0.1}\right)\right)$$

where $N_{\text{loss}}$ (`kg N/ha`) is daily nitrate loss (`aqu_d%no3_loss`), $N_{\text{st,pre}}$ (`kg N/ha`) is stored nitrate prior to the decay step (`no3_init`), and $t_{1/2,\text{N}}$ (`days`) is groundwater nitrate half-life (`aqu_dat%hlife_n`). The survival factor `aqu_prm%nloss = exp(-0.693 / (hlife_n + 0.1))` is initialized in [`aqu_initial`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_initial.f90#L170) and updated by `hlife_n` calibration ([calibration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cal_parm_select.f90#L982-L985)). This excludes nitrate exported in `no3_lat` and `no3_seep`.

**Unit:** kg N/ha in the daily convention. The underlying `no3_st` field has initialization and allocation mass-basis caveats; see [no3_st](no3_st.md).

Monthly and yearly outputs sum daily exchanges; average-annual output divides accumulated yearly totals by `time%yrs_prt` ([accumulation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aquifer_output.f90#L17-L68)). Basin output weights by `aqu_prm(iaq)%area_ha / bsn%area_tot_ha` ([basin aggregation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_aquifer_output.f90#L19-L22)).

[Back to the output table](README.md).
