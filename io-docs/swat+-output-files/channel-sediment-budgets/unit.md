---
description: "Sequential SWAT-DEG channel index or fixed basin identifier."
---

# unit

**Code reference:** `ichan` in `sd_chanbud_*` ([`sd_chanbud_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_chanbud_output.f90#L9-L68)); constant `"       1"` in `basin_sd_chanbud_*` ([`basin_chanbud_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_chanbud_output.f90#L23-L68)).

In `sd_chanbud_*`, `unit` is the 1-based sequential index (`1..sp_ob%chandeg`) of the SWAT-DEG channel. In `basin_sd_chanbud_*`, the basin writer prints `1`.

**Unit:** None (`n/a`; blank in `.csv` units row and omitted by list-directed `.txt` units output).

[Back to the channel nutrient and sediment budget schema](channel-nutrient-sediment-budget.md).
