# Leaching

The primary mechanism of phosphorus movement in the soil is by diffusion. Diffusion is the migration of ions over small distances ($1\text{–}2\ \text{mm}$) in the soil solution in response to a concentration gradient. The concentration gradient is created when plant roots remove soluble phosphorus from soil solution, depleting solution P in the root zone.

Due to the low mobility of phosphorus, only a small share of soluble P leaches with percolating water.

### Model Implementation

SWAT+ calculates the soluble phosphorus carried by surface runoff, percolation, and tile flow together, once a day for each hydrologic response unit (HRU). The equations are on the [Soluble Phosphorus Movement](../../section-4-erosion/nutrient-transport/soluble-phosphorus-movement.md) page.

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (1)</summary>

* **No leaching from the septic biozone layer:** In HRUs with a septic system, no phosphorus leaches from the biozone layer, either downward or into tile drains (from source reading).

</details>

### Changes from SWAT 2009

* Phosphorus can move downward from every soil layer, and into tile flow, instead of only from the top 10 mm into the first layer (SWAT 2009 Eq. 3:2.4.1).

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §3:2.4, pp. 216–217. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=240)
