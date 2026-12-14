# Chapter 1:4 Climate Customization

SWAT+ provides two active climate-customization mechanisms:

1. **[1:4.1 Elevation Lapse Rates](1-4.1-elevation-lapse-rates.md):** Per-object precipitation and air-temperature elevation lapse adjustments applied to [spatial objects](../../../introduction/basin/spatial-objects.md) (replacing the earlier 10-band subbasin elevation-band scheme).
2. **[1:4.2 Climate Change](1-4.2-climate-change.md):** Annual atmospheric $\text{CO}_{2}$ concentration effects on stomatal resistance and plant radiation-use efficiency.

See **Source Code Implementation** below for SWAT+ routines, unpopulated monthly climate-adjustment hooks, and unsupported weather-forecast features.

### Source Code Implementation

Both mechanisms are set up once at startup. The basin setup routine reads the annual $\text{CO}_{2}$ series:

[`proc_bsn.f90#L34`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/proc_bsn.f90#L34)

```fortran
      call co2_read
```

The main program later computes the elevation lapse offsets for all spatial objects:

[`main.f90.in#L60`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/main.f90.in#L60)

```fortran
      call cli_lapse
```

1. **[1:4.1 Elevation Lapse Rates](1-4.1-elevation-lapse-rates.md):** Per-object precipitation and air-temperature elevation lapse offsets are computed in [`cli_lapse.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_lapse.f90#L17-L35) and applied on HRUs in [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L126-L132) when the basin lapse switch is on (replacing SWAT 2009's 10-band subbasin elevation-band scheme).
2. **[1:4.2 Climate Change](1-4.2-climate-change.md):** Annual atmospheric $\text{CO}_{2}$ concentrations are read from `co2_yr.dat` or `parameters.bsn` ([`co2_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/co2_read.f90#L39-L104)) for Penman–Monteith stomatal resistance and crop radiation-use efficiency. Although [`climate_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/climate_control.f90#L259-L275) also contains monthly `rfinc`, `tmpinc`, `radinc`, and `huminc` adjustment hooks, those arrays are never populated, so the adjustments add nothing.

*(Note: SWAT+ has no weather-forecast simulation mode).*

### Related literature

* **Code-only safeguard:** Per-object `cli_lapse` and `co2_yr.dat` reader architecture in [`cli_lapse.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_lapse.f90#L17-L35) and [`co2_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/co2_read.f90#L39-L104).
