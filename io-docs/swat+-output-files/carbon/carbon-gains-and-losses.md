# Carbon Gains and Losses

The `hru_carb_gl_*` and `lsu_carb_gl_*` files use the `hru_cb_gl` and `lsu_cb_gl` rows in [print.prt](../../introduction-1/simulation-settings/print.prt/README.md). See [Modern Carbon and Nitrogen Outputs](modern-carbon-nitrogen.md#how-to-produce-these-files) for the period columns and CSV setting. Output begins after skipped warm-up years (`nyskip`), daily prints do not check `day_print` or `int_day`, monthly sums roll into yearly accumulators only at `time%end_mo == 1` (omitting a final partial month from `_yr` and `_aa`), and `_aa` divides by `time%yrs_prt` ([time control](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_control.f90#L180-L189), [HRU writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_carbon_output.f90#L26-L105)). `lsu_carb_gl_*` weights HRU totals by `lsu_elem(ihru)%ru_frac` and requires `ls_unit.def` (`db_mx%lsu_out > 0`) with valid routing-unit object indices (`sp_ob1%ru > 0`) ([LSU writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/lsu_carbon_output.f90#L30-L150)).

Each row has 28 columns in the order shown ([header definition](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L571-L633)). The first seven identify the reporting date and object. The units line reports `kg C/ha` for every process column. Five columns (`res_decay`, `man_app_c`, `man_graze_c`, `harv_root_c`, `grazeat_c`) have no assignments anywhere in SWAT+ dev (`aa4179fe`) and always print `0` ([field structs](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/carbon_module.f90#L244-L306)).

Several calculation defects affect active columns in `aa4179fe`:
- `carbon_residue_gl_div` divides `plant_surf_c` twice and skips `plant_root_c` (always `0` in `_aa`), and multiplies `rsd_emit_c` by `time%yrs_prt` instead of dividing ([`carbon_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/carbon_module.f90#L501-L511)).
- With `carbon = 2`, `cbn_zhang2` overwrites (`=`) `rsd_rootdecay_c` across subsurface layers instead of summing, keeping only the deepest active layer's decay ([`cbn_zhang2.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cbn_zhang2.f90#L943-L951)).
- With `carbon = 0`, `rsd_decomp` scales `decomp%c` by an extra `0.42` even though `decomp%c` is already carbon ([`rsd_decomp.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/rsd_decomp.f90#L118-L125)).
- In management routines, `mgt_harvbiomass` adds harvested yield (`pl_yield%c`) to both `plant_surf_c` and `harv_abgr_c` ([`mgt_harvbiomass.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/mgt_harvbiomass.f90#L53-L55)), and `mgt_harvresidue` overwrites `harv_stov_c` per call ([`mgt_harvresidue.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/mgt_harvresidue.f90#L56-L81)).

| Field | Status / notes in `aa4179fe` | Unit |
| --- | --- | --- |
| `jday` | Day of year | |
| `mon` | Month | |
| `day` | Day of month | |
| `yr` | Calendar year | |
| `unit` | HRU or LSU number | |
| `gis_id` | GIS identifier | |
| `name` | Object name | |
| `sed_c` | Sediment C loss (`nut_orgnc2`, `carbon = 2`) | kg C/ha |
| `surq_c` | Surface runoff C loss (`nut_orgnc2`, `carbon = 2`) | kg C/ha |
| `latq_c` | Lateral flow C loss (`nut_orgnc2`, `carbon = 2`) | kg C/ha |
| `perc_c` | Percolation C loss (`nut_orgnc2`, `carbon = 2`) | kg C/ha |
| `res_decay` | Unassigned (`rsd_decay_c`, always `0`) | kg C/ha |
| `man_app_c` | Unassigned (always `0`) | kg C/ha |
| `man_graze_c` | Unassigned (`man_graz_c`, always `0`) | kg C/ha |
| `rsp_c` | Soil respiration CO2-C (`cbn_zhang2`, `carbon = 2`) | kg C/ha |
| `soil_emit_c` | Burned soil humus C (`pl_burnop`) | kg C/ha |
| `plant_surf_c` | Added aboveground/drop/yield C (`mgt_killop`, `pl_leaf_senes`, `mgt_harvbiomass`) | kg C/ha |
| `plant_root_c` | Added dead root C (`mgt_killop`; always `0` in `_aa`) | kg C/ha |
| `rsd_surfdecay_c` | Surface residue decay (`cbn_zhang2` `k=1` or `0.42*decomp%c` in `rsd_decomp`) | kg C/ha |
| `rsd_rootdecay_c` | Subsurface residue decay (`cbn_zhang2`, last active layer overwrite) | kg C/ha |
| `harv_stov_c` | Harvested stover residue C (`mgt_harvresidue`, overwrites per call) | kg C/ha |
| `rsd_emit_c` | Burned surface residue C (`pl_burnop`; multiplied by `time%yrs_prt` in `_aa`) | kg C/ha |
| `npp_c` | Net primary production C (`pl_biomass_gro`, `carbon = 2`) | kg C/ha |
| `harv_abgr_c` | Harvested aboveground/grain C (`mgt_harvbiomass`, `mgt_harvgrain`) | kg C/ha |
| `harv_root_c` | Unassigned (always `0`) | kg C/ha |
| `drop_c` | Leaf drop and killed aboveground biomass C (`pl_leaf_senes`, `mgt_killop`) | kg C/ha |
| `grazeat_c` | Unassigned (always `0`) | kg C/ha |
| `plant_emit_c` | Burned aboveground plant C (`pl_burnop`) | kg C/ha |

[Soil/residue/plant burn](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pl_burnop.f90#L49-L68), [Kill operation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/mgt_killop.f90#L47-L49), [Sediment/flow C](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/nut_orgnc2.f90#L148-L182)
