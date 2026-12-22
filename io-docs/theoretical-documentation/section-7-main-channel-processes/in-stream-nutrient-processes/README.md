# In-Stream Nutrient Processes

Parameters which affect water quality and can be considered pollution indicators include nutrients, total solids, biological oxygen demand, nitrates, and microorganisms (Loehr, 1970; Paine, 1973). Parameters of secondary importance include odor, taste, and turbidity (Azevedo and Stout, 1974).

SWAT+ describes the interactions among algae, nitrogen, phosphorus, carbonaceous oxygen demand, and dissolved oxygen with relationships from the QUAL2E model (Brown and Barnwell, 1987). The pages in this chapter follow that source.

- [Algae](algae/README.md) covers chlorophyll *a*, growth, respiration, and settling.
- [Nitrogen Cycle](nitrogen-cycle/README.md) covers organic nitrogen, ammonium, nitrite, and nitrate.
- [Phosphorus Cycle](phosphorus-cycle/README.md) covers organic and soluble phosphorus.
- [Carbonaceous Biological Oxygen Demand](carbonaceous-biological-oxygen-demand.md) and [Oxygen](oxygen/README.md) cover oxygen consumption and supply.

### Simplified exchange between soluble and particulate forms

A basin option replaces the QUAL2E results for nitrogen and phosphorus with a first-order exchange. Soluble nutrients move into the particulate form as water travels through the reach. The exchange approaches the incoming particulate load as the travel time increases.

$$
M_{\text{ex}} = M_{\text{part}}\left[1 - \exp\left(-k_{\text{part}}\,TT\right)\right] \qquad \text{7:3.6.1}
$$

where:

- $M_{\text{ex}}$ is the nutrient mass that moves from the soluble to the particulate form (kg).
- $M_{\text{part}}$ is the incoming particulate nutrient mass (kg).
- $k_{\text{part}}$ is the exchange rate coefficient (1/h).
- $TT$ is the reach travel time (h).

The exchange cannot exceed the incoming soluble mass. The same mass is subtracted from the soluble load and added to the particulate load. The calculation is applied to organic nitrogen with nitrate, and to sediment-bound phosphorus with soluble phosphorus.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 7:3.6.1 Simplified exchange | $M_{\text{ex}} = M_{\text{part}}\left[1 - \exp\left(-k_{\text{part}}\,TT\right)\right]$ | **SWAT+ addition**. Active when the basin option equals 1. The exchange is computed from the particulate mass and moves mass out of the soluble form. [sd_channel_control3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L205-L220) |
| QUAL2E solution method | Not an equation | **Modified**. The semi-analytical solver returns its input when the residence time is at most one day. That condition always holds, so most reactions have no effect. [wq_semianalyt.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wq_semianalyt.f90#L47-L48) [wq_k2m.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wq_k2m.f90#L45-L46) |
| Conversion between mass and concentration | Not an equation | **Direct**. Concentrations are formed from the incoming load and converted back after the reactions. [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L90-L106) [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L332-L341) |

The controller calls the QUAL2E routine for every reach with flow. There is no basin switch that turns it off. When `bsn_cc%qual2e == 1`, the controller then replaces the outgoing organic nitrogen, nitrate, sediment-bound phosphorus, and soluble phosphorus.

[sd_channel_control3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L202-L220)

```fortran
        !! compute channel water quality
        call ch_watqual4

        if (bsn_cc%qual2e == 1) then
          !! new nutrient channel transformations - overrides qual2e
          conc_chng = 1. - exp(-sd_ch(ich)%n_sol_part * rcurv%ttime)
          ch_trans%orgn = conc_chng * ht1%orgn
          ch_trans%orgn = Min (ht1%no3, ch_trans%orgn)
          ch_trans%no3 = ch_trans%orgn
          ht2%orgn = ht1%orgn + ch_trans%orgn
          ht2%no3 = ht1%no3 - ch_trans%no3

          conc_chng = 1. - exp(-sd_ch(ich)%p_sol_part * rcurv%ttime)
          ch_trans%sedp = conc_chng * ht1%sedp
          ch_trans%sedp = Min (ht1%solp, ch_trans%sedp)
          ch_trans%solp = ch_trans%sedp
          ht2%sedp = ht1%sedp + ch_trans%sedp
          ht2%solp = ht1%solp - ch_trans%solp
        end if
```

At entry, [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) computes flow duration `tday = amin1(1., rcurv%ttime / 24.0)` against fixed `rt_delt = 1.` and converts incoming constituent masses `ht1` (kg) to concentrations `ht3` (mg/L) via `1000. * ht1 / ht1%flo`:

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L90-L106)

```fortran
      jrch = isdch
      icmd = sp_ob1%chandeg + jrch - 1
      !! calculate flow duration
      tday = rcurv%ttime / 24.0
      tday = amin1 (1., tday)
      rt_delt = 1.

      !! ht3 is incoming concentration
      ht3%orgn = 1000. * ht1%orgn / ht1%flo
      ht3%sedp = 1000. * ht1%sedp / ht1%flo
      ht3%no3 = 1000. * ht1%no3 / ht1%flo
      ht3%solp = 1000. * ht1%solp / ht1%flo
      ht3%chla = 1000. * ht1%chla / ht1%flo
      ht3%nh3 = 1000. * ht1%nh3 / ht1%flo
      ht3%no2 = 1000. * ht1%no2 / ht1%flo
      ht3%cbod = 1000. * ht1%cbod / ht1%flo
      ht3%dox = 1000. * ht1%dox / ht1%flo
```

