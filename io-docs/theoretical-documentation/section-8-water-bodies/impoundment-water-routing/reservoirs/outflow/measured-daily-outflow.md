# Measured Daily Outflow

When observed reservoir discharge records are available, SWAT+ can bypass hydraulic or rule-based release equations and prescribe reservoir outflow directly from a time-series record (`recall`), while still enforcing mass conservation against water available in storage on each day:

$$V_{\text{flowout}} = \min\left(V_{\text{stored}} + V_{\text{flowin}} + V_{\text{pcp}}, \; V_{\text{meas}}\right)$$

where $V_{\text{flowout}}$ is actual daily reservoir release ($\text{m}^3/\text{d}$), $V_{\text{stored}} + V_{\text{flowin}} + V_{\text{pcp}}$ is total water available before outflow deduction ($\text{m}^3$), and $V_{\text{meas}}$ is the prescribed daily, mean-monthly, or mean-annual observed outflow volume ($\text{m}^3/\text{d}$).

### Source Code Implementation

Observed outflow selection is implemented under `case ("meas")` in [`res_hydro.f90#L229-L240`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L229-L240), which switches on `recall(irel)%typ`: `1` reads daily `recall(irel)%hd(time%day, time%yrs)%flo`, `2` reads monthly `recall(irel)%hd(time%mo, time%yrs)%flo`, and `3` reads annual `recall(irel)%hd(1, time%yrs)%flo`. Inside [`res_control.f90#L181-L185`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L181-L185), if `ht2%flo` exceeds available storage (`res%flo` after inflow and precipitation), outflow is truncated so storage remains non-negative.

```fortran
            case ("meas")
              !! measured outflow or release
              irel = int(d_tbl%act_typ(iac))
              select case (recall(irel)%typ)
              case (1)    !daily
                ht2%flo = ht2%flo + recall(irel)%hd(time%day,time%yrs)%flo / nstep
              case (2)    !monthly
                ht2%flo = ht2%flo + recall(irel)%hd(time%mo,time%yrs)%flo / nstep
              case (3)    !annual
                ht2%flo = ht2%flo + recall(irel)%hd(1,time%yrs)%flo / nstep
              end select
              ht2%flo = max(0.,ht2%flo)
```

| Input | How SWAT+ uses it |
| --- | --- |
| [`option`](../../../../../introduction-1/decision-tables/res_rel.dtl/option.md) | Set to `meas` to read prescribed reservoir releases from a `recall` object |
| [`file_pointer`](../../../../../introduction-1/decision-tables/res_rel.dtl/file_pointer.md) | Points to the named record in `recall.rec` (`irel = d_tbl%act_typ(iac)`) |
| [`recall.rec`](../../../../../introduction-1/point-sources-and-inlets/recall.rec/README.md) | Supplies daily (`typ=1`), monthly (`typ=2`), or annual (`typ=3`) release volumes ($\text{m}^3/\text{d}$) |
| [`rel`](../../../../../introduction-1/reservoirs/reservoir.res/rel.md) | Links the reservoir to the `res_rel.dtl` decision table invoking `meas` |
