---
description: "Effective hydraulic conductivity of the main channel alluvium"
---

# k

**Code reference:** `ch_hyd(ich)%k` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/channel_data_module.f90#L79)).

Effective hydraulic conductivity of the main channel alluvium (`mm/h`, struct default `0.01`), intended for channel transmission-loss calculations in [`ch_rtday.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ch_rtday.f90#L226):

$$\text{rttlc} = \Delta t \cdot K \cdot L \cdot P$$

where:
- $\text{rttlc}$ is channel transmission loss ($\text{m}^3$),
- $\Delta t$ is the routing time step (`h`, `24`),
- $K$ is `k` (`mm/h`),
- $L$ is channel length (`km`), and
- $P$ is wetted perimeter (`m`).

In SWAT+ dev (`5d5a7a53`), `ch_rtday` has no callers because daily `case ("chan")` dispatch in [`command.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/command.f90#L307-L312) is commented out.
