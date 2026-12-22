# In-Stream Pesticide Transformations

SWAT+ simulates in-stream pesticide transport and transformation using a well-mixed two-layer mass balance formulation adapted from Chapra (1997). Each main channel reach represents a well-mixed water column overlying a well-mixed active benthic sediment layer, exchanging pesticide by settling, resuspension, and dissolved diffusion while transforming dissolved and particulate fractions in both layers.

SWAT+ routes every simulated pesticide on the same day. When a parent compound degrades, part of its mass can form daughter compounds in the water or in the bed sediment.

- [Mass Balance](mass-balance.md) combines the processes for the two layers.
- [Pesticide in the Water](pesticide-in-the-water/README.md) covers partitioning, degradation, volatilization, settling, and outflow.
- [Pesticide in the Sediment](pesticide-in-the-sediment/README.md) covers partitioning, degradation, resuspension, diffusion, and burial.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Pesticide routing in a reach | Not an equation | **Direct**. Called after water routing when the incoming volume exceeds $10^{-6}\ \text{m}^3$. [sd_channel_control3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L244-L251) |
| Several pesticides per simulation | Not an equation | **SWAT+ addition**. The routine loops over all simulated pesticides. [ch_rtpest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L55-L56) |

Reach pesticide routing executes inside the positive-flow branch (`ht1%flo > 1.e-6`) of [`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L244-L251):

```fortran
        !! route constituents
        call ch_rtpest

        !! call mike winchell's new routine for pesticide routing
        !call ch_rtpest2
        if (cs_db%num_pests > 0) then
          obcs(icmd)%hd(1)%pest = hcs2%pest
        end if
```

With less inflow, the routine is not called. The outgoing mass is then zero, or equal to the incoming mass when salts or other constituents are also simulated.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Simulated pesticides | `cs_db%num_pests`, `cs_db%pest_num` | Names in `constituents.cs`, matched to [pesticide.pes](../../../introduction-1/databases/pesticide.pes/README.md) |
| Incoming and outgoing mass (mg) | `hcs1%pest(ipest)`, `hcs2%pest(ipest)` | Updated by the pesticide routine |
| Number of daughter compounds | `pestcp%num_metab` | [pest\_metabolite.pes](../../../introduction-1/databases/pest_metabolite.pes/README.md) |

### Changes from SWAT 2009

SWAT 2009 routed one pesticide per simulation and read its channel parameters for each reach. SWAT+ routes all simulated pesticides, reads the parameters for each compound, and adds the formation of daughter compounds.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, chapter 7:4. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Chapra, S.C. 1997. Surface water-quality modeling. McGraw-Hill, Boston.
