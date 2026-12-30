# Section 8: Water Bodies

<figure><img src="../../.gitbook/assets/image (5).png" alt="A marsh, a prairie pond, a lake below a rock bluff, and a duck on calm water"><figcaption></figcaption></figure>

Impoundments change when water moves downstream and what it carries. As storage fills during an inflow event, it can reduce the downstream flood peak. Water held in storage may be released later, evaporate, or seep through the bed. Slower flow gives suspended sediment time to settle and allows nutrients and other constituents to be retained or transformed.

**Reservoirs** are separate objects in the routing network, often placed on a channel. They receive water from upstream objects and release it downstream. Principal and emergency storage describe the pool at two operating levels, and release rules determine how fast it drains.

**Ponds, wetlands, and rice paddies** store water within a hydrologic response unit (HRU). Their supply can include routed surface run-on, direct rainfall, irrigation, and overbank flow from a connected channel. Ponded water exchanges with the underlying soil. An outlet such as a paddy weir controls when that storage can spill.

- [Impoundment Water Routing](impoundment-water-routing/README.md) introduces daily conservation of water and links to the separate reservoir and wetland balances.
- [Sediment in Water Bodies](sediment-in-water-bodies/README.md) describes the sediment budget, settling, and export.
- [Nutrients in Water Bodies](nutrients-in-water-bodies/README.md) describes nitrogen and phosphorus retention and transformation.
- [Pesticides in Water Bodies](pesticides-in-water-bodies/README.md) describes partitioning, degradation, and exchanges between water and bed sediment.
- [Bacteria in Water Bodies](bacteria-in-water-bodies/README.md) presents the die-off equations for stored water.

### Model Implementation

SWAT+ represents an impoundment in one of two ways. A reservoir is its own object, joined to others through the connection files, with its properties taken from [reservoir.res](../../introduction-1/reservoirs/reservoir.res/README.md). It can also stand for an off-channel farm pond, provided some object sends flow to it. A wetland, pond, or paddy within a field is a surface store belonging to an HRU: the [surf_stor](../../introduction-1/hydrologic-response-units/hru-data.hru/surf_stor.md) column of hru-data.hru names a record in [wetland.wet](../../introduction-1/wetlands/wetland.wet/README.md).

Reservoirs and HRU stores share the sediment and nutrient calculations. Pesticide processes are simulated in reservoirs only. Bacteria die-off is not simulated in either.

### Changes from SWAT 2009

- SWAT 2009 had four water-body types: ponds, wetlands, depressions/potholes, and reservoirs. SWAT+ has reservoir objects and HRU surface stores, with no separate pond or pothole type.
- SWAT 2009 fed each pond or wetland from a set fraction of its subbasin. SWAT+ attaches the store to an HRU and fills it from what reaches that HRU.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report 406. Section 8 introduction (unnumbered divider page) and Chapter 8:1 introduction, p. 514. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=542)
