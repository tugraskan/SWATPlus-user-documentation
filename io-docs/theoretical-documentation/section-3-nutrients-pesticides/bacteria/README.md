# Bacteria

Contamination of drinking water by pathogenic organisms is a major environmental concern. Similar to water pollution by excess nutrients, water pollution by microbial pathogens can be caused by point and nonpoint sources. Point source contamination normally results from direct entry of wastewater from municipal or water treatment systems into a drinking water supply. Nonpoint sources are harder to identify because they can originate from animal production units, land application of manure, and wildlife.

Agronomic practices that use animal manures contaminated with pathogenic or parasitic organisms appear to be the major source of nonpoint contamination in watersheds. In recent years, a concentration of animal feeding operations has occurred in the cattle, swine and poultry production industries. These operations generate substantial amounts of manure that are normally applied raw to relatively limited land areas. Even though manure is a beneficial fertilizer and soil amendment, high rates of raw manure increase the risk of surface or groundwater contamination by excess nutrients and by pathogenic organisms such as Cryptosporidium, Salmonella, or Escherichia coli O157:H7.

Fecal coliforms (generic forms of bacteria) have customarily been used as indicators of potential pathogen contamination for both monitoring and modeling purposes (Baudart et al., 2000; Hunter et al., 2000; Pasquarell and Boyer, 1995; Walker et al., 1990; Stoddard et al., 1998; Moore et al., 1988). However, recent studies have documented waterborne disease outbreaks caused by Cryptosporidium, Norwalk and hepatitis A viruses, and Salmonella despite acceptably low levels of indicator bacteria (Field et al., 1996).

Three daily processes act on the land-phase pathogen pools, each described on its own page:

* [Wash-off](wash-off.md) moves bacteria from foliage to the soil surface layer on rainy days.
* [Leaching](leaching.md) moves bacteria from the surface layer into the soil profile.
* [Die-off and re-growth](bacteria-die-off-re-growth.md) applies first-order decay or growth to the foliage and surface soil pools.

Transport of pathogens in surface runoff and with sediment, and their delivery to streams, is covered in [Bacteria Transport](../../section-4-erosion/bacteria-transport/README.md).

### Model Implementation

SWAT+ simulates the pathogens listed in [constituents.cs](../../../introduction-1/constituents/constituents.cs.md), each day in every hydrologic response unit (HRU). Their properties come from [pathogens.pth](../../../introduction-1/databases/pathogens.pth/README.md), and their starting amounts in the soil from [path_hru.ini](../../../introduction-1/initialization/path_hru.ini/README.md). Each day they are leached first, then carried off by runoff, and then washed off foliage and subjected to die-off and re-growth.

The current code has these limits:

* Fertilizer and manure applications add no pathogens to the HRU, so only the starting amounts are simulated. The starting amount on foliage is not placed on the plants either.
* All pathogens in an HRU use the same set of properties.
* All pathogen left in the surface soil after leaching is removed as surface runoff load every day, whether or not there is runoff.

### Changes from SWAT 2009

* A user-defined list of pathogens replaces the two fixed populations (less persistent and persistent).
* Each pathogen has one amount on the foliage of each plant and one in the surface soil layer, without separate dissolved and sorbed amounts for die-off.

### Related literature

* Baudart, J., J. Grabulos, J.-P. Barusseau, and P. Lebaron. (2000). *Salmonella* spp. and fecal coliform loads in coastal waters from a point vs. nonpoint source of pollution. *Journal of Environmental Quality*, 29(1), 241–250.
* Field, R., M. Borst, M. Stinson, C. Fan, J. Perdek, D. Sullivan, and T. O'Connor. (1996). *Risk Management Research Plan for Wet Weather Flows*. EPA/600/R-96/140, U.S. Environmental Protection Agency, Cincinnati, OH.
* Hunter, C., J. Perkins, J. Tranter, and P. Hardwick. (2000). Fecal bacteria in the waters of an upland area in Derbyshire, England: The influence of agricultural land use. *Journal of Environmental Quality*, 29(4), 1253–1261.
* Moore, J. A., J. D. Smyth, E. S. Baker, and J. R. Miner. (1988). *Evaluating coliform concentrations in runoff from various animal waste management systems*. Special Report 817, Department of Agricultural Engineering, Oregon State University, Corvallis, OR.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §3:4, pp. 227–236. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=251)
* Pasquarell, G. C., and D. G. Boyer. (1995). Agricultural impacts on bacterial water quality in karst groundwater. *Journal of Environmental Quality*, 24(5), 959–969.
* Stoddard, C. S., M. S. Coyne, and J. H. Grove. (1998). Fecal bacteria survival and infiltration through a shallow agricultural soil: Timing and tillage effects. *Journal of Environmental Quality*, 27(6), 1516–1523.
* Walker, S. E., S. Mostaghimi, T. A. Dillaha, and F. E. Woeste. (1990). Modeling animal waste management practices: Impacts on bacteria levels in runoff from agricultural lands. *Transactions of the ASAE*, 33(3), 807–817.
