# 2:4.2 Aquifer Water Balance

An aquifer accumulates recharge and loses water through discharge, seepage, revap and withdrawals.

$$S_t=S_{t-1}+R_t-Q_t-L_t-E_t-W_t \qquad \text{2:4.2.1}$$

where $S$ is water stored in the aquifer and $R$, $Q$, $L$, $E$ and $W$ are daily recharge, baseflow, seepage, revap and withdrawal. Storage and fluxes are expressed as water depth in mm over the aquifer area.

* [Recharge](2-4.2.1-recharge.md)
* [Seepage and deeper recharge](2-4.2.2-partitioning-of-recharge-between-shallow-and-deep-aquifer.md)
* [Baseflow](2-4.2.3-groundwater-base-flow.md)
* [Revap](2-4.2.4-revap.md)
* [Pumping](2-4.2.5-pumping.md)
* [Water-table depth](2-4.2.6-groundwater-height.md)

### Source Code Implementation

[aqu_1d_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu_1d_control.f90#L77-L136) adds recharge first, runs any assigned water allocation, computes depth from the remaining storage, and deducts baseflow, seepage and revap in that order. The baseflow and seepage quantities are exposed as separate routed hydrographs.
