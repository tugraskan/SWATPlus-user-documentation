# Model Assumptions

The biozone is the thin, biologically active soil beneath a septic drainfield. It has a typical thickness of 2–5 cm. Effluent that passes through the biozone enters the underlying soil, where ordinary soil-water and constituent transport processes continue.

The formulation represents septic tank effluent as a daily load. It does not resolve individual doses within a day and assumes that loading and biozone processes stop under freezing conditions. Grass is a typical drainfield cover. The historical plaque formulation treats total and dissolved solids concentrations as equal.

Under hydraulic failure, water can back up into soil above the biozone. The historical assumptions start the repair clock only after effluent saturates the overlying soil and use a prescribed repair interval, typically two to three months.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Thin biozone | Not an equation | **Direct**. Thickness is configurable. The historical 2–5 cm describes a typical physical range. [septic_data_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/septic_data_module.f90#L27-L29) |
| Transfer into underlying soil | Not an equation | **Direct**. The soil-water loop passes percolation into the next layer. [swr_percmain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L92-L116) |
| Daily effluent load | Not an equation | **Not implemented**. Both the volume conversion and soil-water addition consume an inflow depth that stays at zero. This missing load is a suspected bug. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L118-L123) [swr_percmain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L96-L101) [zero1.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/zero1.f90#L48-L51) |
| Grass over the drainfield | Not an equation | **Not implemented**. The temperature and biozone call gates depend on the septic configuration and layer state, without a septic-specific vegetation requirement. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L414-L419) |
| Freeze cutoff | Not an equation | **Modified**. The gates use the adjusted soil temperature. The biozone reaction multiplier is fixed at 1. [stmp_solt.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/stmp_solt.f90#L131-L138) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L112-L115) |
| Total solids proxy for plaque | Not an equation | **Modified**. The load term uses total suspended solids. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L217-L221) |
| Count from overlying soil saturation and repair after the interval | Not an equation | **Not implemented**. The failing branch tests the repair interval but only increments an already positive counter. The counter has no start assignment, a suspected bug. [zero1.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/zero1.f90#L48-L51) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L132-L144) |

The configured biozone thickness is a separate input in millimeters. The volume used by the biozone routine is the entered thickness multiplied by the entire HRU area. The geometry and soil-layer placement are described in [Integration of Biozone Algorithm](../integration-of-biozone-algorithm/README.md).

[sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L107-L108)

```fortran
    bza = hru(j)%area_ha
    bz_vol = sep(isep)%thk * bza * 10. !m^3
```

The HRU controller calls the biozone routine only for a nonzero operation flag, from the configured start year, and when the modeled biozone temperature exceeds 0 °C. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L414-L419). Before that test, the soil-temperature routine moves temperatures below 10 °C at and below the biozone 90% of the way toward 10 °C when the septic system is in operation and has reached its start year. That adjustment can turn a subfreezing temperature into a positive value. Biological rates in the biozone routine then use a fixed temperature multiplier of 1. [stmp_solt.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/stmp_solt.f90#L131-L138) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L112-L115).

The soil-water routine has a positive-temperature gate for adding effluent at the biozone layer. The inflow variable `qstemm` is allocated and reset to zero, with no nonzero writer in the current SWAT+ source. The active plaque term reads the database's total suspended solids concentration. The assumptions about grass cover and failure repair are independent of that loading term. [swr_percmain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L96-L101) [allocate_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/allocate_parms.f90#L50-L51) [zero1.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/zero1.f90#L48-L51) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L217-L224).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Biozone thickness | `sep(isep)%thk` (mm; sets `bz_vol`) | Input ([thk_bioz](../../../../introduction-1/structural-practices/septic.str/thk_bioz.md)) |
| Operation flag and start year | `opt`, `yr` | Input ([operation](../../../../introduction-1/structural-practices/septic.str/operation.md), [yr](../../../../introduction-1/structural-practices/septic.str/yr.md)) |
| Plaque conversion and suspended solids | `tds_conv`, `tss` | Input ([tds_conv](../../../../introduction-1/structural-practices/septic.str/tds_conv.md), [tss](../../../../introduction-1/databases/septic.sep/tss.md)) |
| Failure repair delay | `sep(isep)%tfail` (days; see [Simulating Active and Failing Systems](../integration-of-biozone-algorithm/simulating-active-and-failing-systems.md)) | Input ([t_fail](../../../../introduction-1/structural-practices/septic.str/t_fail.md)) |

### Changes from SWAT 2009

The historical assumptions describe a loaded drainfield, a freezing cutoff and a saturation-triggered repair clock. In the current SWAT+ source, the soil-water coupling has a zero inflow depth, the freezing gate uses adjusted soil temperature, and a positive repair interval cannot expire through the failure counter.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:4.1.8. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Siegrist, R.L. et al., 2005. Quantifying Site-Scale Processes and Watershed-Scale Cumulative Effects of Decentralized Wastewater Systems. Project No. WU-HT-00-27. Prepared for the National Decentralized Water Resources Capacity Development Project, Washington University, St. Louis, MO, by the Colorado School of Mines.
