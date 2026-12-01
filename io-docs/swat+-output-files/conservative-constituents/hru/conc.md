---
description: "Concentration in soil water"
---

# conc_seo4, conc_seo3, conc_born

**Code reference:** `hcsb_d(j)%cs(ics)%conc` ([writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_cs_output.f90#L68)).

**Printed header value:** `conc_seo4`, `conc_seo3`, `conc_born` ([header names](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_module.f90#L264-L266)). The legend line reads `conc:         g/m3    concentration in soil water` ([legend](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L217)). The source comment above the header names says the value is averaged over the soil layers. [Comment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_module.f90#L263)

This group holds one value for each constituent slot, `ics = 1` to `cs_db%num_cs`, in the order `seo4`, `seo3`, `boron`. Because `hru_cs_output` omits `gwup` after `perc`, `conc` values are written under the `sorb_*` headings (columns 61–63 when `num_cs = 3`). `hru_control` sets this field to the simple arithmetic mean of `cs_soil(j)%ly(jj)%csc(ics)` across all soil layers (`sum_conc / soil(j)%nly`), computed after `cs_lch`. Monthly and yearly outputs divide daily sums by calendar month length and `time%day_end_yr` (omitting an incomplete final month in `_yr` and `_aa`); average-annual output divides by `time%nbyr`, leaving `_aa` values as sums of daily concentrations per configured year. CSV copies write the same values with `G0.6` formatting and label the unit `mg/L` (numerically equal to `g/m3` for water). [Layer-mean calculation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L809-L817), [monthly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_cs_output.f90#L121-L126), [yearly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_cs_output.f90#L223-L228), [average annual](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_cs_output.f90#L322)

**Type:** real (`500e15.4` in `.txt`; `G0.6` in `.csv`). **Unit:** g/m3 (`mg/L` in `.csv`).

[Back to the output table](../hru.md).
