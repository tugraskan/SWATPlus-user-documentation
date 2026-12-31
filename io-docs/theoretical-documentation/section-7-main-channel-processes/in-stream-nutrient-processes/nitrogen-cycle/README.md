# Nitrogen Cycle

In aerobic water, there is a stepwise transformation from organic nitrogen to ammonia, to nitrite, and finally to nitrate. Organic nitrogen may also be removed from the stream by settling. This section summarizes the equations used to simulate the nitrogen cycle in the stream.

This section covers:

* [Organic Nitrogen](organic-nitrogen.md)
* [Ammonium](ammonium.md)
* [Nitrite](nitrite.md)
* [Nitrate](nitrate.md)

### Model Implementation

SWAT+ carries organic nitrogen, ammonium, nitrite, and nitrate in the stream water, using rate coefficients from [nutrients.cha](../../../../introduction-1/channels/nutrients.cha/README.md).

* In the current calculations, the reaction and settling steps do not change organic nitrogen, nitrite, or nitrate. Algae do not take up nitrogen.
* Ammonium changes only by the amount released from the stream bed sediment.
* Setting [qual2e](../../../../introduction-1/basin-1/codes.bsn/qual2e.md) to 1 in [codes.bsn](../../../../introduction-1/basin-1/codes.bsn/README.md) moves nitrate into organic nitrogen. The amount is a share of the incoming organic nitrogen, set by [n\_sol\_part](../../../../introduction-1/channels/sed_nut.cha/n_sol_part.md) and the travel time, and no more than the incoming nitrate.

### Changes from SWAT 2009

* SWAT+ tracks the same four nitrogen forms as SWAT 2009.
* An optional simplified transfer from nitrate to organic nitrogen has been added.

### Related literature

* Brown, L. C., and T. O. Barnwell, Jr. (1987). *The Enhanced Stream Water Quality Models QUAL2E and QUAL2E-UNCAS: Documentation and User Manual*. EPA/600/3-87/007, U.S. Environmental Protection Agency, Athens, GA.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:3.2, p. 475. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=503)
