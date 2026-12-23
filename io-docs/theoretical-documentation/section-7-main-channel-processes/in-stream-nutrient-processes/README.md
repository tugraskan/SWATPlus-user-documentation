# In-Stream Nutrient Processes

Parameters which affect water quality and can be considered pollution indicators include nutrients, total solids, biological oxygen demand, nitrates, and microorganisms (Loehr, 1970; Paine, 1973). Parameters of secondary importance include odor, taste, and turbidity (Azevedo and Stout, 1974).

The SWAT+ in-stream water quality algorithms incorporate constituent interactions and relationships used in the QUAL2E model (Brown and Barnwell, 1987). The documentation provided in this chapter has been taken from Brown and Barnwell (1987). Modeling of in-stream nutrient transformations is controlled at the basin and channel level: SWAT+ always evaluates the QUAL2E stream water quality routine during channel routing when flow is present, and an optional simplified inorganic-to-organic nitrogen and phosphorus partitioning override can be enabled in the basin configuration.

### Source Code Implementation

**Classification: Significantly modified (unconditional `ch_watqual4` execution replaces the legacy `IWQ` switch; semi-analytic helpers `wq_semianalyt` and `wq_k2m` are bypassed because `tday <= rt_delt`, leaving explicit-Euler `solp` and optional `qual2e == 1` N/P overrides as the active transformation paths).**

Channel routing in [sd_channel_control3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90) unconditionally calls `ch_watqual4` (there is no `iwq` disable switch in SWAT+), and when `bsn_cc%qual2e == 1` ([qual2e](../../../introduction-1/basin-1/codes.bsn/qual2e.md) in `codes.bsn`) immediately overwrites `ht2%orgn`, `ht2%no3`, `ht2%sedp`, and `ht2%solp` with a simplified exponential partitioning calculation around inflow loads `ht1` using channel parameters `n_sol_part` and `p_sol_part`:

[sd_channel_control3.f90#L202-L220](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L202-L220)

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

[ch_watqual4.f90#L90-L106](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L90-L106)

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

[ch_watqual4.f90#L332-L346](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L332-L346)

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

By source reading, note that both [wq_semianalyt.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wq_semianalyt.f90) and [wq_k2m.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wq_k2m.f90) return early whenever reach residence time satisfies `tres <= tdel`:

[wq_semianalyt.f90#L45-L58](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wq_semianalyt.f90#L45-L58)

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

[wq_k2m.f90#L43-L55](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wq_k2m.f90#L43-L55)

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
| Flow duration $t_{\text{day}}$ (d) | `tday = amin1(1., rcurv%ttime / 24.0)` | Capped at `1.` d vs. `rt_delt = 1.` in `ch_watqual4` |
| Concentration conversion (`mg/L`) | `1000. * ht1%<comp> / ht1%flo` | Incoming mass-to-concentration in `ch_watqual4` |
| Semi-analytic solver bypass | `tres <= tdel` returns `cint` (`0.` from `wq_k2m`) | Guard triggered by `tday <= rt_delt` in `wq_semianalyt` and `wq_k2m` |
| Simplified N/P override | Applied when `bsn_cc%qual2e == 1` | [qual2e](../../../introduction-1/basin-1/codes.bsn/qual2e.md) in `sd_channel_control3` |

### Related literature

- Azevedo, J., and P.R. Stout. 1974. Farm animal manures: An overview of their role in the agricultural environment.
- Brown, L.C., and T.O. Barnwell, Jr. 1987. *The Enhanced Stream Water Quality Models QUAL2E and QUAL2E-UNCAS: Documentation and User Model*.
- Loehr, R.C. 1970. Drainage and pollution from beef cattle feedlots.
- Paine, M.D. 1973. Confined animals and public environment.

### Changes from SWAT 2009

SWAT+ removes the binary legacy `IWQ` on/off switch—`ch_watqual4` always runs when flow exceeds `1.e-6 m^3/d`—and adds a `qual2e == 1` override in `sd_channel_control3`. Replacing explicit Euler time-stepping with `wq_semianalyt` and `wq_k2m` introduced an active `tday <= rt_delt` guard (`tday <= 1.`) that bypasses nearly all reaction kinetics except explicit-Euler `solp` and concentration bounds.
