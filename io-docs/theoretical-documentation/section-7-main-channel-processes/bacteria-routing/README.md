# Bacteria Routing

SWAT+ simulates watershed loading of pathogens and indicator bacteria from landscape HRUs and invokes main-channel pathogen routing when channel inflow is positive. In the stream reach formulation, first-order die-off (see [Bacteria Decay](bacteria-decay.md)) is the only transformation represented; streambed resuspension and settling (see [Bacteria Sediment](bacteria-sediment.md)) are not implemented in SWAT+.

### Source Code Implementation

**Classification: Partial / defective wiring (`sd_channel_control3` invokes `ch_rtpath` unconditionally when `ht1%flo > 1.e-6`, but omits outgoing `%path` copy and `ch_rtpath` leaves local object indices uninitialized).**

Within [`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L257-L258), reach pathogen routing is called inside the positive-flow block (`ht1%flo > 1.e-6`):

```fortran
        !! route pathogens
        call ch_rtpath
```

Inside `ch_rtpath`, local routing indices (`jrch`, `iob`, `icmd`, `iwst`, and `rchwtr`) remain `0`, and `sd_channel_control3` lines 359–368 copy outgoing `pest`, `salt`, and `cs` arrays to `obcs(icmd)%hd(1)` without copying `%path`. Consequently, active `chandeg` channel routing does not currently propagate pathogen concentrations downstream (`ch_rtpath` details in [Bacteria Decay](bacteria-decay.md)).

Table: SWAT+ pathogen routing dispatch in `sd_channel_control3`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Pathogen loop bound | `cs_db%num_paths` | Number of simulated pathogens in [pathogens.pth](../../../introduction-1/databases/pathogens.pth/README.md) |
| Channel pathogen routine | `ch_rtpath` | Invoked from `sd_channel_control3` when `ht1%flo > 1.e-6` |
| Outgoing hydrograph copy | Omitted `%path` | `sd_channel_control3` (`L359-L368`) forwards `%pest`, `%salt`, `%cs` only |

### Related literature

- Neitsch et al. (2011), *SWAT Theoretical Documentation, Version 2009*, Section 7:5.
- Bowie et al. (1985), *Rates, Constants, and Kinetics Formulations in Surface Water Quality Modeling*.

### Changes from SWAT 2009

SWAT+ replaces fixed two-group persistent (`bactp`) and less-persistent (`bactlp`) channel bacteria fields with a generalized array of pathogens (`cs_db%num_paths`); however, channel pathogen routing (`ch_rtpath` and outgoing `obcs(icmd)%hd(1)%path` export) is incomplete in the pinned source.
