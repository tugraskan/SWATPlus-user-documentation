# Conservative Constituents

Conservative-constituent output tracks selenate (`seo4`), selenite (`seo3`), and boron (`born`) when `constituents.cs` defines at least one constituent (`cs_db%num_cs > 0`). Daily, monthly, yearly, and average-annual files use `_day`, `_mon`, `_yr`, and `_aa` suffixes. All fixed TXT and CSV column headers assume three constituents (`seo4`, `seo3`, `born`); if `cs_db%num_cs` differs from 3, row values will not match those fixed headings. [Constituent list reader](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/constit_db_read.f90#L57-L68)

All object-level files begin with `jday`, `mon`, `day`, `yr`, `unit`, and `gis_id`. The remaining printed headings differ by object type.

## How to produce these files

Configure conservative constituents in `constituents.cs` so `cs_db%num_cs > 0`, and enable the desired periods in [print.prt](../../introduction-1/simulation-settings/print.prt/README.md) by setting the daily, monthly, yearly, or average-annual columns to `y`. The row names are `basin_cs`, `hru_cs`, `ru_cs`, `aqu_cs`, `channel_cs`, and `res_cs` for basin, HRU, routing unit, aquifer, channel, and reservoir output, respectively. Set `csvout` to `y` for CSV variants (`G0.6` format) of the six object-level file families; [basin balance](basin-balance.md) and [channel stream observation](channel-stream-observation.md) write TXT only. [Print rows](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_print_codes_read.f90#L658-L714), [File creation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L17-L1006)

After warm-up (`time%yrs > pco%nyskip`), daily object writers check only their own `d == "y"` switch and do not check the `print.prt` daily print window or interval (`pco%day_print` / `pco%int_day`). Object-level writers (`hru_cs_*`, `rout_unit_cs_*`, `channel_cs_*`, `aquifer_cs_*`, `reservoir_cs_*`, `wetland_cs_*`) add monthly totals into yearly accumulators only at calendar month end (`time%end_mo == 1`), so a simulation ending mid-month omits the final partial month from `_mon`, `_yr`, and `_aa` totals. All average-annual (`_aa`) files divide by total configured simulation years (`time%nbyr`) rather than `time%yrs_prt`, understating averages when `nyskip > 0` or a partial year is run; in object-level `_aa` files, state variables (`sl`, `mass`, `conc`, `srbd`, `vol_m3`) are therefore daily sums divided by `time%nbyr` rather than daily means. [Reporting gate](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L441-L653)

## Known defects in this source revision

- **`wetland_cs_*` gating:** `res_cs` controls both file creation and data rows for `wetland_cs_*`, and the opener requires `sp_ob%res > 0`. Although `print.prt` parses `wetland_cs`, that row is never used, and `wetland_cs_*` also omits the `div` group written in its shared header. [Wetland print row](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_print_codes_read.f90#L706-L713), [Wetland file creation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L881-L1006), [Wetland data writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/wet_cs_output.f90#L43-L245)
- **`hru_cs_*` header shift:** The HRU header `cs_hdr_hru` prints three `gwup_*` columns after `perc_*`, but `hru_cs_output` omits `gwup`, shifting all subsequent values left by three columns. [Header record](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_module.f90#L219-L222), [HRU writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_cs_output.f90#L57-L58)
- **`basin_cs_*` unconditional writes and `_aa` index bug:** `cs_balance` writes to units `6080`, `6082`, `6084`, `6086` without checking `pco%cs_basin`, and its `_aa` block divides 10 flux slots and only 2 of 12 storage slots by `time%days_prt`. [Basin writes](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_balance.f90#L504-L586)
- **`cs_streamobs_output` unreachable:** `cs_obs_file` defaults to `0` and is never set to `1`, so `cs_streamobs_output` is never opened or written. [Observation reader](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_cha_read.f90#L64-L65), [Default flag](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/constituent_mass_module.f90#L351)

## File schemas

| File family | Schema |
| --- | --- |
| `hru_cs_*` | [HRU](hru.md) |
| `rout_unit_cs_*` | [Routing unit](routing-unit.md) |
| `channel_cs_*` | [Channel](channel.md) |
| `cs_streamobs_output` | [Channel stream observation](channel-stream-observation.md) |
| `aquifer_cs_*` | [Aquifer](aquifer.md) |
| `reservoir_cs_*` | [Reservoir](reservoir.md) |
| `wetland_cs_*` | [Wetland](wetland.md) |
| `basin_cs_*` | [Basin balance](basin-balance.md) |

See [reservoir and wetland](reservoir-wetland.md) for how the two reports use the same print setting.
