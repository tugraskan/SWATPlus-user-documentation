# Harvest & Kill Operation

The harvest-and-kill operation collects crop yield and terminates active growth for the targeted plant or plants in a single event. Harvest type determines which pool supplies the yield: grain, picker, and stripper harvests come from accumulated seed; forage comes from standing shoots; and stover comes from existing surface residue. Tuber and peanut harvests remove yield from the root pool and perform their own residue transfers before the plant is reset.

After the harvest step completes, any remaining live aboveground biomass is transferred to surface residue and remaining live root biomass is distributed into belowground soil residue pools by layer root fraction, carrying dry mass together with organic carbon, nitrogen, and phosphorus. See [Harvest Operation](harvest-operation.md) for the yield equations and [Kill/End of Growing Season](kill-end-of-growing-season.md) for the residue-transfer equations and plant reset.

### Model Implementation

Scheduled harvest-and-kill operations in [management.sch](../../../introduction-1/landuse-and-management/management.sch/README.md) require the target plant to be actively growing, whereas decision-table harvest-and-kill actions in [lum.dtl](../../../introduction-1/decision-tables/lum.dtl/README.md) match the plant name (or all plants) without testing growth status. Both paths look up parameters in [harv.ops](../../../introduction-1/management-practices/harv.ops/README.md), gate the harvest step on total plant dry mass strictly exceeding the operation minimum biomass threshold, and then execute the kill reset even when the minimum-biomass check skipped harvesting. Curve number updates are performed by separate operations rather than inside harvest-and-kill.

The current source code contains several suspected discrepancies in both callers (recorded in the model-issues log): the tree harvest branch is empty in harvest-and-kill (terminating the stand with no yield removed), stripper harvest dispatches to grain harvest here rather than biomass harvest as in harvest-only, accumulated yield can re-add an earlier same-day harvest yield whenever the harvest step is skipped or removes only residue, scheduled non-growing residue harvest-and-kill omits the crop-name check, scheduled growing-branch cleanup resets stress and heat-unit progress outside the crop-name match, and management log output reads cumulative stress counters after the kill step has already zeroed them.

### Changes from SWAT 2009

* Dispatches harvest-and-kill by harvest operation type rather than removing a single fraction based on the plant database harvest index.
* Distributes remaining live root biomass across soil layers by root fraction rather than placing all leftover biomass only in surface residue.
* Moves moisture-condition-II curve number updates into separate operations.

Table 6:1-4: SWAT 2009 harvest-and-kill variables mapped to SWAT+ equivalents (replaces legacy Table 6:1-4 image).

| SWAT 2009 variable | SWAT+ equivalent |
| --- | --- |
| Month/day or heat-unit fraction | Calendar month/day or heat-unit threshold in management schedule |
| Operation code 5 | Harvest-and-kill scheduled operation or decision-table action |
| Optional curve number | Separate curve-number update operation |

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:1.4, Table 6:1-4, p. 359. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=386)
