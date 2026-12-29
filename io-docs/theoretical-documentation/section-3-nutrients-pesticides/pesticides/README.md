# Pesticides

One of the primary purposes of tillage and harvesting practices in early farming systems was to remove as much plant residue from the field as possible so that pests had no food source to sustain them until the next growing season. As research linked erosion to lack of soil cover, farmers began to perform fewer tillage operations and altered harvesting methods to leave more residue. As mechanical methods of pest control were minimized or eliminated, chemical methods of pest control began to assume a key role in the management of unwanted organisms.

Pesticides are toxic by design, and there is a natural concern about the impact of their presence in the environment on human health and environmental quality. The fate and transport of a pesticide are governed by properties such as solubility in water, volatility and ease of degradation. The algorithms in SWAT+ used to model pesticide movement and fate are adapted from GLEAMS (Leonard et al., 1987).

Pesticide may be aerially applied to an HRU with some fraction intercepted by plant foliage and some fraction reaching the soil. Pesticide may also be incorporated into the soil through tillage. SWAT+ monitors pesticide amounts on the foliage of each plant growing in the HRU and in every soil layer. Figure 3:3-1 shows the potential pathways and processes simulated in SWAT+.

![Pathways of pesticide movement and degradation](../../../.gitbook/assets/pest1.jpg)

Several pesticides can be simulated at once. Each is tracked as a separate mass (kg/ha) on the foliage of each plant and in each soil layer. A parent pesticide can also generate daughter pesticides (metabolites). A metabolite is itself one of the simulated pesticides, so it has its own foliar and soil mass, its own half-life and its own transport and wash-off behavior.

Each day the pesticide processes act in the following order within the land-phase calculations: [wash-off](wash-off.md) from foliage onto the soil surface, [uptake by plants](plant-uptake.md), [degradation](degradation.md) on foliage and in the soil layers, [leaching](leaching.md) through the soil profile, and transport with surface runoff and sediment (Section 4, [Pesticide Transport](../../section-4-erosion/pesticide-transport/README.md)). At the end of the day the layer masses are added to give the total pesticide mass in the soil profile.

### Model Implementation

SWAT+ simulates the pesticides listed in [constituents.cs](../../../introduction-1/constituents/constituents.cs.md), each day in every hydrologic response unit (HRU). Their properties come from [pesticide.pes](../../../introduction-1/databases/pesticide.pes/README.md), metabolite links from [pest_metabolite.pes](../../../introduction-1/databases/pest_metabolite.pes/README.md), and applications from the management schedule and decision tables. In an HRU with several plants, the reported amounts on and in plants and the reported wash-off cover only the last plant, although each plant's own amounts are simulated correctly. A starting amount of pesticide on plants, given in [pest_hru.ini](../../../introduction-1/initialization/pest_hru.ini/README.md), is currently not placed on the plants; only the starting soil amounts are used.

### Changes from SWAT 2009

* Pesticide on and inside plants is tracked for each plant in the community instead of as one amount for the HRU.
* Plant roots can take up pesticide from the soil.
* Degradation can produce metabolites, which are simulated as pesticides in their own right.

### Related literature

* Leonard, R. A., and R. D. Wauchope. (1980). Chapter 5: The pesticide submodel. In W. G. Knisel (ed.), *CREAMS: A field-scale model for chemicals, runoff, and erosion from agricultural management systems* (Conservation Research Report No. 26, pp. 88–112). U.S. Department of Agriculture.
* Leonard, R. A., W. G. Knisel, and D. A. Still. (1987). GLEAMS: Groundwater loading effects of agricultural management systems. *Transactions of the ASAE*, 30, 1403–1418.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §3:3, pp. 221–225. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=245)
