# Bacteria Routing

Pathogens and indicator bacteria reach streams with runoff, sediment, and direct loads. In the water, they die off at a rate that rises with temperature. Bacteria can also settle with sediment and return to the water when the bed is disturbed.

- [Bacteria Decay](bacteria-decay.md) describes first-order die-off during travel through the reach. SWAT+ contains this calculation, but it does not yet take effect.
- [Bacteria Sediment](bacteria-sediment.md) describes the exchange with the streambed in SWAT 2009. SWAT+ does not calculate it.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Pathogen routing in a reach | Not an equation | **Modified**. The routine is called, but its flow condition is never met and no result is passed downstream (suspected bug). [sd_channel_control3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L257-L258) [sd_channel_control3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L359-L368) |
| Exchange with bed sediment | Not an equation | **Not implemented**. The routine contains only die-off. |

Within [`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L257-L258), reach pathogen routing is called inside the positive-flow block (`ht1%flo > 1.e-6`):

```fortran
        !! route pathogens
        call ch_rtpath
```

The die-off block in `ch_rtpath` does not run because its flow condition is never met. The controller also copies outgoing pesticides, salts, and other constituents, but no pathogens ([sd_channel_control3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L359-L368)). See [Bacteria Decay](bacteria-decay.md).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Number of pathogens | `cs_db%num_paths` | Names in `constituents.cs`, parameters in [pathogens.pth](../../../introduction-1/databases/pathogens.pth/README.md) |
| Outgoing pathogen load | `obcs(icmd)%hd(1)%path` | Not assigned by the channel controller |

### Changes from SWAT 2009

SWAT 2009 routed persistent and less persistent bacteria. SWAT+ replaces the two groups with a list of pathogens. Its channel routine for pathogens does not yet take effect.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, chapter 7:5. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Bowie, G.L. W.B. Mills, D.B. Porcella, C.L. Campbell, J.R. Pagenkopt, G.L. Rupp, K.M. Johnson, P.W.H. Chan, and S.A. Gherini. 1985. Rates, constants, and kinetic formulations in surface water quality modeling, 2nd ed. EPA/600/3-85/040, U.S. Environmental Protection Agency, Athens, GA.
