# Soil Carbon Fluxes

The `hru_scf_*` and `lsu_scf_*` files use the `hru_cb_trf` and `lsu_cb_trf` rows in [print.prt](../../introduction-1/simulation-settings/print.prt/README.md). See [Modern Carbon and Nitrogen Outputs](modern-carbon-nitrogen.md#how-to-produce-these-files) for the period columns and CSV setting.

{% hint style="warning" %}
In SWAT+ dev (`aa4179fe`), `hru_control` resets `hscf_d` to zero every day and no routine assigns any of its 13 fields. All transformation columns in `hru_scf_*` and `lsu_scf_*` always print `0`; use [`hru_cflux_stat_*`](modern-hru-cflux-stat.md) (`hru_cb_flux`) when `carbon = 2` for simulated CENTURY fluxes. [Daily zeroing](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L138), [HRU emitter](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_carbon_output.f90#L29-L40), [LSU emitter](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/lsu_carbon_output.f90#L53)
{% endhint %}

Each row has 20 columns in the order shown ([header definition](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L638-L684)). The first seven identify the reporting date and object. The units line reports `kg C/ha` for every process column. LSU output requires `ls_unit.def` (`db_mx%lsu_out > 0`) and routing-unit objects (`sp_ob1%ru > 0`) for valid `ob` lookups ([`lsu_carbon_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/lsu_carbon_output.f90#L30-L42)).

| Field | Unit |
| --- | --- |
| `jday` | |
| `mon` | |
| `day` | |
| `yr` | |
| `unit` | |
| `gis_id` | |
| `name` | |
| `meta_micr` | kg C/ha |
| `str_micr` | kg C/ha |
| `str_hs` | kg C/ha |
| `co2_meta` | kg C/ha |
| `co2_str` | kg C/ha |
| `micr_hs` | kg C/ha |
| `micr_hp` | kg C/ha |
| `hs_micr` | kg C/ha |
| `hs_hp` | kg C/ha |
| `hp_micr` | kg C/ha |
| `co2_micr` | kg C/ha |
| `co2_hs` | kg C/ha |
| `co2_hp` | kg C/ha |

[HRU writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_carbon_output.f90#L37-L99), [LSU writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/lsu_carbon_output.f90#L30-L150)
