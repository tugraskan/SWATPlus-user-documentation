---
description: Index of SWAT+ plant, weather, and crop-yield output files (`basin_pw_*`, `lsunit_pw_*`, `hru_pw_*`, `hru-lte_pw_*`, `basin_crop_yld_*`, `crop_yld_*`).
---

# Plant and Weather

Use the file-family index below to find the printed schema and output control. This page describes SWAT+ dev `aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715`.

| File family | Print setting | Schema |
| --- | --- | --- |
| `basin_pw_*`, `lsunit_pw_*`, `hru_pw_*`, `hru-lte_pw_*` | Enable the desired periods on `basin_pw`, `lsunit_pw`, `hru_pw`, or `hru-lte_pw` in [print.prt](../../introduction-1/simulation-settings/print.prt/README.md); `csvout = y` adds CSV | [Plant and weather output](plant-weather-output.md) |
| `basin_crop_yld_{yr,aa}.txt`, `crop_yld_{yr,aa}.{txt,csv}` | Set `crop_yld` to `y`, `a`, `b`, or `n`; see the source-specific basin and HRU limitations | [Crop yield reports](crop-yield.md) |

The [print.prt](../../introduction-1/simulation-settings/print.prt/README.md) reader also parses a `region_pw` row (`pco%pw_reg`), but no regional plant-and-weather output files are opened and the regional writer call is commented out in this revision ([print-code reader](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_print_codes_read.f90#L75), [named row](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_print_codes_read.f90#L271-L278), [commented call](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L644)). For HRU-LTE daily yield diagnostics gated by `mgtout = y` (`yield.out` and `yield.csv`), see [Debugging Outputs](../debugging-outputs.md).
