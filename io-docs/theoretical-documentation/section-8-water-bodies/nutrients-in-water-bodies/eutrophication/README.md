# Eutrophication

Under favorable conditions of light and temperature, excess amounts of nutrients in water can increase the growth of algae and other plants. The result of this growth is an increase in the rate of eutrophication, which is a natural ecological process of change from a nutrient-poor to a nutrient-rich environment. Eutrophication is defined as the process by which a body of water becomes enriched in dissolved nutrients (as phosphates) that stimulate the growth of aquatic plant life, usually resulting in the depletion of dissolved oxygen (Merriam-Webster, Inc., 1996).

Nutrient enrichment of moving waters and lakes is a normal result of soil weathering and erosion processes. The gradual evolution of Ice Age lakes into marshes and, eventually, organic soils is a result of eutrophication. However, this process can be accelerated by the discharge of wastes containing high levels of nutrients into lakes or rivers. One example of this is Lake Erie, which is estimated to have aged the equivalent of 150 natural years in a 15-year span of accelerated eutrophication.

Excessive plant growth caused by accelerated eutrophication can lead to stagnation of the water. The stagnation is caused by an increased biological oxygen demand created by decaying plant remains. The result of this increased oxygen demand is a tendency toward anaerobic conditions and the inability of the water body to support fish and other aerobic organisms.

Nitrogen, carbon, and phosphorus are essential to the growth of aquatic biota. Due to the difficulty of controlling the exchange of nitrogen and carbon between the atmosphere and water and fixation of atmospheric nitrogen by some blue-green algae, attempts to mitigate eutrophication have focused on phosphorus inputs. In freshwater systems, phosphorus is often the limiting element. By controlling phosphorus loading, accelerated eutrophication of lake waters can be reduced.

In systems where phosphorus is the primary, controllable limiting nutrient of water body eutrophication, the amount of phosphorus present in the water body can be used to estimate the amount of eutrophication present in the water body.

- [Phosphorus/Chlorophyll a Correlations](phosphorus-chlorophyll-a-correlations.md) describes how SWAT+ handles chlorophyll-a relative to the legacy phosphorus–chlorophyll-a correlation.

### Model Implementation

SWAT+ does not currently run the empirical phosphorus–chlorophyll-a or Secchi-disk depth correlations. In the shared water-body nutrient routine, the empirical chlorophyll-a formula is commented out and replaced by a constant concentration placeholder scaled by water volume whenever total phosphorus concentration exceeds a minimal threshold. The two columns in [nutrients.res](../../../../introduction-1/reservoirs/nutrients.res/README.md) historically named for chlorophyll-a and Secchi depth instead supply soluble nitrogen and phosphorus loss rates, and Secchi-disk depth is not computed.

### Changes from SWAT 2009

- SWAT 2009 estimated water-body trophic state using empirical phosphorus–chlorophyll-a and chlorophyll-a–Secchi-depth correlations with reservoir-specific calibration multipliers.
- SWAT+ repurposes those nutrient multiplier slots as soluble nitrogen and phosphorus loss rates and omits Secchi-disk depth calculations.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §8:3.3, pp. 544–545. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=573)
- Merriam-Webster, Inc. (1996). *Merriam-Webster's Collegiate Dictionary*, 10th ed. Merriam-Webster, Inc., Springfield, MA.
