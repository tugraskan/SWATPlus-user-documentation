---
description: "Dissolved pesticide mass exported with aquifer deep seepage (kg)."
---

# sol_perc_kg

**Code reference:** `aqupst_d(j)%pest(ipest)%sol_perc` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_pesticide_module.f90#L9); [seepage assignment and cap](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L340-L374)).

Dissolved pesticide mass exported in the 1-D aquifer's deep seepage hydrograph (`obcs(icmd)%hd(2)%pest(ipest)`). Note that despite the `perc` label, this field is an **outgoing** aquifer loss, not incoming percolation. Using the same mixed concentration $c$ as [sol_flo_kg](sol_flo_kg.md), [`aqu_1d_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L349-L366) computes seepage export and caps `sol_flo + sol_perc` at available mass $M_{\text{aqu}}$:

$$
M_{\text{seep}} = \min\!\left(M_{\text{aqu}},\;c\,Q_{\text{flo}} + c\,Q_{\text{seep}}\right)\,\frac{c\,Q_{\text{seep}}}{c\,Q_{\text{flo}} + c\,Q_{\text{seep}}}
$$

where $M_{\text{seep}}$ is `sol_perc_kg` (`kg`), $M_{\text{aqu}}$ is post-reaction aquifer pesticide storage (`kg`), $c$ is the mixed aquifer concentration (`kg/mm`), and $Q_{\text{flo}}$ and $Q_{\text{seep}}$ are return-flow and seepage depths (`mm`). Revap carries no pesticide load.

**Unit:** `kg`.

Monthly and yearly rows report period totals, and average-annual rows divide the accumulated yearly totals by `time%yrs_prt` (omitting any trailing partial month from `_yr` and `_aa`; [operators](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_pesticide_module.f90#L102-L124)). Basin files sum across aquifers.

[Back to schema](aquifer-pesticide-balance.md).
