# In-Stream Nutrient Processes

Parameters which affect water quality and can be considered pollution indicators include nutrients, total solids, biological oxygen demand, nitrates, and microorganisms (Loehr, 1970; Paine, 1973). Parameters of secondary importance include odor, taste, and turbidity (Azevedo and Stout, 1974).

The SWAT+ in-stream water quality algorithms incorporate constituent interactions and relationships used in the QUAL2E model (Brown and Barnwell, 1987). The documentation provided in this chapter has been taken from Brown and Barnwell (1987).

This chapter covers:

* [Algae](algae/README.md)
* [Nitrogen Cycle](nitrogen-cycle/README.md)
* [Phosphorus Cycle](phosphorus-cycle/README.md)
* [Carbonaceous Biological Oxygen Demand](carbonaceous-biological-oxygen-demand.md)
* [Oxygen](oxygen/README.md)

### Model Implementation

SWAT+ runs its in-stream water quality calculations on each day with inflow to a routed reach. Rate coefficients come from [nutrients.cha](../../../introduction-1/channels/nutrients.cha/README.md), and water temperature for these calculations is estimated from air temperature.

* In the current calculations, most QUAL2E reaction steps return their input unchanged. Algae, carbonaceous biological oxygen demand, organic nitrogen, ammonia, nitrite, nitrate, dissolved oxygen, and organic phosphorus do not change through reaction. Dissolved phosphorus still changes, sediment releases ammonia, and some concentrations are held within set limits.
* Outgoing nutrient loads are calculated from that day's inflow, not from the nutrients held in channel storage.
* Setting [qual2e](../../../introduction-1/basin-1/codes.bsn/qual2e.md) to 1 in [codes.bsn](../../../introduction-1/basin-1/codes.bsn/README.md) applies a simplified transfer of nitrogen and phosphorus from inorganic to organic forms. It replaces the outgoing organic nitrogen, nitrate, sediment-bound phosphorus, and dissolved phosphorus with values calculated directly from the inflow.

### Changes from SWAT 2009

* The in-stream calculations have no on/off switch. SWAT 2009 could route nutrients without transforming them.
* An optional simplified nitrogen and phosphorus transfer has been added.

### Related literature

* Azevedo, J., and P. R. Stout. (1974). *Farm Animal Manures: An Overview of Their Role in the Agricultural Environment*. Service Manual No. 44, University of California, Agricultural Experiment Station Extension.
* Brown, L. C., and T. O. Barnwell, Jr. (1987). *The Enhanced Stream Water Quality Models QUAL2E and QUAL2E-UNCAS: Documentation and User Manual*. EPA/600/3-87/007, U.S. Environmental Protection Agency, Athens, GA.
* Loehr, R. C. (1970). Drainage and pollution from beef cattle feedlots. *Journal of the Sanitary Engineering Division, American Society of Civil Engineers* 96(SA6):1295–1309.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:3 introduction, p. 467. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=495)
* Paine, M. D. (1973). *Confined Animals and Public Environment*. Great Plains Beef Cattle Feeding Handbook, GPE-7000, University of Nebraska Cooperative Extension Service.
