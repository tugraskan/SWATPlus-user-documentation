---
description: "Total phosphorus added to soil from grazing"
---

# grzp

**Code reference:** `bnb_d%grazp` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L83)).

In both carbon modes (`cswat = 0` and `cswat = 2`), `pl_graze` records organic plus mineral phosphorus in the grazing manure applied using the `manure_db.frt` (`manure_om`) record named by the grazing operation. Because grazing manure is applied by calling `pl_manure`, it is also added into `fertp`. [Diagnostic reset](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/varinit.f90#L96-L100), [Grazing manure](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pl_graze.f90#L89-L96), [Manure totals](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pl_manure.f90#L181-L182).

**Unit:** kg P/ha for daily, monthly, and yearly rows; kg P/ha/year for average-annual rows (units line prints `kgha`).

See [spatial and time aggregation](README.md#spatial-and-time-aggregation) for how daily values are combined.

[Back to the output table](README.md).
