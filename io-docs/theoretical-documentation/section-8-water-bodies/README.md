# Section 8: Water Bodies

<figure><img src="../../.gitbook/assets/image (5).png" alt=""><figcaption></figcaption></figure>

Impoundments change when water moves downstream and what it carries. As storage fills during an inflow event, it can reduce the downstream flood peak. Water held in storage may be released later, evaporate, or seep through the bed. Slower flow gives suspended sediment time to settle and allows nutrients and other constituents to be retained or transformed.

**Reservoirs** occupy nodes in the channel network. They receive routed upstream hydrographs and release water to downstream objects. Principal and emergency storage describe the pool at two operating levels, and release rules determine how fast it drains.

**Ponds, wetlands, and rice paddies** store water within a hydrologic response unit (HRU). Their supply can include routed surface run-on, direct rainfall, irrigation, and overbank flow from a connected channel. Ponded water exchanges with the underlying soil. An outlet such as a paddy weir controls when that storage can spill.

- [Impoundment Water Routing](impoundment-water-routing/README.md) introduces daily conservation of water and links to the separate reservoir and wetland balances.
- [Sediment in Water Bodies](sediment-in-water-bodies/README.md) describes the sediment budget, settling, and export.
- [Nutrients in Water Bodies](nutrients-in-water-bodies/README.md) describes nitrogen and phosphorus retention and transformation.
- [Pesticides in Water Bodies](pesticides-in-water-bodies/README.md) describes partitioning, degradation, and exchanges between water and bed sediment.
- [Bacteria in Water Bodies](bacteria-in-water-bodies/README.md) documents historical water-body bacterial decay equations (currently unimplemented in SWAT+).

### Changes from SWAT 2009

SWAT 2009 placed reservoirs on the channel network and treated ponds and wetlands as off-channel stores receiving water from a fraction of a subbasin. SWAT+ retains the channel-network reservoirs and assigns local impoundments to individual HRUs. Routing links can bring water to those units from other objects, including a channel linked to its floodplain. Rice paddies use the HRU impoundment representation with field-scale irrigation and weir management.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report 406. Section 8 introduces the water-body processes. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=542)
