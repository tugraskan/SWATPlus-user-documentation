# Nutrient Reduction Models

Vegetative filter strips retain nutrients when sediment settles, when runoff infiltrates, and when nutrients are adsorbed onto vegetation, surface residues or soil. The regressions use field observations to estimate nutrient retention from either sediment or runoff reduction. Sediment reduction predicts retention of organic nitrogen and particulate phosphorus. Runoff reduction predicts retention of surface runoff nitrate and soluble phosphorus.

The model evaluates each regression for the lightly loaded and concentrated segments. The two estimates are weighted by the drainage area of each segment, and the channelized bypass contributes no removal. [VFS SWAT+ Model Structure](../vfs-model-structure.md) gives the weighting equation.

### Changes from SWAT 2009

The original regressions already applied the total nitrogen fit to particulate nitrogen and the total phosphorus fit to particulate phosphorus. SWAT+ retains that division, with separate calculations for nitrate and soluble phosphorus in surface runoff.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:5.1.3. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- White MJ and Arnold JG. 2009. Development of a simplistic vegetative filter strip model for sediment and nutrient retention at the field scale. _Hydrol. Process._ 23, 1602-1616.
- Barfield BJ, Blevins RL, Fogle AW, Madison CE, Inamdar S, Carey DI, Evangelou VP. 1998. Water quality impacts of natural filter strips in karst areas. _Transactions of the ASAE_ 41(2): 371-381.
