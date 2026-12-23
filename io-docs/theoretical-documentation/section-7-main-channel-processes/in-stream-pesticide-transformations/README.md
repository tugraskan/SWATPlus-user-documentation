# In-Stream Pesticide Transformations

SWAT+ simulates in-stream pesticide transport and transformation using a well-mixed two-layer mass balance formulation adapted from Chapra (1997). Each main channel reach represents a well-mixed water column overlying a well-mixed active benthic sediment layer, exchanging pesticide by settling, resuspension, and dissolved diffusion while transforming dissolved and particulate fractions in both layers.

Unlike legacy SWAT versions limited to a single routed pesticide, SWAT+ routes every active pesticide listed in the watershed constituents table simultaneously and tracks parent-to-daughter metabolite transformations in both water and benthic sediment.

### Source Code Implementation

**Classification: Extended implementation (`sd_channel_control3` dispatches multi-pesticide routing `ch_rtpest` when inflow is positive).**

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

By source reading, note that when channel inflow falls at or below `1.e-6` $\text{m}^3$, `sd_channel_control3` skips `ch_rtpest`, leaving `hcs2%pest` untouched from prior channel calls unless cleared upstream (`sd_channel_control3` lines 359–362 copy `hcs2%pest` to outgoing hydrograph `obcs(icmd)%hd(1)%pest`). Process equations are organized across [Mass Balance](mass-balance.md), [Pesticide in the Water](pesticide-in-the-water/README.md), and [Pesticide in the Sediment](pesticide-in-the-sediment/README.md).

Table: SWAT+ control parameters for in-stream pesticide routing.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Simulated pesticide count | `cs_db%num_pests`, `cs_db%pest_num` | Registered pesticides from `constituents.cs` and [pesticide.pes](../../../introduction-1/databases/pesticide.pes/README.md) |
| Reach pesticide inflow & outflow | `hcs1%pest(ipest)`, `hcs2%pest(ipest)` | Updated in `ch_rtpest` and copied to `obcs(icmd)%hd(1)%pest` |
| Metabolite network size | `pestcp(jpst)%num_metab` | Parent-daughter links in [pest\_metabolite.pes](../../../introduction-1/databases/pest_metabolite.pes/README.md) |

### Related literature

- Chapra, S.C. (1997), *Surface Water-Quality Modeling* (two-layer well-mixed stream pesticide model).
- Neitsch et al. (2011), *SWAT Theoretical Documentation, Version 2009*, Section 7:4.

### Changes from SWAT 2009

SWAT+ removes the single-pesticide `IRTPEST` limit in favor of looping over all `cs_db%num_pests` constituents (`ch_rtpest`), adds aqueous and benthic metabolite daughter transfers (`pest_metabolite.pes`), and moves channel pesticide inputs from `.swq` into shared `pesticide.pes` records.
