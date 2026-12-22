# Actual Yield

Water deficits during grain filling or tuber bulking reduce the actual harvest index below its [potential value](../../optimal-growth/crop-yield.md). The reduction follows an S-shaped curve between the potential harvest index and a drought minimum:

$$
HI_{\text{act}} = \left(HI - HI_{\min}\right)\,\frac{\gamma_{wu}}{\gamma_{wu} + \exp\!\left(6.13 - 0.0883\,\gamma_{wu}\right)} + HI_{\min} \qquad \text{5:3.3.1}
$$

where:

- $HI_{\text{act}}$ is the actual harvest index (dimensionless).
- $HI$ is the potential harvest index for the day (dimensionless).
- $HI_{\min}$ is the harvest index under drought, equal to $0.5\,HI$ in standard HRUs (dimensionless).
- $\gamma_{wu}$ is the water deficiency factor (%).

The water deficiency factor compares plant transpiration with atmospheric demand, starting halfway through the season:

$$
\gamma_{wu} = 100\,\frac{\sum_{i=1}^{m} E_a}{\sum_{i=1}^{m} E_o} \qquad \text{5:3.3.2}
$$

where:

- $\gamma_{wu}$ is the water deficiency factor (%).
- $m$ is the number of days since half of the heat units to maturity had accumulated.
- $E_a$ is the actual plant transpiration on a day ($\text{mm H}_{2}\text{O}$).
- $E_o$ is the potential evapotranspiration on a day ($\text{mm H}_{2}\text{O}$).

SWAT+ updates this index every day after half of the heat units to maturity have accumulated, so that the yield pool grows at the adjusted rate. In standard HRUs, the drought minimum is always half of the potential harvest index. Simplified HRUs use the minimum harvest index entered for the crop.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 5:3.3.1 Actual harvest index | $HI_{\text{act}} = \left(HI - HI_{\min}\right)\,\frac{\gamma_{wu}}{\gamma_{wu} + \exp\!\left(6.13 - 0.0883\,\gamma_{wu}\right)} + HI_{\min}$ | **Modified in `pl_seed_gro`**: the minimum is `ajhi / 2.` instead of the crop input `wsyf` |
| 5:3.3.2 Water deficiency factor | $\gamma_{wu} = 100\,\frac{\sum_{i=1}^{m} E_a}{\sum_{i=1}^{m} E_o}$ | **Exact match in `pl_seed_gro`**, using plant transpiration without soil evaporation |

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

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\gamma_{wu}$ ($\%$) | `etr = 100. * plet / plpet` | Cumulative `ep_day / pet_day` for `phuacc > 0.5` |
| $HI$, $HI_{\min}$ | `ajhi`, `ajhi_min` | `ajhi_min` is half of `ajhi`; the input [harv\_idx\_ws](../../../../introduction-1/databases/plants.plt/harv_idx_ws.md) is not used here |
| $HI_{\text{act}}$ | `ajhi`, then `pcom(j)%plg(ipl)%hi_adj` | Daily value, then the running index used by `pl_partition` |
| $E_a$, $E_o$ ($\text{mm H}_{2}\text{O}$) | `ep_day`, `pet_day` | Summed in `plet` and `plpet` |

### Changes from SWAT 2009

SWAT+ updates `hi_adj` daily once `phuacc > 0.5` using plant transpiration `ep_day` (`plet`, excluding soil evaporation `es_day`), replaces `wsyf` with `ajhi / 2.` in `pl_seed_gro`, and disables both `temp_adj` heat stress and extra `etr` scaling on line 73.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §5:3.3, Eqs. 5:3.3.1–5:3.3.2 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
