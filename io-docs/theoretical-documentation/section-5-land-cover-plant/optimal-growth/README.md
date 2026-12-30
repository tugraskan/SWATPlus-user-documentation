# Optimal Growth

For each day of simulation, potential plant growth, i.e. plant growth under ideal growing conditions, is calculated. Ideal growing conditions consist of adequate water and nutrient supply and a favorable climate. Differences in growth between plant species are defined by the parameters contained in the plant growth database.

This chapter covers:

* [Potential Growth](potential-growth/README.md): biomass production, canopy cover and height, root development, and maturity
* [Water Uptake by Plants](water-uptake-by-plants/README.md)
* [Nutrient Uptake by Plants](nutrient-uptake-by-plants/README.md), including nitrogen fixation
* [Crop Yield](crop-yield.md)

How stresses reduce potential growth is covered in [Chapter 5:3](../actual-growth/README.md).

### Model Implementation

SWAT+ calculates growth each day for every plant in an HRU's plant community, using the species parameters in [plants.plt](../../../introduction-1/databases/plants.plt/README.md). The community is defined in [plant.ini](../../../introduction-1/landuse-and-management/plant.ini/README.md).

* Leaf area and plant mass are summed over the community, and the tallest plant sets the community canopy height.
* The potential water use of the community is divided among its plants in proportion to their leaf area. Water uptake is calculated before the day's growth.
* Each plant intercepts solar radiation according to its own leaf area. In a mixed community, the only competition for light is that each plant's new leaf area is scaled by its share of the total canopy height.
* Nutrient uptake is calculated as part of the daily growth step.

### Changes from SWAT 2009

* Growth is calculated for several plants in one HRU instead of one.
* Potential water use is shared among plants by leaf area.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 5, Chapter 2 introduction, p. 316. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=342)
