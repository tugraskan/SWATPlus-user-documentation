# Water Routing

Open channel flow has a free surface, such as flow in a river or a partially full pipe. As inflow rises, the water level rises, which changes the flow area and hydraulic radius. Together with slope and roughness, these govern how much water a reach can convey. Manning's equation relates them to the rate and velocity of flow.

Routing estimates how an incoming hydrograph changes as it travels downstream. The Variable Storage method releases a fraction of the available water based on the travel time through the reach. The Muskingum method relates stored water to a weighted combination of inflow and outflow. Both are variations of the kinematic wave model (Chow et al., 1988).

This chapter covers:

- [Channel Characteristics](channel-characteristics.md) and [Flow Rate and Velocity](flow-rate-and-velocity.md) connect water depth, cross-section geometry and Manning's equation.
- [Channel Water Balance](channel-water-balance.md) accounts for water entering, leaving and stored in the reach.
- [Variable Storage Routing Method](variable-storage-routing-method.md) and [Muskingum Routing Method](muskingum-routing-method.md) describe how downstream discharge is calculated.
- [Transmission Losses](transmission-losses.md), [Evaporation Losses](evaporation-losses.md), [Floodplain Exchange](floodplain-exchange.md), and [Aquifer-Channel Linkage](aquifer-channel-linkage.md) cover exchanges with the bed, atmosphere, floodplain and aquifer.
- [Stream Temperature](stream-temperature.md) covers inflow mixing and heat exchange.

### Model Implementation

SWAT+ routes each reach daily, or at shorter steps in sub-daily runs. Channel dimensions, roughness, and bed hydraulic conductivity come from [hyd-sed-lte.cha](../../../introduction-1/channels/hyd-sed-lte.cha/README.md). SWAT+ uses them with Manning's equation to build a rating curve for each reach, which gives the travel time.

* The [rte\_cha](../../../introduction-1/basin-1/codes.bsn/rte_cha.md) setting selects Variable Storage (the default) or Muskingum routing.
* [scoef](../../../introduction-1/basin-1/parameters.bsn/scoef.md) scales the Variable Storage coefficient. [msk\_co1](../../../introduction-1/basin-1/parameters.bsn/msk_co1.md), [msk\_co2](../../../introduction-1/basin-1/parameters.bsn/msk_co2.md), and [msk\_x](../../../introduction-1/basin-1/parameters.bsn/msk_x.md) set the Muskingum weighting.
* Inflow comes from upstream objects, linked aquifers, and water transfers, plus rain on the channel on days with inflow. In sub-daily routing, transferred water does not reach the routed storage.
* Some overbank water can fill linked floodplain wetlands before routing. Water left above bankfull volume is held as floodplain storage and routed again in the next step.
* Seepage and evaporation are taken from main-channel storage after routing.

### Changes from SWAT 2009

* Travel time comes from a rating curve built for each reach.
* The Variable Storage coefficient uses the travel time of the previous outflow and a basin multiplier.
* There is no bank storage. Seepage leaves the reach and does not return.
* Overbank water can stay in floodplain storage or move into linked wetlands.

### Related literature

* Chow, V. T., D. R. Maidment, and L. W. Mays. (1988). *Applied Hydrology*. McGraw-Hill.
* Williams, J. R. (1969). Flood routing with variable travel time or variable storage coefficients. *Transactions of the ASAE* 12(1):100–103.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7, Chapter 7:1 introduction, p. 428. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=456)
