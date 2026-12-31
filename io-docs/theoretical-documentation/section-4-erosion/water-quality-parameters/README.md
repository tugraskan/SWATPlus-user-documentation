# Water Quality Parameters

In addition to sediment, nutrients, pesticides, and pathogens, SWAT+ calculates the amount of algae (represented by chlorophyll a), dissolved oxygen, and carbonaceous biological oxygen demand (CBOD) entering the main channel from land areas. Loadings of these three parameters affect primary production, biochemical oxygen consumption, and aquatic habitat conditions in receiving streams. In earlier versions of SWAT, calculation of these loadings was optional because the algorithms were based on limited field data.

The pages in this chapter cover:

* [Algae](algae.md) — chlorophyll a proxy for algal biomass in surface outflow.
* [Carbonaceous Biological Oxygen Demand](carbonaceous-biological-oxygen-demand/README.md) — organic-carbon-based CBOD in surface outflow and its [Enrichment Ratio](carbonaceous-biological-oxygen-demand/enrichment-ratio.md).
* [Dissolved Oxygen](dissolved-oxygen/README.md) — dissolved oxygen concentration in surface outflow and [Oxygen Saturation Concentration](dissolved-oxygen/oxygen-saturation-concentration.md).

### Model Implementation

At the end of each daily hydrologic response unit (HRU) step, after runoff and lag routing complete, SWAT+ unconditionally calculates landscape chlorophyll a, carbonaceous biological oxygen demand, and dissolved oxygen whenever daily HRU water yield exceeds a small threshold (0.0001 mm), and resets all three values to zero otherwise. It then writes them into the HRU surface outflow hydrograph slot.

In the current source code, several scaling and proxy discrepancies affect these outputs: chlorophyll a uses surface nitrogen rather than phosphorus and a factor of 0.1 rather than 0.01 (and is multiplied by HRU area rather than flow volume when packed into the outflow hydrograph); CBOD divides by an extra factor of 10,000 and normalizes by total water yield rather than surface runoff; and both CBOD and dissolved oxygen undergo an additional concentration-scaling factor when packed into the surface hydrograph. Details are documented on the individual process pages linked above.

### Changes from SWAT 2009

* Runs the landscape chlorophyll a, CBOD, and dissolved oxygen calculations unconditionally on every HRU and simulation day whenever total water yield exceeds 0.0001 mm, rather than treating them as optional.
* Adds a coupled soil-carbon option supplying eroded organic carbon to the CBOD calculation under dynamic carbon cycling.
* Replaces the exponential runoff-rate chlorophyll a proxy and overland travel-time oxygen subtraction with simplified daily expressions, while retaining the equilibrium dissolved oxygen saturation polynomial.

### Related literature

* American Public Health Association. (1985). *Standard methods for the examination of water and wastewater* (16th ed.). American Public Health Association, Inc.
* Cluis, D., P. Couture, R. Bégin, and S. A. Visser. (1988). Potential eutrophication assessment in rivers; relationship between produced and exported loads. *Schweizerische Zeitschrift für Hydrologie*, 50, 166–181.
* Menzel, R. G. (1980). Enrichment ratios for water quality modeling. In W. G. Knisel (Ed.), *CREAMS: A field scale model for chemicals, runoff, and erosion from agricultural management systems* (pp. 486–492). USDA Conservation Research Report No. 26.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:5, p. 298. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=323)
* Stefan, H. G., and E. B. Preud'homme. (1993). Stream temperature estimation from air temperature. *Water Resources Bulletin*, 29(1), 27–45.
* Thomann, R. V., and J. A. Mueller. (1987). *Principles of surface water quality modeling and control*. Harper & Row Publishers, New York.
