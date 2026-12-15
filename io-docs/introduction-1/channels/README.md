# Channels

There are several SWAT+ input files that control the simulation of channel processes.

## Active SWAT-DEG (`chandeg`) Channel Files

In SWAT+ dev (`5d5a7a53`), daily channel routing executes through the [`chandeg`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/command.f90#L376-L410) command path ([`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_control3.f90#L1)), using:

* [**channel-lte.cha**](channel-lte.cha/) — main SWAT-DEG channel table linking each channel to its initialization, hydrology/sediment, and nutrient records:
  * [**initial.cha**](initial.cha/) — references files specifying initial water-column and benthic concentrations,
  * [**hyd-sed-lte.cha**](hyd-sed-lte.cha/) — channel geometry, hydraulics, floodplain, and sediment parameters,
  * [**sed\_nut.cha**](sed_nut.cha/) — additional channel sediment, nutrient settling, and erosion parameters (matched by `cha_hyd` name),
  * [**nutrients.cha**](nutrients.cha/) — QUAL2E in-stream nutrient and algal parameters.
* [**temperature.cha**](temperature.cha/) and [**shade\_factor.shf**](shade_factor.shf/) — channel water temperature parameters and daily shading factors *(note: from source reading at `5d5a7a53`, [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ch_temp.f90#L191-L202) reads record `0` of `w_temp` rather than the rows loaded by [`ch_read_temp.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ch_read_temp.f90#L50-L56))*.

## Legacy / Unused Channel Files

* [**channel.cha**](channel.cha/), [**hydrology.cha**](hydrology.cha/), and [**sediment.cha**](sediment.cha/) — read and initialized in [`proc_cha.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/proc_cha.f90#L19-L41), while the daily `case ("chan")` dispatch in [`command.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/command.f90#L307-L312) is commented out.
* [**nutrients.rte**](nutrients.rte/) — parsed into `rte_nut` by [`rte_read_nut.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/rte_read_nut.f90#L24-L57) when present, with no downstream executable references in `5d5a7a53`.
