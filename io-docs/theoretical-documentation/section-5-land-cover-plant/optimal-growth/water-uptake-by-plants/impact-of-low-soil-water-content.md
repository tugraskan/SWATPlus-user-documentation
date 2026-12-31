# Impact of Low Soil Water Content

If upper layers in the soil profile do not contain enough water to meet the potential water uptake calculated with equation 5:2.2.2, users may allow lower layers to compensate. The plant uptake compensation factor can range from 0.01 to 1.00 and is set by the user. As the factor approaches 1.0, the model allows more of the water uptake demand to be met by lower layers in the soil. As it approaches 0.0, the model allows less variation from the [depth distribution of uptake](README.md) to take place. The compensation equation is given with [Actual Water Uptake](actual-water-uptake.md).

As the water content of the soil decreases, the water in the soil is held more and more tightly by the soil particles and it becomes increasingly difficult for the plant to extract water from the soil. SWAT+ does not reduce potential uptake to represent this. A soil layer can supply water to plants until it reaches the wilting point.

### Model Implementation

* The compensation factor is [epco](../../../../introduction-1/hydrology/hydrology.hyd/epco.md) in [hydrology.hyd](../../../../introduction-1/hydrology/hydrology.hyd/README.md).
* Uptake from a layer is limited only by the water that layer holds above the wilting point.
* When salts are simulated and salt effects on plants are switched on, the salinity of the root-zone soil water is checked during uptake. The most saline layer sets the plant's [salinity stress](../../actual-growth/growth-constraints/salinity-stress.md), which reduces growth but not the water taken up.

### Changes from SWAT 2009

* Potential uptake is no longer reduced when a layer's water content falls below 25% of its available water capacity, so SWAT 2009 equations 5:2.2.4 to 5:2.2.6 are not used.
* Salinity stress is evaluated during water uptake.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 5:2.2.1, Equations 5:2.2.3–5:2.2.6, pp. 327–329. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=353)
