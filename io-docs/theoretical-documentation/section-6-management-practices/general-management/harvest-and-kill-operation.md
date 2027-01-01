# Harvest & Kill Operation

The harvest and kill operation removes the yield of a crop and ends its growth. It is commonly used for annual crops, such as corn or wheat, that are finished once they have been harvested.

The harvest comes first. The harvest type determines which part of the plant is taken as yield, as described under [Harvest Operation](harvest-operation.md). The plant is then killed. Its remaining leaves, stems, and seed become residue on the soil surface, and its roots become residue in the soil layers they occupied. The residue keeps its carbon, nitrogen, and phosphorus. [Kill/End of Growing Season](kill-end-of-growing-season.md) gives the equations for this step.

### Model Implementation

* The operation is scheduled in [management.sch](../../../introduction-1/landuse-and-management/management.sch/README.md) or triggered by a decision table in [lum.dtl](../../../introduction-1/decision-tables/lum.dtl/README.md). It names one plant or all plants in the community.
* The harvest type, harvest index, efficiency, and minimum biomass come from [harv.ops](../../../introduction-1/management-practices/harv.ops/README.md).
* If the plant's biomass is not above the minimum, nothing is harvested, but the plant is still killed.
* A residue harvest collects only residue that was already on the surface. Residue from the plant being killed is added afterward.

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (8)</summary>

* **Tree harvest:** A tree harvest and kill removes no yield. All the biomass becomes residue (from source reading).
* **Stripper harvest:** The yield is taken from the seed only, and the harvest index entered for the operation is not used. In a harvest without a kill, stripper harvest cuts the whole aboveground plant (from source reading).
* **Other plants in the community:** A scheduled operation also resets the heat units and stress totals of every other growing plant (from source reading).
* **Later heat unit operations:** A scheduled operation restarts the yearly heat unit total used when nothing is growing. A later operation set at a high fraction, such as fall tillage, may not be reached that year and holds back the rest of the schedule (from source reading).
* **Residue of other plants:** A scheduled residue harvest also takes residue from other plants in the community that are not growing (from source reading).
* **Yield recorded without a harvest:** When a cutting harvest would leave less than the minimum biomass, nothing is cut, but the yield is still added to the crop totals. When the harvest step is skipped, a yield from earlier the same day can be counted again (from source reading).
* **Plants that are not growing:** A decision table that names all plants also counts a harvest, with zero yield, for each plant that is not growing. This lowers average yields (from source reading).
* **Management output:** The heat unit fraction and stress totals printed for the operation are always zero, because they are written after the plant has been reset (from source reading).

The issues listed for each harvest type under [Harvest Operation](harvest-operation.md) also apply here.

</details>

### Changes from SWAT 2009

* The yield depends on the harvest type. SWAT 2009 removed the fraction given by the plant's harvest index.
* Dead roots stay in the soil layers. SWAT 2009 placed all remaining biomass on the soil surface.
* The curve number is changed by a separate operation.

The harvest and kill inputs of SWAT 2009 (Table 6:1-4) correspond to these SWAT+ inputs:

| SWAT 2009 input | SWAT+ input |
| --- | --- |
| MONTH/DAY or HUSC | Month and day, or heat unit fraction, in the management schedule |
| MGT_OP = 5 | Harvest and kill operation in the management schedule, or harvest and kill action in a decision table |
| CNOP | Separate curve number operation |

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 6:1.4, Table 6:1-4, p. 359. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=386)
