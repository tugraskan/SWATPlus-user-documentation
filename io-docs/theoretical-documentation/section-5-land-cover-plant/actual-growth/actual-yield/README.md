# Actual Yield

Water deficits during grain filling or tuber bulking reduce the actual harvest index below the optimal potential value $HI$ (Equation 5:2.4.1). In the legacy SWAT 2009 formulation (Neitsch et al., 2011), actual harvest index at harvest varies logistically between drought-minimum $HI_{\min}$ and $HI$ according to the growing-season water deficiency ratio $\gamma_{wu}$ accumulated once heat units exceed $50\%$ of maturity:

$$HI_{\text{act}} = \left(HI - HI_{\min}\right)\,\frac{\gamma_{wu}}{\gamma_{wu} + \exp\!\left(6.13 - 0.0883\,\gamma_{wu}\right)} + HI_{\min} \qquad \text{5:3.3.1}$$

$$\gamma_{wu} = 100\,\frac{\sum_{i=1}^{m} E_a}{\sum_{i=1}^{m} E_o} \qquad \text{5:3.3.2}$$

where $HI_{\text{act}}$ is actual harvest index, $HI$ is potential harvest index on day $i$, $HI_{\min}$ is minimum allowed drought harvest index, $\gamma_{wu}$ is water deficiency factor ($\%$), $E_a$ is actual daily plant transpiration ($\text{mm}$), $E_o$ is potential daily evapotranspiration ($\text{mm}$), and $m$ spans days with $fr_{\text{PHU}} > 0.5$ through harvest or maturity.

In SWAT+, cumulative transpiration/PET accumulation and daily adjusted harvest index are updated every day after half maturity in standard HRUs using half the potential harvest index ($0.5\,HI$) in place of $HI_{\min}$ as the drought floor, while optional high-temperature and water-stress multipliers on the daily increment are commented out. Simplified landscape HRUs retain the explicit drought-minimum harvest index form.

### Source Code Implementation

**Classification: Modified with suspected defects (`pl_seed_gro` uses `ajhi / 2.` instead of `wsyf`, comments out `temp_adj` and `etr` on `dhi`, and applies `wsyf` only later in `mgt_harvgrain`).**

For `phuacc > 0.5`, water-adjusted daily harvest index target `ajhi` (Equations 5:3.3.1–5:3.3.2 with `ajhi / 2.` substituted for $HI_{\min}$) is computed in [`pl_seed_gro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_seed_gro.f90#L35-L49):

```fortran
      if (pcom(j)%plcur(ipl)%phuacc > 0.5) then  ! .and. pcom(j)%plcur(ipl)%phuacc < pldb(idp)%dlai) then
        pcom(j)%plg(ipl)%plet = pcom(j)%plg(ipl)%plet + ep_day !+ es_day
        pcom(j)%plg(ipl)%plpet = pcom(j)%plg(ipl)%plpet + pet_day

        !! adjust harvest index for water stress
        if (pcom(j)%plg(ipl)%plpet > 1.e-6) then
          etr = 100. * pcom(j)%plg(ipl)%plet / pcom(j)%plg(ipl)%plpet
          ajhi_min = ajhi / 2.
          ajhi = (ajhi - ajhi_min) * (etr / (etr + Exp(6.13 - .0883 * etr))) + ajhi_min
          if (ajhi >  pldb(idp)%hvsti) then
            ajhi = pldb(idp)%hvsti
          end if
        else
          etr = 1.
        end if
```

Incremental `hi_adj` updating (`dhi = ajhi - hi_prev`, along with computed-but-commented `etr` and heat-stress `temp_adj`) executes in [`pl_seed_gro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_seed_gro.f90#L55-L76):

```fortran
        !! calc daily change in hi
        dhi = ajhi - pcom(j)%plg(ipl)%hi_prev

        !! adjust harvest index for water stress
        etr = etr / (etr + Exp(6.13 - .0883 * etr))
        etr = amin1 (1., etr)
        etr = max (0., etr)

        !! adjust harvest index for temperature stress
        temp_dif = pldb(idp)%t_opt - wst(iwst)%weat%tave
        if (temp_dif < 0. .and. pcom(j)%plcur(ipl)%phuacc > 0.7) then
          temp_adj = Exp (8. * temp_dif / pldb(idp)%t_opt)    ! 8 -> 6
          temp_adj = amin1 (1., temp_adj)
          temp_adj = max (0., temp_adj)
        else
          temp_adj = 1.
        end if

        pcom(j)%plg(ipl)%hi_adj = pcom(j)%plg(ipl)%hi_adj + dhi !* temp_adj  ! * etr
        pcom(j)%plg(ipl)%hi_adj = amin1 (pldb(idp)%hvsti, pcom(j)%plg(ipl)%hi_adj)
        pcom(j)%plg(ipl)%hi_adj = max (0., pcom(j)%plg(ipl)%hi_adj)
        pcom(j)%plg(ipl)%hi_prev = ajhi
```

By source reading, note two discrepancies in standard HRUs: (1) `pl_seed_gro` never references `pldb(idp)%wsyf` during daily seed partitioning (`ajhi_min` is fixed at `ajhi / 2.`, whereas `mgt_harvgrain` checks `wsyf` only later at grain harvest, and simplified `lt` HRUs still use `(hvsti - wsyf)` at [`actions.f90#L814-L815`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L814-L815)); and (2) `!* temp_adj ! * etr` on line 73 comments out both high-temperature grain-fill penalty (`phuacc > 0.7`, `tave > t_opt`) and extra water weighting, leaving `etr` (lines 59–61) and `temp_adj` (lines 64–71) write-only.

Table: SWAT+ actual yield adjustment variables in `pl_seed_gro`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\gamma_{wu}$ ($\%$) | `etr = 100. * plet / plpet` | Cumulative `ep_day / pet_day` for `phuacc > 0.5` |
| Drought lower bound | `ajhi_min = ajhi / 2.` | Replaces `pldb(idp)%wsyf` (`harv_idx_ws`) during `pl_seed_gro` |
| Daily $HI_{\text{act}}$ | `pcom(j)%plg(ipl)%hi_adj` | Incremental `dhi` clamped to `[0, hvsti]` |

### Related literature

Logistic harvest index adjustment for reproductive-stage water stress (Equations 5:3.3.1–5:3.3.2) follows Neitsch et al. (2011).

### Changes from SWAT 2009

SWAT+ updates `hi_adj` daily once `phuacc > 0.5` using plant transpiration `ep_day` (`plet`, excluding soil evaporation `es_day`), replaces `wsyf` with `ajhi / 2.` in `pl_seed_gro`, and disables both `temp_adj` heat stress and extra `etr` scaling on line 73.
