# Average Annual Release Rate for Uncontrolled Reservoir

When a reservoir operates passively without daily target-volume optimization, SWAT+ simulates uncontrolled release using detention drawdown times, spill-above-emergency storage, broad-crested weir hydraulics, fixed or inflow-proportional release rates, or natural-lake storage-discharge laws.

#### Drawdown-Days Release

Under a constant drawdown-time rule (`days`), excess water above a reference threshold storage $V_{\text{ref}}$ (zero, scaled principal $V_{\text{pr}}$, or scaled emergency $V_{\text{em}}$) drains over $N_d$ days; `dyrt` and `dyrt1` additionally add a percentage of principal volume ($+ C_2 \, V_{\text{pr}} / 100$, with `dyrt1` deriving $V_{\text{ref}}$ from a condition-row expression on $V_{\text{pr}}$ and $V_{\text{em}}$):

$$V_{\text{flowout}} = \frac{V - V_{\text{ref}}}{N_d}$$

where $V_{\text{flowout}}$ is daily release volume ($\text{m}^3$), $V$ is current reservoir storage ($\text{m}^3$), $V_{\text{ref}}$ is reference threshold volume ($\text{m}^3$), and $N_d$ is detention drawdown time ($\text{d}$).

#### Spillway and Weir Release

Under `ab_emer`, any water exceeding emergency capacity $V_{\text{em}}$ spills immediately within the day. Under physical weir control (`weir`), discharge varies with water head above the crest $h_{\text{above}} = \max(0, \; h - h_{\text{weir}})$:

$$q_{\text{weir}} = 0.45 \, SA \, C_d \, W_{\text{weir}} \, h_{\text{above}}^{k_{\text{weir}}}$$

where $SA$ is surface area ($\text{ha}$), $C_d$ is weir discharge coefficient, $W_{\text{weir}}$ is weir width ($\text{m}$), and $k_{\text{weir}}$ is weir head exponent.

#### Fixed Rates, Inflow Fractions, and Natural Lakes

Fixed or inflow-based rules compute $V_{\text{flowout}} = 86400 \, C_1$ (`rate`), $V_{\text{flowout}} = C_1 \, V_{\text{pr}} / 100$ (`rate_pct`, where $V_{\text{pr}}$ is principal storage volume in $\text{m}^3$), $V_{\text{flowout}} = \max(V_{\text{in}} + 86400 \, C_2, \; 86400 \, C_1)$ (`inflo_rate`), or $V_{\text{flowout}} = C_1 \, V_{\text{in}}$ (`inflo_frac`). For natural lakes (`natlake`), release increases from an environmental minimum flow as a power-like function of storage above a threshold volume.

### Source Code Implementation

All passive/uncontrolled release options are implemented inside [`res_hydro.f90#L103-L252`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L103-L252): `"rate"`, `"rate_pct"`, `"inflo_rate"`, `"inflo_frac"`, `"ab_emer"`, `"days"`, `"dyrt"`, `"dyrt1"`, `"weir"` (24 hourly substeps when `nstep == 1`), and `"natlake"`. Legacy condition tables (`res_conds.dat`) execute in [`res_rel_conds.f90#L23-L70`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_rel_conds.f90#L23-L70), outputting a constant tabular `action` release (`ht2%flo`).

```fortran
            case ("days")
              !! release based on drawdown days
              select case (dtbl_res(id)%act(iac)%file_pointer)
                case ("null")
                  b_lo = 0.
                case ("pvol")
                  b_lo = pvol_m3 * d_tbl%act(iac)%const2
                case ("evol")
                  b_lo = evol_m3 * d_tbl%act(iac)%const2
              end select
              ht2%flo = ht2%flo + (wbody%flo - b_lo) / d_tbl%act(iac)%const / nstep
              ht2%flo = max(0.,ht2%flo)
              !wbody%flo = max(0.,wbody%flo - ht2%flo)    ! & jga-jj 6-3-2025 ! 07.04.2026 removed: this is already done in res_control.f90 so double subtraction if set here
              !vol = wbody%flo
              
            case ("dyrt")
              !! release based on drawdown days + percentage of principal volume
              select case (dtbl_res(id)%act(iac)%file_pointer)
                case ("null")
                  b_lo = 0.
                case ("pvol")
                  b_lo = pvol_m3
                case ("evol")
                  b_lo = evol_m3
              end select
              b_lo = max (0., b_lo)
              ht2%flo = ht2%flo + (wbody%flo - b_lo) / d_tbl%act(iac)%const +           &
                                         d_tbl%act(iac)%const2 * pvol_m3 / 100. / nstep
              ht2%flo = max(0.,ht2%flo)
              
```

| Input | How SWAT+ uses it |
| --- | --- |
| [`option`](../../../../../introduction-1/decision-tables/res_rel.dtl/option.md) | Selects uncontrolled action (`days`, `dyrt`, `dyrt1`, `ab_emer`, `weir`, `rate`, `rate_pct`, `inflo_rate`, `inflo_frac`, `natlake`) |
| [`const`](../../../../../introduction-1/decision-tables/res_rel.dtl/const.md) | Supplies drawdown days $N_d$, fixed rate ($\text{m}^3/\text{s}$), percentage, fraction, or minimum lake outflow |
| [`const2`](../../../../../introduction-1/decision-tables/res_rel.dtl/const2.md) | Supplies secondary coefficient (e.g. `inflo_rate` offset or `natlake` storage threshold) |
| [`file_pointer`](../../../../../introduction-1/decision-tables/res_rel.dtl/file_pointer.md) | Selects reference storage (`null`, `pvol`, `evol`) or `weir.res` record ID |
| [`rel`](../../../../../introduction-1/reservoirs/reservoir.res/rel.md) | Assigns the `res_rel.dtl` or `res_conds.dat` rule set |
| [`disch_co`](../../../../../introduction-1/reservoirs/weir.res/disch_co.md) | Weir discharge coefficient $C_d$ in `case ("weir")` |
| [`weir_wd`](../../../../../introduction-1/reservoirs/weir.res/weir_wd.md) | Weir crest width $W_{\text{weir}}$ ($\text{m}$) |
| [`vel_co`](../../../../../introduction-1/reservoirs/weir.res/vel_co.md) | Weir crest elevation $h_{\text{weir}}$ ($\text{m}$) |
| [`energy_co`](../../../../../introduction-1/reservoirs/weir.res/energy_co.md) | Weir head exponent $k_{\text{weir}}$ |
| [`vol_ps`](../../../../../introduction-1/reservoirs/hydrology.res/vol_ps.md) | Principal storage threshold $V_{\text{pr}}$ used by `days` / `dyrt` rules |
| [`vol_es-1`](../../../../../introduction-1/reservoirs/hydrology.res/vol_es-1.md) | Emergency storage threshold $V_{\text{em}}$ used by `ab_emer`, `days`, and `dyrt` |
