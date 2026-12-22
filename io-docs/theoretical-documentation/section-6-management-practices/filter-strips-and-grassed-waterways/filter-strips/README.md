# Filter Strips

A vegetative filter strip intercepts runoff from an upslope drainage area. Vegetation slows the flow and promotes settling, while infiltration influences the transport of dissolved constituents. A given runoff volume produces deeper loading when it spreads over a smaller strip area. The model divides the strip into a broad section occupying 90% of its area and a heavily loaded section occupying the remaining 10%. A fully channelized share of the concentrated flow bypasses treatment.

Runoff is assumed to be generated uniformly across the contributing field, so the fraction of runoff assigned to each segment is also the fraction of field area that contributes to it. [VFS SWAT+ Model Structure](vfs-model-structure.md) gives the area ratio of each segment and the weighting of their removal efficiencies.

The two segments receive separate runoff and sediment loadings. Their estimated removal efficiencies are weighted by each segment's contributing area over the whole field, so the bypass contributes zero removal. See [Empirical Model Development](empirical-model-development.md), the [Sediment Reduction Model](sediment-reduction-model.md), and [Nutrient Reduction Models](nutrient-reduction-models/README.md).

### Changes from SWAT 2009

The original two-segment ratios and weighted retention are still used. The activation flag and the three area and flow controls now come from the named structural record. Both versions use calculated runoff retention to estimate constituent retention and continue routing the water.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:5.1. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- White MJ and Arnold JG. 2009. Development of a simplistic vegetative filter strip model for sediment and nutrient retention at the field scale. _Hydrol. Process._ 23, 1602-1616.
