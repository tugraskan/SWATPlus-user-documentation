# Bank and Bed Erosion and Floodplain Deposition

Floodplain deposition removes part of the incoming sediment load when streamflow spreads onto its floodplain. Bank and bed processes then add or deposit sediment separately. Calculated erosion and deposition describe sediment fluxes.

* [Floodplain exchange](../water-routing/floodplain-exchange.md)

### Source Code Implementation

[sd_channel_sediment3](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L109-L162) estimates the overbank fraction from peak and bankfull flow. When the overbank fraction exceeds 0.05, the active trap efficiency is based on floodplain area divided by overbank volume, and the deposited load is proportional to both the trap efficiency and overbank fraction.

[sd_channel_sediment3](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L209-L249) uses critical velocity, vegetation and cohesiveness factors, and an annual widening parameter to calculate bank erosion. [sd_channel_sediment3](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L263-L303) deposits a share of eroded bank sediment and computes bed erosion when velocity exceeds a critical value based on median grain diameter. The routine reports bank, bed and floodplain sediment terms.
