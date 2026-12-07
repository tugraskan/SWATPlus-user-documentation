# Target Release for Controlled Reservoir

Controlled reservoirs regulate downstream flow and storage targets using rule-based target releases, global irrigation/non-irrigation operating policies (Hanasaki et al., 2006), hydropower seasonal rules, and optional exponential outflow lag smoothing to eliminate abrupt step changes when operational thresholds cross.

#### Inflow-Target and Storage-Target Release

Under inflow-augmented target release (`inflo_targ`), target outflow releases daily incoming inflow plus all current storage above a scaled principal-volume threshold $V_{\text{targ}} = f_{\text{targ}} V_{\text{pr}}$ (clamped at zero), where the target multiplier $f_{\text{targ}}$ is read from the referenced decision-table condition row rather than checking emergency limits or blending inflow with a multiplier.

#### Global Irrigation and Non-Irrigation Rules

Following Hanasaki et al. (2006), provisional monthly release $R_{m}$ adjusts long-term mean inflow $\bar{I}$ using an environmental base ratio and seasonal irrigation demand $D_{m}$ vs. mean demand $\bar{D}$, scaled by the storage-to-inflow capacity ratio $c = V_{\text{em}} / \bar{I}_{\text{yr}}$ and beginning-of-year fill ratio $k_{r}$ (`nonirr-h06` and `irr-h06`).

#### Exponential Outflow Lag Smoothing

To smooth sudden release jumps between decision-table branches, raw target outflow $Q_{\text{raw}}$ is blended with the previous day's outflow $Q_{t-1}$ using rising ($\alpha_{\text{up}} = e^{-L_{\text{up}}}$) and receding ($\alpha_{\text{down}} = e^{-L_{\text{down}}}$) exponential weights:

$$Q_{\text{out},t} = \begin{cases} \alpha_{\text{up}} Q_{\text{raw}} + (1 - \alpha_{\text{up}}) Q_{t-1}, & Q_{\text{raw}} > Q_{t-1} \\[6pt] \alpha_{\text{down}} Q_{\text{raw}} + (1 - \alpha_{\text{down}}) Q_{t-1}, & Q_{\text{raw}} \le Q_{t-1} \end{cases}$$

where $Q_{\text{out},t}$ is smoothed daily release ($\text{m}^3/\text{d}$), $Q_{\text{raw}}$ is unsmoothed decision-table release ($\text{m}^3/\text{d}$), $Q_{t-1}$ is prior-day release ($\text{m}^3/\text{d}$), and $L_{\text{up}}, L_{\text{down}}$ are dimensionless lag parameters (`0` disables lag so $\alpha = 1$).

### Source Code Implementation

Target-release options in [`res_hydro.f90#L182-L350`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L182-L350) include `"inflo_targ"` (`#L182-L190`), `"nonirr-h06"` (`#L253-L287`), `"irr-h06"` (`#L289-L329`), and `"hydrop"` (`#L330-L350`; HYPE-style seasonal release without `sin()`). Rolling 60-month inflow (`I_mon_past`) and irrigation demand (`d_mon_past`) arrays are maintained in [`res_control.f90#L79-L130`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L79-L130). Immediately after `res_hydro` returns `ht2%flo`, [`res_control.f90#L146-L159`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L146-L159) applies exponential smoothing (`lag_up` and `lag_down` copied from `shp_co1` and `shp_co2` in `res_initial.f90#L58-L59`), flushing denormal values $< 10^{-15}$ to `0.` first.

```fortran
          !! new lag to smooth condition jumps (volume or month conditions)
          alpha_up = Exp(-res_ob(jres)%lag_up)
          alpha_down = Exp(-res_ob(jres)%lag_down)
          !! lag outflow when flows are receding
          !! flush denormal outflow AND carried prev_flo to 0 before the lag multiplies
          !! (both x*alpha terms underflow the FPE trap when a value has decayed to ~1e-40)
          if (abs(ht2%flo) < 1.e-15) ht2%flo = 0.
          if (abs(res_ob(jres)%prev_flo) < 1.e-15) res_ob(jres)%prev_flo = 0.
          if (res_ob(jres)%prev_flo < ht2%flo) then
            ht2%flo = ht2%flo * alpha_up + res_ob(jres)%prev_flo * (1. - alpha_up)
          else
            ht2%flo = ht2%flo * alpha_down + res_ob(jres)%prev_flo * (1. - alpha_down)
          end if
          res_ob(jres)%prev_flo = ht2%flo
            
```

| Input | How SWAT+ uses it |
| --- | --- |
| [`option`](../../../../../introduction-1/decision-tables/res_rel.dtl/option.md) | Selects `inflo_targ`, `nonirr-h06`, `irr-h06`, or `hydrop` inside `res_hydro` |
| [`const`](../../../../../introduction-1/decision-tables/res_rel.dtl/const.md) | Supplies condition index `ic` in `inflo_targ`, release scaling `alpha` in `nonirr-h06`/`irr-h06`, and seasonal amplitude `a_amp` in `hydrop` |
| [`const2`](../../../../../introduction-1/decision-tables/res_rel.dtl/const2.md) | Supplies demand-ratio threshold `beta` in `irr-h06` and seasonal phase `b_phase` in `hydrop` (unused in `inflo_targ` and `nonirr-h06`) |
| [`shp_co1`](../../../../../introduction-1/reservoirs/hydrology.res/shp_co1.md) | Rising-limb exponential smoothing lag `lag_up` (`0` = no lag) |
| [`sho_co2`](../../../../../introduction-1/reservoirs/hydrology.res/sho_co2.md) | Receding-limb exponential smoothing lag `lag_down` (`0` = no lag) |
| [`vol_ps`](../../../../../introduction-1/reservoirs/hydrology.res/vol_ps.md) | Principal capacity $V_{\text{pr}}$ anchoring `inflo_targ` |
| [`vol_es-1`](../../../../../introduction-1/reservoirs/hydrology.res/vol_es-1.md) | Emergency capacity $V_{\text{em}}$ used in Hanasaki capacity ratios (`smax = max(pvol_m3, evol_m3)` in `nonirr-h06` and `irr-h06`; unused in `inflo_targ` and `hydrop`) |
| [`rel`](../../../../../introduction-1/reservoirs/reservoir.res/rel.md) | Assigns the `res_rel.dtl` decision table for controlled release |
| [`res_conds.dat`](../../../../../introduction-1/reservoirs/res_conds.dat/README.md) | Alternative condition-table controlled release (bypasses `res_hydro`, lag smoothing, and `res_sediment`) |
