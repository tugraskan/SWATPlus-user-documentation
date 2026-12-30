# Sediment Routing

Sediment transport in a channel network depends on two processes, deposition and degradation, that operate at the same time in a reach. Sediment arrives from the landscape and from upstream reaches. Degradation or deposition in the channel depends on stream power, how exposed the banks and bed are to the erosive force of the flow, and the composition of the bank and bed material.

A reach can pass incoming sediment downstream, hold it suspended in stored water, or lose it to the floodplain. Flow can also erode the banks, and some of the fresh bank material settles again within the reach.

This chapter covers:

* [Overbank Flow and Floodplain Deposition](overbank-flow-and-floodplain-deposition.md)
* [Bank Erosion and Channel Deposition](bank-erosion-and-channel-deposition.md)
* [Potential Bed Incision](potential-bed-incision.md)
* [Sediment Routing in Stream Channels](sediment-routing-in-stream-channels/README.md)

### Model Implementation

On days with inflow to a reach longer than 1 m, SWAT+ estimates the peak flow and works out the sediment exchanges before routing the water. The suspended load is then stored and released with the water.

* During high flows, some sediment and particulate nutrients settle on the floodplain, and water moving into linked wetlands carries part of the load with it.
* Bank erosion adds sediment to the reach, and a set fraction of it is deposited again in the channel. Sediment already in storage does not settle over time.
* Bed incision is calculated and reported, but it is not added to the sediment load.
* The reach exchanges act on total suspended sediment. They do not adjust the particle size fractions carried with it.
* Channel geometry, sinuosity, and bed and bank properties come from [hyd-sed-lte.cha](../../../introduction-1/channels/hyd-sed-lte.cha/README.md). Peak-flow scaling, nutrient enrichment, and deposition settings come from [sed_nut.cha](../../../introduction-1/channels/sed_nut.cha/README.md), using the record with the same name as the hydraulic record.
* The bank cover, erodibility, and equilibrium slope entries ([cov_fact](../../../introduction-1/channels/hyd-sed-lte.cha/cov_fact.md), [erod_fact](../../../introduction-1/channels/hyd-sed-lte.cha/erod_fact.md), [eq_slp](../../../introduction-1/channels/hyd-sed-lte.cha/eq_slp.md)) do not affect bank erosion.

### Changes from SWAT 2009

* The default SWAT 2009 method limited channel sediment with a simplified Bagnold transport capacity. SWAT+ has no transport capacity limit.
* Sediment exchanges come from floodplain trapping and bank erosion with partial redeposition.
* Erosion does not change channel dimensions during a run. SWAT 2009 could simulate downcutting and widening.

### Related literature

* Bagnold, R. A. (1977). Bed load transport by natural rivers. *Water Resources Research* 13(2):303–312. [DOI](https://doi.org/10.1029/WR013i002p00303)
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:2 introduction, p. 445, and Section 7:2.2, p. 447. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=473)
