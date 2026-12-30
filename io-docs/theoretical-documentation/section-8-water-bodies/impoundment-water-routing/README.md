# Impoundment Water Routing

Impoundments play an important role in water supply and flood control. Routing water through them follows conservation of volume: over a day, storage rises when more water enters than leaves. When an outlet releases less than is flowing in, the impoundment fills, and it can release that water after the inflow recedes.

Routed inflow and direct rainfall add water. Evaporation, outlet discharge, and seepage through the bed remove it, and where groundwater stands high it can also flow in. A water-supply withdrawal reduces reservoir storage, while applied irrigation adds water to a receiving field impoundment.

- [Reservoirs](reservoirs/README.md) gives the reservoir water balance and release methods.
- [Ponds, Wetlands, and Paddies](ponds-wetlands/README.md) gives the balance and outlet behavior for field impoundments.

### Model Implementation

SWAT+ updates each impoundment once a day, applying gains and losses one after another.

- A reservoir release follows the table named in the rel column of [reservoir.res](../../../introduction-1/reservoirs/reservoir.res/README.md). A name beginning with ctbl\_ selects a condition table in [res_conds.dat](../../../introduction-1/reservoirs/res_conds.dat/README.md); other names select a decision table in [res_rel.dtl](../../../introduction-1/decision-tables/res_rel.dtl/README.md). Spillway volumes and areas come from [hydrology.res](../../../introduction-1/reservoirs/hydrology.res/README.md).
- A wetland release follows the decision table named in [wetland.wet](../../../introduction-1/wetlands/wetland.wet/README.md). If its hyd column reads paddy, SWAT+ instead treats the store as a flat field that spills over a weir, with weir dimensions from [weir.res](../../../introduction-1/reservoirs/weir.res/README.md).
- Water that seeps from an HRU store enters that HRU's soil. Groundwater can flow into an impoundment when [gwflow](../../../introduction-1/basin-1/codes.bsn/gwflow.md) is on in codes.bsn.

### Changes from SWAT 2009

- SWAT 2009 offered four reservoir release methods and fixed outflow rules for ponds and wetlands. SWAT+ reads releases from tables that you define.
- SWAT+ adds a separate weir-based path for rice paddies.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Chapter 8:1 (p. 514), equation 8:1.1.1 (p. 515), and equation 8:1.2.1 (p. 521). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=543)
