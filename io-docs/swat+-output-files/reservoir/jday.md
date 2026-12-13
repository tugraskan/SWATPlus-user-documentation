---
description: "Julian Day"
---

# jday

**Code reference:** `time%day` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/time_module.f90#L18)).

Julian Day.

This field has no physical unit in the output table.

Julian day of the year on the reporting date (`1`–`365`, or `366` in a leap year). Monthly rows stamp the last calendar day of the month, yearly rows stamp the final day of the simulation year, and the average-annual row stamps the final day of the simulation. [Individual writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/reservoir_output.f90#L20-L84), [Basin writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_reservoir_output.f90#L39-L97)

[Back to the output table](README.md).
