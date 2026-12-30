# Potential Growth

Plant growth is modeled by simulating leaf area development, light interception and conversion of intercepted light into biomass assuming a plant species-specific radiation-use efficiency.

The pages of this subchapter cover:

* [Biomass Production](biomass-production/README.md)
* [Canopy Cover and Height](canopy-cover-and-height.md)
* [Leaf Senescence](leaf-senescence.md)
* [Root Development](root-development.md)
* [Maturity](maturity.md)

### Model Implementation

For each plant that is growing and not dormant, SWAT+ calculates the day's biomass, then root depth and root mass, leaf area and canopy height, leaf senescence, and seed growth, and finally divides the new biomass among leaf, stem, seed, and root.

* Biomass is added only until the plant reaches maturity.
* The biomass calculation applies the growth stresses in the same step as the potential growth.
* New leaf area is reduced by water stress.
* In a mixed community, each plant's new leaf area is scaled by its share of the total canopy height. The share uses canopy height alone, which appears to be a coding error.

### Changes from SWAT 2009

* Leaf area growth is reduced by water stress only, instead of by the overall plant growth factor.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 5:2.1, p. 317. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=343)
