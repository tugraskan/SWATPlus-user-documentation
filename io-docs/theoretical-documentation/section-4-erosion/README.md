# Section 4: Erosion

<figure><img src="../../.gitbook/assets/image (1).png" alt="Four jigsaw-puzzle panels showing a sandy embankment, contoured farmland with green buffer strips, an eroded reddish field with rills, and a river under a cloudy sky"><figcaption></figcaption></figure>

Transport of sediment, nutrients, pesticides, and bacteria from land areas to water bodies is a consequence of weathering that acts on landforms. Soil and water conservation planning requires knowledge of the relations between factors that cause loss of soil and water and those that help to reduce such losses.

The chapters of this section cover the erosion of upland soil and the materials that move with runoff and sediment:

* [Chapter 4:1 Sediment](sediment/README.md): soil loss equations and their factors, snow cover, runoff lag, and sediment in subsurface flow.
* [Chapter 4:2 Nutrient Transport](nutrient-transport/README.md): nitrate, organic nitrogen, and soluble and sediment-attached phosphorus.
* [Chapter 4:3 Pesticide Transport](pesticide-transport/README.md): soluble and sediment-attached pesticides.
* [Chapter 4:4 Bacteria Transport](bacteria-transport/README.md): bacteria in runoff and attached to sediment.
* [Chapter 4:5 Water Quality Parameters](water-quality-parameters/README.md): algae, carbonaceous biological oxygen demand, and dissolved oxygen.

Transformations of these materials in the soil are covered in [Section 3: Nutrients/Pesticides](../section-3-nutrients-pesticides/README.md). Erosion and transport within channels are covered in [Section 7: Main Channel Processes](../section-7-main-channel-processes/README.md).

### Model Implementation

SWAT+ calculates these loads daily for each hydrologic response unit (HRU). Sediment yield on days with surface runoff comes from the Modified Universal Soil Loss Equation (MUSLE). Soil loss from the original equation (USLE) is calculated for comparison only.

* Only the pesticides and pathogens listed in [constituents.cs](../../introduction-1/constituents/constituents.cs.md) are simulated. Pathogens are tracked within the HRU and are not passed on to channels or other objects.
* The [carbon](../../introduction-1/basin-1/codes.bsn/carbon.md) setting in [codes.bsn](../../introduction-1/basin-1/codes.bsn/README.md) selects how organic nitrogen carried by sediment is calculated.
* Sediment and nutrient loads can be reduced at the end of the day's calculations by practices defined in [filterstrip.str](../../introduction-1/structural-practices/filterstrip.str/README.md), [grassedww.str](../../introduction-1/structural-practices/grassedww.str/README.md), and [bmpuser.str](../../introduction-1/structural-practices/bmpuser.str/README.md).
* An HRU with a wetland, pond, or paddy skips the field erosion calculation. Its surface sediment load comes from the water released by that store.
* Simplified HRUs calculate sediment with fixed MUSLE factors and do not simulate the other loads.

### Changes from SWAT 2009

* The cover and management factor is calculated from the residue and aboveground biomass of every plant in the HRU, instead of from surface residue and a minimum factor for one land cover.
* Tile drainage is added as a pathway for nitrate, soluble phosphorus, and pesticides.
* Sediment in subsurface flow is calculated for lateral and tile flow, instead of lateral and groundwater flow.
* Organic nitrogen carried by sediment can be calculated together with organic carbon when the dynamic carbon model is selected.
* Algae, carbonaceous biological oxygen demand, and dissolved oxygen loadings are always calculated. They were optional in SWAT 2009.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 4 introduction (unnumbered divider page). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=275)
