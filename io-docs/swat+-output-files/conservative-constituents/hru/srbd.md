---
description: "Mass sorbed in soil profile"
---

# seo4_srbd, seo3_srbd, born_srbd

**Code reference:** `hcsb_d(j)%cs(ics)%srbd` ([writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_cs_output.f90#L69)).

**Printed header value:** `seo4_srbd`, `seo3_srbd`, `born_srbd` ([header names](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_module.f90#L268-L270)). The legend line reads `srbd:         kg/ha   mass sorbed in soil profile` ([legend](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L218)). The source comment above the header names says the value is the total over the layers. [Comment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_module.f90#L267)

This group holds one value for each constituent slot, `ics = 1` to `cs_db%num_cs`, in the order `seo4`, `seo3`, `boron`. It is the last group written in each row. Because `hru_cs_output` omits `gwup` after `perc`, `srbd` values are written under the `conc_*` headings (columns 64–66 when `num_cs = 3`), leaving the printed `seo4_srbd`, `seo3_srbd`, and `born_srbd` headings with no data. `hru_control` sums `cs_soil(j)%ly(jj)%cs_sorb(ics)` over all soil layers (`sum_sorb`). Monthly and yearly outputs divide daily sums by calendar month length and `time%day_end_yr` (omitting an incomplete final month in `_yr` and `_aa`); average-annual output divides by `time%nbyr`, leaving `_aa` values as sums of daily sorbed mass per configured year. CSV copies write the same values with `G0.6` formatting. [Layer sum](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L811-L819), [monthly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_cs_output.f90#L121-L126), [yearly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_cs_output.f90#L223-L228), [average annual](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_cs_output.f90#L323)

**Type:** real (`500e15.4` in `.txt`; `G0.6` in `.csv`). **Unit:** kg/ha.

[Back to the output table](../hru.md).
