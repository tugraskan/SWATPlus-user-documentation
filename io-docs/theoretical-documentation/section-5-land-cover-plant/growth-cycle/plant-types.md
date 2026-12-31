# Plant Types

SWAT+ categorizes plants by their life cycle and growing season. Nitrogen fixation and the way growth is triggered are set separately for each plant species, so any plant type can be a legume. The differences between the plant types, as modeled by SWAT+, are as follows:

1. **Warm season annual**
   * root depth varies during the growing season due to root growth
2. **Cold season annual**
   * root depth varies during the growing season due to root growth
   * fall-planted land covers go dormant when daylength is less than the threshold daylength
3. **Warm season and cold season annuals harvested below ground (tubers and roots)**
   * root depth varies during the growing season due to root growth
   * a large share of the plant mass is in the roots and harvested organs
4. **Perennial, including trees**
   * root depth increases with the age of the plant toward the maximum allowed for the plant species and soil
   * maximum leaf area, the leaf share of new growth, and nutrient content change with age relative to the number of years required for full development
   * the plant goes dormant when daylength is less than the threshold daylength, or, where growth depends on moisture, loses leaves in dry periods
5. **Herbaceous perennial**
   * the aboveground biomass dies back when the plant goes dormant

Legumes of any type simulate nitrogen fixation.

### Model Implementation

The type, growth trigger, and nitrogen fixation coefficient of each species are read from [plants.plt](../../../introduction-1/databases/plants.plt/README.md) as [plant type](../../../introduction-1/databases/plants.plt/untitled-21.md), [growth trigger](../../../introduction-1/databases/plants.plt/untitled-20.md), and [nitrogen fixation coefficient](../../../introduction-1/databases/plants.plt/nfix_co.md).

* Nitrogen fixation is simulated for any plant with a coefficient above zero.
* Trees are not a separate type. They are perennials, and their parameter values, such as years to maturity and maximum biomass, set them apart.
* Cold season annuals harvested below ground have no dormancy rule.
* Herbaceous perennials are only partly supported. The type is not among the documented input values, and apart from root depth and dormancy these plants are not handled as perennials. They also have no end-of-season leaf decline.
* The vegetation class in the database is read but not used.

### Changes from SWAT 2009

* Seven numbered classes are replaced by a plant type, a growth trigger, and a nitrogen fixation coefficient.
* Types for annuals harvested below ground are added.
* Perennial and tree root depth increases with age instead of always being at the maximum.

| SWAT 2009 land cover class | SWAT+ plant type | Nitrogen fixation |
| --- | --- | --- |
| 1. Warm season annual legume | Warm season annual | Yes |
| 2. Cold season annual legume | Cold season annual | Yes |
| 3. Perennial legume | Perennial | Yes |
| 4. Warm season annual | Warm season annual | No |
| 5. Cold season annual | Cold season annual | No |
| 6. Perennial | Perennial | No |
| 7. Trees | Perennial | No |

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 5:1.3, p. 312. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=338)
