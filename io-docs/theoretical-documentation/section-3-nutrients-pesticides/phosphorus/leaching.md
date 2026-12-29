# Leaching

Phosphorus moves in soil mainly by diffusion over distances of $1\text{–}2\ \text{mm}$ in the soil solution, driven by concentration gradients that plant roots create when they deplete solution P. Because soluble P is strongly retained by soil particles, it is far less mobile than nitrate, and very little reaches depth by percolation. SWAT+ therefore treats P loss from a layer in water as a small fraction of that layer's labile P, controlled by the water moving through the layer, the water it holds, the phosphorus percolation coefficient, and the layer bulk density.

The equation that SWAT 2009 gave here (a top-$10\ \text{mm}$ layer percolating into the first layer) is not used in SWAT+. Soluble P losses in surface runoff, percolation, and tile flow are all computed in one routine, and the governing equations belong to the soluble phosphorus transport chapter: see [Soluble Phosphorus Movement](../../section-4-erosion/nutrient-transport/soluble-phosphorus-movement.md).

### Model Implementation

SWAT+ calculates the soluble phosphorus carried by surface runoff, percolation, and tile flow together, once a day for each hydrologic response unit (HRU). The equations are on the [Soluble Phosphorus Movement](../../section-4-erosion/nutrient-transport/soluble-phosphorus-movement.md) page.

### Changes from SWAT 2009

* Phosphorus can move downward from every soil layer, and into tile flow, instead of only from the top 10 mm into the first layer (SWAT 2009 Eq. 3:2.4.1).

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §3:2.4, pp. 216–217. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=240)
