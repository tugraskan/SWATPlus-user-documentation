---
description: "Recall water volume"
---

# flo

**Code reference:** `rec_d(irec)%flo` and `brec_d%flo` ([daily writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/recall_output.f90#L23); [declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L32)).

Recall water volume. For monthly and yearly input types, the full selected input value is copied into each daily record, and period totals sum those repeated values. For daily inputs (`typ = 1`), a negative volume (`flo < 0`) represents a diversion and invokes [`recall_nut.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/recall_nut.f90#L20-L83) ([`command.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L330-L332)). Signed daily volumes sum directly into monthly, yearly, and basin totals. [Input time basis](individual-recall.md#how-recall-inputs-become-daily-output).

**Unit:** m3.

Daily volume and constituent mass values sum into monthly and yearly totals; the average-annual record divides accumulated volume and masses by `time%yrs_prt` ([`hydout_div_const`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L1478-L1500)). The [hydrograph addition operator](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L1337-L1363) combines temperature by water-volume weighting. The writers perform no volume-to-rate conversion: TXT headers and basin CSV headers print `m^3/s` (`hyd_hdr_units`), whereas individual Recall CSV headers print `m^3` (`hyd_hdr_units3`), and the data are always water volume in `m3` (no division by `86400`). The basin record sums recall objects. The [family warning](README.md) describes the missing year in `recall_aa.csv`, the shifted units row in individual CSVs, and the extra empty heading in basin output.

[Back to the Individual Recall schema](individual-recall.md); [Basin Recall schema](basin-recall.md).
