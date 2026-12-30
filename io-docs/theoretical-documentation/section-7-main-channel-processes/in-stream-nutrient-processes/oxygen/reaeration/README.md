# Reaeration

Reaeration is the transfer of oxygen from the atmosphere into stream water. It is the main way a stream recovers oxygen used by decomposition and respiration. It occurs by diffusion across the water surface and by the mixing of water and air in turbulent flow, such as where water falls over a dam or weir.

This section covers:

* [Reaeration by Fickian Diffusion](reaeration-by-fickian-diffusion.md)
* [Reaeration by Turbulent Flow over a Dam](reaeration-by-turbulent-flow-over-a-dam.md)

### Model Implementation

SWAT+ includes reaeration by diffusion only. The user supplies the rate at 20 °C as [air_rt](../../../../../introduction-1/channels/nutrients.cha/air_rt.md) in nutrients.cha, and the model adjusts it for water temperature. A value of zero or less is replaced with 1.0 per day. In the current calculations, the channel [oxygen](../README.md) balance does not change the dissolved oxygen concentration, so reaeration has no effect on it.

Reaeration at dams, weirs, and other structures is not simulated.

### Changes from SWAT 2009

* SWAT+ has no structure step that adds reaeration where water falls over a dam or weir.
* The SWAT 2009 input variable RK2 is now named air_rt.

### Related literature

* Brown, L. C., and T. O. Barnwell, Jr. (1987). *The Enhanced Stream Water Quality Models QUAL2E and QUAL2E-UNCAS: Documentation and User Manual*. EPA/600/3-87/007, U.S. Environmental Protection Agency, Athens, GA.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:3.5.2, pp. 485–487. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=513)
