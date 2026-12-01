---
description: "Mass in wetland seepage (wetland --> soil)"
---

# wtsp_seo4, wtsp_seo3, wtsp_born

**Code reference:** `hcsb_d(j)%cs(ics)%wtsp` ([writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_cs_output.f90#L58)).

**Printed header value:** `wtsp_seo4`, `wtsp_seo3`, `wtsp_born` ([header names](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_module.f90#L224-L226)). The legend line reads `wtsp:         kg/ha   mass in wetland seepage              (wetland --> soil)` ([legend](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L207)).

This group holds one value for each constituent slot, `ics = 1` to `cs_db%num_cs`, in the order `seo4`, `seo3`, `boron`. Because `hru_cs_output` omits `gwup` while `cs_hdr_hru` prints `gwup_seo4`, `gwup_seo3`, `gwup_born` after `perc_*`, the `wtsp` values appear under the `gwup_*` headings (columns 31–33 when `num_cs = 3`). When a wetland HRU has `wet(ihru)%flo > 1.` m³, `wet_cs` divides wetland seepage mass by HRU area, adds it to top-layer soil solution, and stores `wtspcs`; `hru_control` copies `wtspcs` to `hcsb_d`. Monthly and yearly outputs report totals (omitting an incomplete final month in `_yr` and `_aa`); average-annual output divides by `time%nbyr`. CSV copies write the same values with `G0.6` formatting. [Wetland seepage transfer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/wet_cs.f90#L154-L157), [HRU copy](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L825)

**Type:** real (`500e15.4` in `.txt`; `G0.6` in `.csv`). **Unit:** kg/ha (`kg/ha/yr` in `_aa.txt`).

[Back to the output table](../hru.md).
