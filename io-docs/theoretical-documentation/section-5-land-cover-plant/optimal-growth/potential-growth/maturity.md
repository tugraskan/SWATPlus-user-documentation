# Maturity

Plant maturity is reached when the fraction of potential heat units accumulated, $fr_{\text{PHU}}$, is equal to 1.00. Once maturity is reached, the plant stops producing new biomass and taking up nutrients. A plant that still has leaf area continues to take up water. The biomass of annuals remains stable until the plant is harvested or killed via a management operation, while perennials can still lose leaves.

### Model Implementation

The [fraction of potential heat units](canopy-cover-and-height.md) keeps rising after maturity, and SWAT+ treats a plant as mature once it passes 1. The species values named below are set in [plants.plt](../../../../introduction-1/databases/plants.plt/README.md).

* Biomass production, nitrogen and phosphorus uptake, and nitrogen fixation stop.
* Water uptake and transpiration continue while the plant has leaf area.
* Perennials continue to lose leaves after maturity.
* Dormancy sets the fraction of perennials and cool season annuals back to zero.

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (1)</summary>

* **Mature annuals keep their leaves:** The leaf area of annuals declines only while the fraction is between the [start of leaf decline](../../../../introduction-1/databases/plants.plt/untitled-10.md) and 1, and then keeps its last value. If leaf decline starts close to 1, a mature annual can keep most of its leaves and go on using water (from source reading).

</details>

### Changes from SWAT 2009

* A mature plant can continue to use water.

| SWAT 2009 variable | SWAT+ |
| --- | --- |
| EXT_COEF | ext_co |
| BIO_E | bm_e |
| CO2HI | co2_hi |
| BIOEHI | bm_e_hi |
| WAVP | ru_vpd |
| MAT_YRS | yrs_mat |
| BMX_TREES | bm_tree_max |
| PHU, HEAT UNITS | Calculated; see Heat Units |
| FRGRW1, FRGRW2 | frac_hu1, frac_hu2 |
| LAIMX1, LAIMX2 | lai_max1, lai_max2 |
| CHTMX | can_ht_max |
| BLAI | lai_pot |
| DLAI | hu_lai_decl |
| RDMX | rt_dp_max |
| SOL_ZMX | The depth of the deepest soil layer; see Root Development |

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 5:2.1.4, p. 325. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=351)
