# Nutrient Uptake by Plants

SWAT+ monitors plant uptake of nitrogen and phosphorus.

The pages of this subchapter cover:

* [Nitrogen Uptake](nitrogen-uptake/README.md), including [Nitrogen Fixation](nitrogen-uptake/nitrogen-fixation.md)
* [Phosphorus Uptake](phosphorus-uptake.md)

### Model Implementation

SWAT+ works out nutrient uptake daily for each growing plant in an HRU's plant community.

* The nitrogen and phosphorus demand of every plant is calculated first, from its biomass and stage of growth. The species values come from [plants.plt](../../../../introduction-1/databases/plants.plt/README.md).
* Uptake happens in each plant's daily growth step, until the plant reaches maturity. The demand is limited in relation to the day's potential growth.
* Plants take nitrate and labile phosphorus from the soil layers of the root zone. Legumes can also fix nitrogen.
* When the demand of the community is larger than the nitrate or phosphorus in the soil profile, each plant's demand is scaled by its share of the community demand.

### Changes from SWAT 2009

* Several plants in one HRU draw on the same soil nitrate and phosphorus.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 5:2.3, p. 330. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=356)
