# Algae

Suspended algal biomass is assumed to be directly proportional to chlorophyll a, so algal biomass loading to the stream is represented by surface chlorophyll a concentration. Cluis et al. (1988) developed an empirical relationship linking nutrient enrichment (total N:total P), algal growth potential, and chlorophyll a in the North Yamaska River, Canada:

$$(AGP + chla)\,v_{\text{surf}} = f\,\left(\frac{TN}{TP}\right)^{g} \qquad \text{4:5.1.1}$$

where:

* $AGP$ is algal growth potential ($\text{mg/L}$),
* $chla$ is chlorophyll a concentration in surface runoff ($\mu\text{g/L}$),
* $v_{\text{surf}}$ is surface runoff flow rate ($\text{m}^{3}\text{/s}$),
* $TN$ is total Kjeldahl nitrogen load ($\text{kmol}$),
* $TP$ is total phosphorus load ($\text{kmol}$),
* $f$ is an empirical coefficient, and
* $g$ is an empirical exponent.

In the legacy SWAT formulation (Neitsch et al., 2011), chlorophyll a concentration in surface runoff is computed from a simplified exponential form of Cluis et al. (1988) across three flow and nutrient regimes. When $v_{\text{surf}} < 10^{-5}\text{ m}^{3}\text{/s}$, or when both $TP$ and $TN$ are below $10^{-6}\,\text{kmol}$:

$$chla = 0 \qquad \text{4:5.1.2}$$

where:

* $chla$ is chlorophyll a concentration in surface runoff ($\mu\text{g/L}$).

When $v_{\text{surf}} > 10^{-5}\text{ m}^{3}\text{/s}$ and both $TP$ and $TN$ exceed $10^{-6}\,\text{kmol}$:

$$chla = \frac{0.5 \times 10^{2.7}}{v_{\text{surf}}} \qquad \text{4:5.1.3}$$

where:

* $chla$ is chlorophyll a concentration in surface runoff ($\mu\text{g/L}$), and
* $v_{\text{surf}}$ is surface runoff flow rate ($\text{m}^{3}\text{/s}$).

When $v_{\text{surf}} > 10^{-5}\text{ m}^{3}\text{/s}$, $TP < 10^{-6}\,\text{kmol}$, and $TN > 10^{-6}\,\text{kmol}$:

$$chla = \frac{0.5 \times 10^{0.5}}{v_{\text{surf}}} \qquad \text{4:5.1.4}$$

where:

* $chla$ is chlorophyll a concentration in surface runoff ($\mu\text{g/L}$), and
* $v_{\text{surf}}$ is surface runoff flow rate ($\text{m}^{3}\text{/s}$).

In SWAT+, Equations 4:5.1.1–4:5.1.4 are replaced by a simplified linear concentration proxy based on HRU water yield whenever daily water yield exceeds $10^{-4}\,\text{mm}$.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Surface runoff chlorophyll a | 4:5.1.1–4:5.1.4 | Divergent (`swr_subwq`, `hru_hyds`). Replaces 4:5.1.1–4:5.1.4 with `0.1 * 100 * (sedorgn + surqno3) / qdr` and scales `chl_a` by `cnv_kg` (`area_ha`). |

Whenever `qdr(j) > 1.e-4` mm, [`swr_subwq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_subwq.f90#L72-L74) evaluates a linear concentration proxy in place of Equations 4:5.1.1–4:5.1.4:

[`swr_subwq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_subwq.f90#L72-L74)

```fortran
        if (qdr(j) > 1.e-4) then
          tp = 100. * (sedorgn(j) + surqno3(j)) / qdr(j)    !100*kg/ha/mm = ppm
          chl_a(j) = .1 * tp                                ! assume chlorophyll a is 0.01 total p
```

HRU hydrograph conversion then assigns surface chlorophyll a output mass in [`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L73):

[`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L73)

```fortran
      ob(icmd)%hd(3)%chla = chl_a(j) *cnv_kg          !!chl_a
```

By source reading, this implementation contains multiple unit and variable discrepancies relative to Equations 4:5.1.1–4:5.1.4:

* `tp` sums surface organic nitrogen and surface runoff nitrate (`sedorgn(j) + surqno3(j)`) in `mg/L` rather than phosphorus (`sedorgp`, `surqsolp`, `sedminpa`, `sedminps`), and scales by `0.1` despite its inline `0.01 total p` comment.
* `swr_subwq` comments declare `chl_a` in `microgram/L` while `tp` is in `ppm` (`mg/L`), and `hru_hyds` multiplies `chl_a(j)` by `cnv_kg` (`hru(j)%area_ha`, designed for `kg/ha`) rather than flow volume (`hd(3)%flo`).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $chla$ | `chl_a(j)` (and `ob(icmd)%hd(3)%chla`) | Computed daily in `swr_subwq` (`0.1 * tp`) and scaled by `cnv_kg` in `hru_hyds` |
| $AGP$, $f$, $g$ | Not simulated | Omitted in SWAT+ `swr_subwq` linear proxy |
| $v_{\text{surf}}$ | `qdr(j)` (depth basis, mm) | Total daily HRU water yield (`qdr(j) > 1.e-4` mm); see [Section 2](../../section-2-hydrology/README.md) |
| $TN$, $TP$ | `sedorgn(j) + surqno3(j)` (in `tp`) | Surface organic N plus surface nitrate (`kg N/ha`); `swr_subwq` substitutes N for `TP` |

### Changes from SWAT 2009

SWAT+ replaces Equations 4:5.1.2–4:5.1.4 in `swr_subwq` with `0.1 * 100 * (sedorgn + surqno3) / qdr`, substituting nitrogen loadings for phosphorus and scaling `chl_a` by `cnv_kg` (`area_ha`) in `hru_hyds`.

### Related literature

* Cluis, D., P. Couture, R. Bégin, and S. A. Visser. (1988). Potential eutrophication assessment in rivers; relationship between produced and exported loads. *Schweizerische Zeitschrift für Hydrologie*, 50, 166–181.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:5.1, Eqs. 4:5.1.1–4:5.1.4. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