After constituent calculations complete, [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) converts `ht3` back to outflow masses `ht2` (kg) when `ht1%flo > 1.e-6` and `rchdep > 0.`, or zeros `ht2` and channel storage `ch_stor(jrch)` in the no-flow branch:

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L332-L346)

```fortran
        !! convert back from concentration to mass for routing
        ht2%orgn = ht3%orgn * ht1%flo / 1000.
        ht2%sedp = ht3%sedp * ht1%flo / 1000.
        ht2%no3 = ht3%no3 * ht1%flo / 1000.
        ht2%solp = ht3%solp * ht1%flo / 1000.
        ht2%chla = ht3%chla * ht1%flo / 1000.
        ht2%nh3 = ht3%nh3 * ht1%flo / 1000.
        ht2%no2 = ht3%no2 * ht1%flo / 1000.
        ht2%cbod = ht3%cbod * ht1%flo / 1000.
        ht2%dox = ht3%dox * ht1%flo / 1000.
      else
        !! all water quality variables set to zero when no flow
        ht2 = hz
        ch_stor(jrch) = hz
      endif
```

Note that both [wq_semianalyt.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wq_semianalyt.f90) and [wq_k2m.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wq_k2m.f90) return early whenever reach residence time satisfies `tres <= tdel`:

[wq_semianalyt.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wq_semianalyt.f90#L45-L58)

```fortran
    !! if time of residence in reach is less than or eq to timestep, tres is too
    !! small (or zero) for the analytic solution -- 1./tres divides by zero. MJW 2023
      if (tres <= tdel) then
        wq_semianalyt = cint
      else
        help1 = 1. / tres - prock
        help2 = exp_w(-tdel * help1)
        help3 = cint / tres + term_m
        help4 = help3 / help1
        term1 = cprev * help2
        term2 = help4 * (1. - help2)
        yy = term1 + term2
        wq_semianalyt = term1 + term2
      end if
```

[wq_k2m.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wq_k2m.f90#L43-L55)

```fortran
    !! t1 (tres) too small (or zero) relative to t2 (tdel) -- the divisions by t1
    !! below would blow up. Same degenerate case wq_semianalyt guards against.
      if (t1 <= t2) then
        wq_k2m = 0.
      else
        h1 = wq_semianalyt (t1, t2, 0., 0., c1, c2)
        h2 = wq_semianalyt (t1, t2, 0., tk, c1, c2)
        help = exp_w(-t2 / t1)

        tm = (h2 - c1 * help) / (t1 * (1. - help)) - c2 / t1
        h3 = wq_semianalyt (t1, t2, tm, 0., c1, c2)
        wq_k2m = tm
      end if
```

Because `tday` is capped at `1.` and `rt_delt = 1.`, the condition `tday <= rt_delt` holds on every timestep. Consequently, `wq_k2m` always returns `0.` and every `wq_semianalyt` call returns its incoming concentration argument `cint` unchanged. Only explicit-Euler soluble phosphorus (`ht3%solp`), concentration clamping (`ht3%dox` in `[0.001, 30.]`, `algcon_out` in `[0, 5000]`), benthic ammonia injection into `ammoin`, and the optional `bsn_cc%qual2e == 1` override alter outgoing nutrient masses. Channel rate constants are supplied via [nutrients.cha](../../../introduction-1/channels/nutrients.cha/README.md) (`ch_nut`), and physical dimensions via [hyd-sed-lte.cha](../../../introduction-1/channels/hyd-sed-lte.cha/README.md).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Exchanged mass $M_{\text{ex}}$ (kg) | `ch_trans%orgn`, `ch_trans%sedp` | Limited to the incoming soluble mass |
| Particulate mass $M_{\text{part}}$ (kg) | `ht1%orgn`, `ht1%sedp` | Incoming hydrograph of the reach |
| Rate $k_{\text{part}}$ (1/h) | `sd_ch(ich)%n_sol_part`, `sd_ch(ich)%p_sol_part` | [sed\_nut.cha](../../../introduction-1/channels/sed_nut.cha/README.md) |
| Travel time $TT$ (h) | `rcurv%ttime` | Rating curve at the mean daily inflow rate |

### Changes from SWAT 2009

SWAT 2009 let the user turn the in-stream nutrient calculations on or off. SWAT+ always runs them when the reach has flow, and it adds the simplified exchange as a basin option. SWAT 2009 applied each reaction as a rate times the travel time. SWAT+ replaced that step with a semi-analytical solver for all constituents except soluble phosphorus. Because the travel time is capped at the length of the solver step, the solver returns its input. Soluble phosphorus, benthic ammonium release, and the concentration limits are the only active changes in the QUAL2E routine.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, chapter 7:3. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Brown, L.C. and T.O. Barnwell, Jr. 1987. The enhanced water quality models QUAL2E and QUAL2E-UNCAS documentation and user manual. EPA document EPA/600/3-87/007. USEPA, Athens, GA.
- Azevedo, J., and P.R. Stout. 1974. Farm animal manures: An overview of their role in the agricultural environment (Service Manual no. 44). University of California, Agricultural Experiment Station Extension.
- Loehr, R.C. 1970. Drainage and pollution from beef cattle feedlots (Proceedings paper No. 7726). Journal of the Sanitary Engineers Division, American Society of Civil Engineers, 96 (SA6): 1295-1309.
- Paine, M.D. 1973. Confined animals and public environment (Great Plains Beef Cattle Feeding Handbook, GPE-7000/EC-72-246). Lincoln: University of Nebraska, College of Agriculture, Cooperative Extension Service.
