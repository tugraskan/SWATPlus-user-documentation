# Harvest Index Override

SWAT 2009 allowed the user to specify a target harvest index in planting and harvest-only operations. The target was then used in place of the harvest index calculated by the model, and no adjustments for growth stage or water deficiency were made.

SWAT+ keeps a user-specified harvest index, but uses it only when cutting plants or removing residue.

### Model Implementation

The value is set for each harvest type in [harv.ops](../../../../introduction-1/management-practices/harv.ops/harv_idx.md). A planting operation takes no harvest index target.

| Harvest type | Effect of the specified harvest index |
| --- | --- |
| Biomass | The index, multiplied by the harvest efficiency, is the fraction of seed, leaf, and stem removed. |
| Tree and stripper, harvest only | Treated as biomass. |
| Tree, harvest and kill | Not used. The plant is killed without a harvest. |
| Stripper, harvest and kill | Not used. The harvest is treated as a grain harvest. |
| Residue | The index, multiplied by the harvest or operation efficiency, sets the fraction of surface residue removed, without going below the minimum to retain. |
| Grain, picker, tuber, and peanuts | Not used. The yield comes from the plant material that has accumulated during growth. |

No growth-stage or water-deficiency adjustment is applied to the specified value. A value of zero is not replaced by the calculated harvest index, so a cut or residue removal with zero removes nothing.

The full calculation is described under [Harvest Operation](../../../section-6-management-practices/general-management/harvest-operation.md). The calculated harvest index is described under [Crop Yield](../../optimal-growth/crop-yield.md).

### Changes from SWAT 2009

- There is one harvest index setting, held with the harvest type. The separate target in the planting operation is removed.
- It does not override the harvest index for grain or tuber harvests. SWAT 2009 equation 5:3.3.3 therefore does not apply to them.

### Related literature

- Neitsch, S.L., Arnold, J.G., Kiniry, J.R., and Williams, J.R. 2011. Soil and Water Assessment Tool Theoretical Documentation, Version 2009. Texas Water Resources Institute Technical Report No. 406, Texas A&M University System. §5:3.3.1, equation 5:3.3.3, pp. 351–352. [PDF](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=377)
