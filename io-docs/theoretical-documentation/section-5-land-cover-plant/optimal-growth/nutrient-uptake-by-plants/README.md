# Nutrient Uptake by Plants

SWAT+ simulates daily plant demand and soil uptake for nitrogen and phosphorus across each actively growing species in an HRU plant community. Daily optimal nutrient demands are evaluated first based on accumulated biomass and current phenological stage, and actual root-zone uptake is then extracted from soil nitrate and labile phosphorus pools alongside atmospheric nitrogen fixation for legumes.

Subchapters detail [Nitrogen Uptake](nitrogen-uptake/README.md), [Nitrogen Fixation](nitrogen-uptake/nitrogen-fixation.md), and [Phosphorus Uptake](phosphorus-uptake.md).

### Changes from SWAT 2009

SWAT+ sums nitrogen and phosphorus demand over the plant community before growing each plant. Uptake is not yet shared in proportion to demand when plants compete for a limited supply: the community supply ratio is applied inside each uptake routine, while the matching adjustment of plant demand is inactive.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §5:2.3. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
