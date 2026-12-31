# Wetland Outflow

For a pond or wetland governed by release rules rather than a paddy weir (see [Paddy Weir and Emergency Spill](paddy-weir-and-emergency-spill.md)), an operating condition can select one or more discharge actions. A drawdown action releases a share of the volume above a reference storage over a number of days. An emergency action releases all storage above the emergency level. A fixed-discharge action requests a daily volume based on the specified rate. When the rules select no action, nothing is released.

The historical wetland rules can be reproduced with these actions: no release below normal storage, a ten-day drawdown of the volume between normal and maximum storage, and an immediate spill above maximum storage.

### Model Implementation

A wetland that is not a paddy takes its release table from the rel column of [wetland.wet](../../../../../introduction-1/wetlands/wetland.wet/README.md), which names a table in [res_rel.dtl](../../../../../introduction-1/decision-tables/res_rel.dtl/README.md). Each day, SWAT+ evaluates the table conditions and adds up the requested releases, using the same actions as reservoirs: see [Drawdown and Emergency Spill Releases](../../reservoirs/outflow/drawdown-and-emergency-spill.md) and [Fixed-Rate and Inflow-Based Releases](../../reservoirs/outflow/average-annual-release-rate-for-uncontrolled-reservoir.md). Normal and maximum storage come from the depths in [hydrology.wet](../../../../../introduction-1/wetlands/hydrology.wet/README.md), unless a weir row or scheduled weir operation replaces them.

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (2)</summary>

* **A release can exceed the stored water:** storage is kept from going below zero, but the release itself is not reduced to match, so more water can leave than was there (from source reading).
* **Releases can be multiplied in sub-daily runs:** several actions, including fixed rates and the emergency spill, add their full daily volume on every time step (from source reading).

</details>

### Changes from SWAT 2009

- SWAT 2009 had fixed target-storage rules for ponds and fixed storage-threshold rules for wetlands.
- SWAT+ replaces both with release tables that you define.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §8:1.2.6, Eqs. 8:1.2.11–8:1.2.16, pp. 524–525. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=553)
