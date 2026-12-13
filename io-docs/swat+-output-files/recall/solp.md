---
description: "Recall object soluble phosphorus"
---

# solp

**Code reference:** `rec_d(irec)%solp` and `brec_d%solp` ([daily writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/recall_output.f90#L23); [declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L39)).

Soluble phosphorus in the Recall hydrograph. For daily inputs (`typ = 1`), a negative daily volume can trigger soluble-phosphorus removal from channel storage (`ch_stor(ichan)%flo > 10.` m3), which stays in channel storage rather than being copied to this field; when `ch_stor(ichan)%flo <= 10.` m3, [`recall_nut.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/recall_nut.f90#L36-L82) zeros `solp` on the Recall hydrograph. [Input time basis and diversions](individual-recall.md#how-recall-inputs-become-daily-output).

**Unit:** kg P.

Daily volume and constituent mass values are added into monthly and yearly totals; the average-annual record divides accumulated volume and masses by `time%yrs_prt`. The [hydrograph operators](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L1339) combine temperature by water-volume weighting, and division by years leaves temperature unchanged. The writers perform no volume-to-rate conversion. The basin record sums recall objects. The [family warning](README.md) describes the missing year in `recall_aa.csv` and the extra empty heading in basin CSV output.

[Back to the Individual Recall schema](individual-recall.md); [Basin Recall schema](basin-recall.md).
