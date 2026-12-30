# Section 7: Main Channel Processes

<figure><img src="../../.gitbook/assets/image (4).png" alt="Puzzle pieces showing a canyon waterfall, rapids, a river between cliffs and a wide waterfall"><figcaption></figcaption></figure>

Flow in a watershed is classified as overland or channelized. The main difference is that channelized flow accounts for water storage and its effect on flow rates. A reach connects upstream channels and the surrounding landscape to the next part of the river network. Its water level changes with the balance of inflow, outflow, and exchange with the surroundings. Water held in the channel or on the floodplain can delay downstream flow and reduce a flood peak.

Higher flows can erode the bed and banks, and sediment can settle when flow slows or spreads across the floodplain. Dissolved substances travel with the water, while sediment can carry attached constituents. Water temperature, residence time, and exchange with the bed affect how constituents change along a reach.

This section covers:

* [Water Routing](water-routing/README.md)
* [Sediment Routing](sediment-routing/README.md)
* [In-Stream Nutrient Processes](in-stream-nutrient-processes/README.md)
* [In-Stream Pesticide Transformations](in-stream-pesticide-transformations/README.md)
* [Bacteria Routing](bacteria-routing/README.md)
* [Heavy Metal Routing](heavy-metal-routing.md)

### Model Implementation

SWAT+ routes water through each channel reach as a separate object, described in [channel-lte.cha](../../introduction-1/channels/channel-lte.cha/README.md). A reach 1 m long or shorter passes its inflow through unchanged.

* The [rte\_cha](../../introduction-1/basin-1/codes.bsn/rte_cha.md) setting in [codes.bsn](../../introduction-1/basin-1/codes.bsn/README.md) selects Variable Storage routing (the default) or Muskingum routing. Seepage and evaporation are then taken from the water left in the channel.
* On days with inflow, SWAT+ adds rain falling on the channel, estimates bank erosion and deposition, and traps sediment on the floodplain during high flows. Floodplain water can fill wetlands linked in [chan-surf.lin](../../introduction-1/connectivity/chan_surf.lin.md). Bed erosion is calculated but not added to the sediment load.
* A reach can receive groundwater from aquifers linked in [aqu\_cha.lin](../../introduction-1/connectivity/aqu_cha.lin.md). Exchange with [gridded groundwater](../../introduction-1/basin-1/codes.bsn/gwflow.md) is calculated, but routing overwrites its effect on channel storage while the reach holds water.
* In-stream nutrient calculations follow QUAL2E, and the [qual2e](../../introduction-1/basin-1/codes.bsn/qual2e.md) setting adds a simplified transfer between inorganic and organic forms. On days with inflow, outgoing nutrient loads are calculated from that day's inflow, not from the nutrients held in channel storage.
* Pesticides listed in [constituents.cs](../../introduction-1/constituents/constituents.cs.md) are routed. Pathogens and heavy metals entering a routed reach are not passed downstream.

### Changes from SWAT 2009

* Reaches are spatial objects with explicit connections, instead of one main channel in each subbasin.
* Reaches can send overbank water to linked floodplain wetlands.
* Erosion does not change channel width, depth, or slope during a run. SWAT 2009 could simulate downcutting and widening.
* Channel sediment is estimated from bank erosion and deposition, without a sediment transport capacity limit.

### Related literature

* Bieger, K., J. G. Arnold, H. Rathjens, M. J. White, D. D. Bosch, P. M. Allen, M. Volk, and R. Srinivasan. (2017). Introduction to SWAT+, a completely restructured version of the Soil and Water Assessment Tool. *Journal of the American Water Resources Association* 53(1):115–130. [DOI](https://doi.org/10.1111/1752-1688.12482)
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7 introduction, p. 427. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=455)
