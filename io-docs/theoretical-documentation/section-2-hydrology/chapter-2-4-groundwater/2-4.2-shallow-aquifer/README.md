# 2:4.2 Aquifer Water Balance

An aquifer object tracks groundwater storage as an equivalent water depth over its surface area. Each day, incoming recharge increases storage while pumping withdrawals, baseflow discharge, deeper seepage, and revap remove water from storage:

$$S_t = S_{t-1} + R_t - W_t - Q_t - L_t - E_t \qquad \text{2:4.2.1}$$

where:
- $S_t$ is water stored in the aquifer at the end of day $t$ (mm H2O),
- $S_{t-1}$ is water stored in the aquifer at the end of day $t - 1$ (mm H2O),
- $R_t$ is daily recharge entering the aquifer on day $t$ (mm H2O),
- $W_t$ is groundwater removed by pumping or water allocation on day $t$ (mm H2O),
- $Q_t$ is groundwater baseflow discharged on day $t$ (mm H2O),
- $L_t$ is seepage leaving the aquifer on day $t$ (mm H2O), and
- $E_t$ is revap loss from the aquifer on day $t$ (mm H2O).

* [Recharge](2-4.2.1-recharge.md)
* [Seepage and deeper recharge](2-4.2.2-partitioning-of-recharge-between-shallow-and-deep-aquifer.md)
* [Baseflow](2-4.2.3-groundwater-base-flow.md)
* [Revap](2-4.2.4-revap.md)
* [Pumping](2-4.2.5-pumping.md)
* [Water-table depth](2-4.2.6-groundwater-height.md)

### Source Code Implementation

#### Inputs used in the aquifer water balance

| Input | How SWAT+ uses it |
| --- | --- |
| [dep\_bot](../../../../introduction-1/aquifers/aquifer.aqu/dep_bot.md), [dep\_wt](../../../../introduction-1/aquifers/aquifer.aqu/dep_wt-1.md), [spec\_yld](../../../../introduction-1/aquifers/aquifer.aqu/spec_yld.md) in `aquifer.aqu` | Set initial aquifer storage `stor` in `aqu_initial` and daily water-table depth `dep_wt` in `aqu_1d_control`. |
| [gw\_flo](../../../../introduction-1/aquifers/aquifer.aqu/gw_flo.md), [alpha\_bf](../../../../introduction-1/aquifers/aquifer.aqu/alpha_bf.md), [flo\_min](../../../../introduction-1/aquifers/aquifer.aqu/flo_min.md), [bf\_max](../../../../introduction-1/aquifers/aquifer.aqu/flo_max.md) in `aquifer.aqu` | Initialize baseflow `flo`, compute exponential recession `alpha_e`, gate daily baseflow by `dep_wt <= flo_min`, and optionally split channel flow via `aqu_cha.lin`. |
| [rchg\_dp](../../../../introduction-1/aquifers/aquifer.aqu/rchg_dp.md) in `aquifer.aqu` | Fraction `seep` of daily recharge `rchrg` diverted out on the seepage hydrograph `hd(2)`. |
| [revap](../../../../introduction-1/aquifers/aquifer.aqu/revap.md) and [revap\_min](../../../../introduction-1/aquifers/aquifer.aqu/revap_min.md) in `aquifer.aqu` | Scale daily PET for revap and gate revap by `dep_wt < revap_min`. |
| [point\_of\_diver.wro](../../../../introduction-1/water-allocation/point_of_diver.wro/README.md) (optional) | Assigns `aqu_prm%wallo_pod` so `wallo_control` can withdraw pumping demands before baseflow, seepage, and revap. |

#### Daily sequence in `aqu_1d_control`

In [`aqu_1d_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu_1d_control.f90#L77-L136), daily water-balance operations execute in a strict sequence:
1. Convert incoming routed volume `ob(icmd)%hin%flo` ($\text{m}^3$) to depth `rchrg` ($\text{mm}$) and add directly to `aqu_d(iaq)%stor` (`#L77, #L98`; the vadose delay line `#L93` is commented out).
2. If `aqu_prm(iaq)%wallo_pod > 0`, invoke `wallo_control` (`#L101-L103`) to perform pumping withdrawals (`wallo_withdraw` compares entry `dep_wt` before updating `dep_wt`).
3. Recompute water-table depth `dep_wt` from remaining storage (`#L106-L107`).
4. Compute and deduct baseflow `flo` when `dep_wt <= flo_min` (`#L110-L118`), exporting volume on `ob(icmd)%hd(1)%flo` (`#L120`).
5. Compute and deduct seepage `seep` (`#L123-L127`), exporting volume on `ob(icmd)%hd(2)%flo` (`#L125`).
6. Compute and deduct revap `revap` when `dep_wt < revap_min` (`#L130-L136`).
