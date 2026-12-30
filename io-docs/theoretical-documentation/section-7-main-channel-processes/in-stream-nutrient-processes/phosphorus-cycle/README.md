# Phosphorus Cycle

The phosphorus cycle is similar to the nitrogen cycle. The death of algae transforms algal phosphorus into organic phosphorus. Organic phosphorus is mineralized to soluble phosphorus which is available for uptake by algae. Organic phosphorus may also be removed from the stream by settling. This section summarizes the equations used to simulate the phosphorus cycle in the stream.

This section covers:

* [Organic Phosphorus](organic-phosphorus.md)
* [Inorganic/Soluble Phosphorus](inorganic-soluble-phosphorus.md)

### Model Implementation

SWAT+ carries organic and dissolved phosphorus in the stream water, using rate coefficients from [nutrients.cha](../../../../introduction-1/channels/nutrients.cha/README.md).

* In the current calculations, mineralization, settling, and algal death do not change organic phosphorus.
* Dissolved phosphorus gains the mineralized amount and the release from the stream bed, and loses what algae take up. The mineralized amount is not removed from organic phosphorus.
* Setting [qual2e](../../../../introduction-1/basin-1/codes.bsn/qual2e.md) to 1 in [codes.bsn](../../../../introduction-1/basin-1/codes.bsn/README.md) moves dissolved phosphorus into organic phosphorus. The amount is a share of the incoming organic phosphorus, set by [p\_sol\_part](../../../../introduction-1/channels/sed_nut.cha/p_sol_part.md) and the travel time, and no more than the incoming dissolved phosphorus. It replaces both outgoing values.

### Changes from SWAT 2009

* SWAT+ tracks the same two phosphorus forms as SWAT 2009.
* An optional simplified transfer from dissolved to organic phosphorus has been added.

### Related literature

* Brown, L. C., and T. O. Barnwell, Jr. (1987). *The Enhanced Stream Water Quality Models QUAL2E and QUAL2E-UNCAS: Documentation and User Manual*. EPA/600/3-87/007, U.S. Environmental Protection Agency, Athens, GA.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:3.3, p. 479. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=507)
