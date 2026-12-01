# Output Family Index

This index maps filename families in SWAT+ dev `aa4179fe` to their reference pages. The common time-series suffixes are `_day`, `_mon`, `_yr`, and `_aa`. See each family page for its intervals, activation conditions, and row layouts. See [Output File Format](output-file-format.md) for preambles and TXT and CSV differences.

## Landscape and basin

| Family | Documentation |
| --- | --- |
| `basin_wb_*`, `lsunit_wb_*`, `hru_wb_*`, `hru-lte_wb_*` (`region_wb` disabled) | [Water Balance](water-balance/README.md) |
| `basin_nb_*`, `lsunit_nb_*`, `hru_nb_*` (`hru-lte_nb_*`, `region_nb_*` disabled; `hru_nb` also opens header-only `hru_ncycle_*`) | [Nutrient Balance](nutrient-balance/README.md) |
| `basin_ls_*`, `lsunit_ls_*`, `hru_ls_*`, `hru-lte_ls_*` | [Losses](losses/README.md) |
| `basin_pw_*`, `lsunit_pw_*`, `hru_pw_*`, `hru-lte_pw_*` (`region_pw` disabled) | [Plant and Weather](plant-and-weather/README.md) |
| `basin_crop_yld_*`, `crop_yld_*` | [Plant and Weather](plant-and-weather/README.md) |
| `mgt_out.txt`, `lu_change_out.txt`, `manure_source_output` / `manure_demand_output` (unopened units `3200–3217`) | [Management](management/README.md) |
| `hru_begsim_soil_prop.*`, `hru_endsim_soil_prop.*` | [Soil](soil/README.md) |

## Routed water and sediment

| Family | Documentation |
| --- | --- |
| `channel_sd_*`, `channel_sd_subday.*`, `channel_sdmorph_*`, `basin_sd_chamorph_*` | [Channel](channel/README.md); [Subdaily SD Channel Flow](channel/subdaily-sd-channel-flow.md) |
| `basin_sd_cha_*` | [Basin SD Channel General Output](channel/basin-sd-channel-general.md) |
| `channel_*`, `basin_cha_*` | [Channel](channel/README.md) |
| `sd_chanbud_*`, `basin_sd_chanbud_*`, `ch_sedbud_*`, `chanbud_order_*`, `sedbud_*` | [Channel Sediment Budgets](channel-sediment-budgets/README.md) |
| `reservoir_*`, `basin_res_*` (`reservoir_sed.txt` and `region_res` dormant) | [Reservoir](reservoir/README.md) |
| `wetland_*` | [Wetland](wetland/README.md) |
| `aquifer_*`, `basin_aqu_*` | [Aquifer](aquifer/README.md) |
| `ru_*` | [Routing Unit](routing-unit/README.md) |
| `recall_*`, `basin_psc_*` | [Recall](recall/README.md) |
| `hydin_*`, `hydout_*`, `deposition_*` | [Hydrographs](hydrographs/README.md); [Deposition schema](hydrographs/deposition.md) |

