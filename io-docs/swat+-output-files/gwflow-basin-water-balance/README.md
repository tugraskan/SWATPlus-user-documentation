# GWFlow Basin Water Balance

This report summarizes groundwater storage and water exchanges across the basin's active GWFlow cells. Water volumes are expressed as equivalent depths over the total basin area, making the exchanges comparable with other basin water-balance results. The daily file and the three longer-period files have distinct schemas.

## How to produce these files

Set `gwflow = 1` in [codes.bsn](../../introduction-1/basin-1/codes.bsn/README.md) and provide a valid `chancell.gw` file ([GWFlow activation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_read_objs.f90#L46-L83)). In [print.prt](../../introduction-1/simulation-settings/print.prt/README.md), set `use_obj_lbls = y` and enable the desired periods on `gwflow_wb` (for example, `gwflow_wb y n n n` selects daily output; this row also controls `gwflow_cell_wb_*`, daily `gwflow_chan_hydsep_day.txt`, and default heat/solute flags). If the `gwflow_wb` row is omitted from `print.prt`, the periods come from `write_day`, `write_mon`, `write_yr`, and `write_aa` in [codes.gw](../../introduction-1/gwflow/codes.gw/README.md) ([Print flag overrides](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_read.f90#L254-L272)).

- **Plain-text only:** Only `.txt` files are opened and written; setting `csvout = y` in `print.prt` does not create `.csv` files for this family ([file openers](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L79-L132)).
- **Print timing and warm-up (`nyskip`):** `command` calls `gwflow_simulate` inside the daily object loop without a `time%yrs > pco%nyskip` guard, and `gwflow_output_day`, `gwflow_output_mon`, `gwflow_output_yr`, and `gwflow_output_aa` do not check `pco%nyskip`, `pco%day_print`, or `pco%int_day` ([command call](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L293-L298); [output dispatch](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_simulate.f90#L460-L476)). Warm-up years are therefore printed in daily, monthly, and yearly reports and accumulated into `gwflow_basin_wb_aa.txt`, which divides by total `real(time%nbyr)` rather than `time%yrs_prt` ([divisor](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1985)).
- **Always-zero pumping allocation columns:** In SWAT+ `dev` (`aa4179fe`), `pump_allo` and `pump_def` always print `0` because `gwflow_pump_allo` has no callers (`case ("gwf")` in [`wallo_withdraw.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/wallo_withdraw.f90#L126-L129) is empty).

| File | Schema |
| --- | --- |
| `gwflow_basin_wb_day.txt` | [Daily basin water balance](daily-basin-water-balance.md), 31 columns |
| `gwflow_basin_wb_mon.txt`, `gwflow_basin_wb_yr.txt`, `gwflow_basin_wb_aa.txt` | [Monthly, yearly, and average-annual basin water balance](longer-period-basin-water-balance.md), shared 26-column schema |
