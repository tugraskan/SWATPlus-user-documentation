# Section 4: Erosion

<figure><img src="../../.gitbook/assets/image (1).png" alt="Four jigsaw-puzzle panels showing a sandy embankment, contoured farmland with green buffer strips, an eroded reddish field with rills, and a river under a cloudy sky"><figcaption></figcaption></figure>

Transport of sediment, nutrients, pesticides, pathogens, and organic matter from land areas to water bodies is a consequence of weathering that acts on landforms, together with rainfall impact, surface runoff, and subsurface drainage. Soil and water conservation planning requires knowledge of the relations between factors that cause loss of soil and water and those that help to reduce such losses.

The following five chapters review the methodology used by SWAT+ to simulate erosion and upland constituent transport processes:

* [Chapter 4:1 Sediment](sediment/README.md) — Modified Universal Soil Loss Equation (MUSLE) and Universal Soil Loss Equation (USLE) sediment yield, soil erodibility ($K$), cover and management ($C$), support practice ($P$), topographic ($LS$), coarse fragment factor, rainfall erosivity ($EI_{30}$), snow-cover effects, surface runoff sediment lag, and sediment in lateral and tile flow.
* [Chapter 4:2 Nutrient Transport](nutrient-transport/README.md) — nitrate movement across surface runoff, tile drainage, lateral flow, and percolation; organic nitrogen in surface runoff; soluble phosphorus movement; sediment-attached organic and mineral phosphorus; enrichment ratios; and nutrient lag in surface runoff and lateral flow.
* [Chapter 4:3 Pesticide Transport](pesticide-transport/README.md) — solid-solution phase distribution ($K_p$, $K_{oc}$), soluble pesticide movement, sorbed pesticide transport, enrichment ratios, and pesticide lag in surface runoff and lateral flow.
* [Chapter 4:4 Bacteria Transport](bacteria-transport/README.md) — bacteria in surface runoff, bacteria attached to sediment in surface runoff, enrichment ratios, and bacteria lag in surface runoff.
* [Chapter 4:5 Water Quality Parameters](water-quality-parameters/README.md) — algae (chlorophyll a proxy), carbonaceous biological oxygen demand (CBOD), enrichment ratio, and dissolved oxygen including oxygen saturation concentration.

### Model Implementation

Each simulation day, for each hydrologic response unit (HRU) within the watershed network of [spatial objects](../../introduction/basin/spatial-objects.md), SWAT+ calculates rainfall erosivity and overland sediment yield using the cover and management factor, then simulates pesticide, organic nitrogen, sediment-attached phosphorus, nitrate, soluble phosphorus, and pathogen transport in surface runoff and subsurface pathways. It then adds sediment from lateral and tile flow, lags sediment and major nutrients through surface and subsurface storage, applies any configured edge-of-field or in-field conservation practices, computes daily landscape chlorophyll a, carbonaceous biological oxygen demand, and dissolved oxygen, and packs upland sediment, nutrient, pesticide, and water-quality outflows into the HRU hydrograph slots for downstream routing.

The static-carbon organic nitrogen routine runs under the static carbon option, and the coupled carbon and organic nitrogen routine runs under the Century-style carbon option. In the current source code, pesticide and pathogen transport are not passed through the surface or subsurface lag buffers, and outgoing HRU hydrographs carry zero pathogen load downstream. Additional implementation details and known source-code issues are documented on the corresponding chapter and process pages.

### Changes from SWAT 2009

* Expands Section 4 from three chapters (sediment, nutrient transport, and pesticide transport) to five by adding dedicated chapters for bacteria transport and landscape water quality parameters (chlorophyll a, carbonaceous biological oxygen demand, and dissolved oxygen).
* Replaces the single-species empirical cover and management factor equations with an exponential residue-and-biomass formulation summed across the plants in an HRU plant community.
* Adds a coupled carbon and organic nitrogen surface-runoff option alongside the static-carbon method, and adds explicit subsurface tile-drainage pathways for nitrate, labile phosphorus, and soluble pesticides.
* Packs daily HRU sediment, nutrient, pesticide, and water-quality outflows into separate surface, recharge, lateral, and tile hydrograph slots for routing across interconnected spatial objects rather than subbasin reaches.

### Related literature

* Arnold, J. G., R. Srinivasan, R. S. Muttiah, and J. R. Williams. (1998). Large area hydrologic modeling and assessment: Part I. Model development. *Journal of the American Water Resources Association*, 34(1), 73–89. [DOI](https://doi.org/10.1111/j.1752-1688.1998.tb05961.x)
* Bieger, K., J. G. Arnold, H. Rathjens, M. J. White, D. D. Bosch, P. M. Allen, M. Volk, and R. Srinivasan. (2017). Introduction to SWAT+, a completely restructured version of the Soil and Water Assessment Tool. *Journal of the American Water Resources Association*, 53(1), 115–130. [DOI](https://doi.org/10.1111/1752-1688.12482)
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 4 (Erosion) divider page. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=275)