The `ch_sedbud_*` and `chanbud_order_*` files use `_d`, `_m`, `_y`, and `_a` for their time suffixes. [Channel sediment budget opener](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_sd_channel.f90#L350) · [Order budget opener](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_sd_channel.f90#L282)

## Constituents

| Family | Documentation |
| --- | --- |
| `hru_salt_*` | [HRU Salt](hru-salt/README.md) |
| `basin_salt_*`, `rout_unit_salt_*`, `channel_salt_*`, `aquifer_salt_*`, `reservoir_salt_*`, `wetland_salt_*` | [Salt Outputs](salt-outputs/README.md) |
| `hru_cs_*`, `rout_unit_cs_*`, `channel_cs_*`, `aquifer_cs_*`, `reservoir_cs_*`, `wetland_cs_*`, `basin_cs_*`, `cs_streamobs_output` (unreachable) | [Conservative Constituents](conservative-constituents/README.md) |
| `hru_pest_*`, `basin_ls_pest_*`, `channel_pest_*`, `basin_ch_pest_*`, `reservoir_pest_*`, `basin_res_pest_*`, `aquifer_pest_*`, `basin_aqu_pest_*` | [Pesticides](pesticides/README.md) |
| `hru_path_*` | [Pathogen Outputs](pathogens/README.md) |
| `hydin_{pests,paths,metals,salts}_*`, `hydout_{pests,paths,metals,salts}_*` (dormant) | [Hydrologic Constituent Streams](hydrologic-constituent-streams/README.md) |

## Water allocation and groundwater

| Family | Documentation |
| --- | --- |
| `wallo_met_*`, `wallo_pou_pods_*`, `wallo_pou_pors_*` (`wallo_pou_pors_aa.csv` opened as `wallo_pou_pod_aa.csv`), `wallo_use_*`, `wallo_treat_*` | [Water Allocation](water-allocation/README.md) |
| `gwflow_basin_wb_*` | [GWFlow Basin Water Balance](gwflow-basin-water-balance/README.md) |
| `gwflow_cell_wb_*`, `gwflow_obs_*`, `gwflow_hru_pump_*`, `gwflow_cell_wb_ppag_obs_day.txt`, `gwflow_basin_heat_*`, `gwflow_basin_sol_*`, `gwflow_cell_definition.txt`, `gwflow_record`, `gwflow_canal_*`, `gwflow_pond_*`, `gwflow_gwsw_group_day.txt`, `gwflow_chan_obs_*`, `gwflow_tile_group_day.txt`, `gwflow_group_wb_day_*`, `gwflow_chan_hydsep_day.txt`, `gwflow_transit_*` | [GWFlow Outputs](gwflow-outputs/README.md) |

## Carbon and nitrogen

Modern carbon/nitrogen reports include `hru_ncycle_*`, `hru_carb_gl_*`, `hru_scf_*`, `lsu_carb_gl_*`, `lsu_scf_*`, `hru_plc_stat_*`, `lsu_plc_stat_*`, `hru_cbn_lyr_*`, `hru_n_p_pool_stat_*`, `hru_soil_snap_*` (with `_tot` for beginning/ending), `hru_cflux_stat_*`, `hru_cpool_stat_*`, `hru_carb_drv_*`, and `hru_carb_dyn_*`. Legacy reports under `hru_cb` and `hru_cb_vars` include `hru_cbn_lyr.*`, `hru_seq_lyr.*`, `hru_n_p_pool_stat.*`, `hru_plc_stat.*`, `hru_cflux_stat.*`, `hru_cpool_stat.*`, `hru_begsim_soil_prop.*`, `hru_endsim_soil_prop.*`, `basin_carbon_all.txt`, `hru_carbvars.*`, and `hru_org_*_vars.*`. See [Modern Carbon and Nitrogen Outputs](carbon/modern-carbon-nitrogen.md) and the [carbon output overview](carbon/README.md). In SWAT+ dev (`aa4179fe`), the `hru_ncycle_*` openers only write headers with no data writer, `hru_scf_*` / `lsu_scf_*` and `hru_cflux_stat_aa.*` always write `0` in their flux columns, and the older `header_snutc` / `soil_nutcarb_output` calls (`hru_orgc.txt`, `hru_totc.txt`, `basin_totc.txt`) are commented out and produce no files. [Nutrient-cycling openers](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_init.f90#L118-L177), [Dormant SNUTC calls](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/proc_open.f90#L21)

## Dynamic and diagnostic outputs

[Object Outputs](object-outputs.md) use request-specific names and layouts. [Flow Duration Curve](flow-duration-curve/README.md) covers the end-of-simulation summary in `flow_duration_curve.out`. [Debugging Outputs](debugging-outputs.md) covers the run log, registry, setup checks, and specialized files.
