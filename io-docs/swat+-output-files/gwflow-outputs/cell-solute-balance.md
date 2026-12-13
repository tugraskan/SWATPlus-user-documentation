# GWFlow Cell Solute Balance

`gwflow_cell_sol_day.txt`, `gwflow_cell_sol_mon.txt`, `gwflow_cell_sol_yr.txt`, and `gwflow_cell_sol_aa.txt` were added in SWAT+ dev commit 14bb35b. They are meant to give one row per active cell (`stat == 1`) and solute, with the solute's mass, concentration, and exchanges in that cell.

## How to produce these files

Mark the periods with `y` on the `gwflow_cell` row of [print.prt](../../introduction-1/simulation-settings/print.prt/object.md). The same row opens the [cell water balance](cell-water-balance.md) and [cell heat](cell-heat-balance.md) files. The solute files are opened even when solute transport is off, but rows are written only with `solute = 1` in [codes.gw](../../introduction-1/gwflow/codes.gw/README.md) ([cell flags](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L306-L312); [file openers](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L446-L493); [daily rows](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L1242-L1261)). The files are plain text and ignore `nyskip`, `csvout`, and the `print.prt` date window.

{% hint style="warning" %}
In SWAT+ dev (`9ad57fee`), every data row writes the solute name (a 16-character text value) under a numeric `e13.5` edit descriptor ([daily writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L1245-L1259); [format 140](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L1270); [name declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_module.f90#L501)). Compilers that check formatted output stop the run with a format error at the first row. This comes from reading the source; no model run checked it. Until it is fixed, leave `gwflow_cell` off in runs with solute transport, or expect these files to stop after their heading lines.
{% endhint %}

## Columns

The heading line names 21 columns after `name`, but each data row writes 22 values after the cell name: the solute mass is written second and has no heading. From the second value on, each heading therefore stands over the value before the one it names. Read the data by position:

| Position after `name` | Value written | Heading above it |
| --- | --- | --- |
| 1 | Solute name from `solute.gw` | `solute` |
| 2 | Solute mass in the cell at the time of writing, g, for every period | `conc` |
| 3 | Concentration, g/m3: the day's value, or the period mean | `recharge` |
| 4–21 | `recharge`, `gw_sw`, `sw_gw`, `sat_excess`, `soil`, `advn`, `disp`, `rcti`, `rcto`, `minl`, `sorb`, `pump_allo`, `pump_ext`, `tile`, `reservoir`, `wetland`, `floodplain`, `canal` | `gw_sw` … `pond` |
| 22 | `pond` | (none) |

Values 4–22 are the same exchanges as in the [basin solute balance](basin-solute-balance.md), for this cell. Positive values add mass to the aquifer, except `sorb`: the basin file reverses the sign of sorption before printing, and the cell file does not, so cell `sorb` has the opposite sign to basin `sorb` ([basin sign change](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L1101)).

The time and identifier columns are as in the [cell water balance](cell-water-balance.md): [jday](jday.md), [mon](mon.md), [day](day.md), [yr](yr.md), [unit](unit.md), [gis_id](gis_id.md), and [name](name.md) (first 12 characters of the cell name).

The monthly, yearly, and average-annual heading lines use a `20a13` format for 21 headings, so the last heading, `pond`, is written on a line of its own ([monthly heading](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L463-L468)). The daily heading uses `21a13`.

## Units and period treatment

The title lines say fluxes are in kg/day. That is true for the monthly, yearly, and average-annual rows, not the daily rows:

- **Daily rows** print each day's solute terms in g ([daily writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L1245-L1259)).
- **Monthly rows** divide each monthly sum by 1,000 and by `time%day_mo` ([monthly conversion](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L1368-L1391)).
- **Yearly rows** do the same with `time%day_end_yr` ([yearly conversion](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L1811-L1835)).
- **Average-annual rows** sum the yearly kg/day values and the yearly mean concentrations and divide by `real(time%nbyr)` ([AA sums](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L1964-L1989); [AA rows](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L2362-L2390)).

`soil`, `minl`, and `pump_allo` are 0 in every period, for the reasons given under *Always-zero columns* in the [basin solute balance](basin-solute-balance.md). `advn` and `disp` are filled for the day only ([solute transport](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_solute.f90#L136-L139)), so their monthly, yearly, and average-annual values are 0. Yearly `pump_allo` is also left out of the conversion and average-annual `pump_allo` is not accumulated, which has no effect while the column is 0.

[Back to the GWFlow Outputs index](README.md).
