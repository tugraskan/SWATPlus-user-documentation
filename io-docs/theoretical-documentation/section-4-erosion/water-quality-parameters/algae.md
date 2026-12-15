# Algae

Suspended algal biomass is assumed to be directly proportional to chlorophyll a, so algal biomass loading to the stream is represented by surface chlorophyll a concentration. Cluis et al. (1988) developed an empirical relationship linking nutrient enrichment (total N:total P), algal growth potential, and chlorophyll a in the North Yamaska River, Canada:

$$(AGP + chla)\,v_{\text{surf}} = f\,\left(\frac{TN}{TP}\right)^{g} \qquad \text{4:5.1.1}$$

where $AGP$ is algal growth potential ($\text{mg/L}$), $chla$ is chlorophyll a concentration in surface runoff ($\mu\text{g/L}$), $v_{\text{surf}}$ is surface runoff flow rate ($\text{m}^{3}\text{/s}$), $TN$ is total Kjeldahl nitrogen load ($\text{kmol}$), $TP$ is total phosphorus load ($\text{kmol}$), $f$ is an empirical coefficient, and $g$ is an exponent.

In the legacy SWAT formulation (Neitsch et al., 2011), chlorophyll a concentration in surface runoff is computed from a simplified exponential form of Cluis et al. (1988):

$$chla = 0 \qquad \text{if } v_{\text{surf}} < 10^{-5}\text{ m}^{3}\text{/s} \text{ or } (TP \text{ and } TN < 10^{-6}) \qquad \text{4:5.1.2}$$

$$chla = \frac{0.5 \times 10^{2.7}}{v_{\text{surf}}} \qquad \text{if } v_{\text{surf}} > 10^{-5}\text{ m}^{3}\text{/s} \text{ and } (TP \text{ and } TN > 10^{-6}) \qquad \text{4:5.1.3}$$

$$chla = \frac{0.5 \times 10^{0.5}}{v_{\text{surf}}} \qquad \text{if } v_{\text{surf}} > 10^{-5}\text{ m}^{3}\text{/s},\, TP < 10^{-6},\text{ and } TN > 10^{-6} \qquad \text{4:5.1.4}$$

In SWAT+, Equations 4:5.1.1–4:5.1.4 are replaced by a simplified linear concentration proxy based on HRU water yield whenever daily water yield exceeds $10^{-4}\,\text{mm}$.

### Source Code Implementation

**Classification: Modified/divergent proxy (`swr_subwq` linear proxy and `hru_hyds` mass scaling).**

Whenever `qdr(j) > 1.e-4`, [`swr_subwq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_subwq.f90#L72-L74) evaluates a linear concentration proxy in place of Equations 4:5.1.1–4:5.1.4:

```fortran
        if (qdr(j) > 1.e-4) then
          tp = 100. * (sedorgn(j) + surqno3(j)) / qdr(j)    !100*kg/ha/mm = ppm
          chl_a(j) = .1 * tp                                ! assume chlorophyll a is 0.01 total p
```

HRU hydrograph conversion then assigns surface chlorophyll a output mass in [`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L73):

```fortran
      ob(icmd)%hd(3)%chla = chl_a(j) *cnv_kg          !!chl_a
```

By source reading, this implementation contains multiple unit and variable discrepancies relative to Equations 4:5.1.1–4:5.1.4:

- `tp` sums surface organic nitrogen and surface runoff nitrate (`sedorgn(j) + surqno3(j)`) in `mg/L` rather than phosphorus (`sedorgp`, `surqsolp`, `sedminpa`, `sedminps`), and scales by `0.1` despite its inline `0.01 total p` comment.
- `swr_subwq` comments declare `chl_a` in `microgram/L` while `tp` is in `ppm` (`mg/L`), and `hru_hyds` multiplies `chl_a(j)` by `cnv_kg` (HRU area factor in ha, designed for `kg/ha`) rather than flow volume (`hd(3)%flo`).

Table: SWAT+ variables and inputs that pertain to HRU chlorophyll a loading.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Surface N concentration proxy (`mg/L`) | `tp` | Computed from `sedorgn(j) + surqno3(j)` and `qdr(j)` in `swr_subwq` |
| HRU chlorophyll a concentration | `chl_a(j)` | Computed daily in `swr_subwq` (`0.1 * tp`) |
| Surface hydrograph chlorophyll a load (`kg`) | `ob(icmd)%hd(3)%chla` | Assigned from `chl_a(j) * cnv_kg` in `hru_hyds` |
| Daily HRU water yield (`mm`) | `qdr(j)` | HRU total water yield; see [Section 2](../../section-2-hydrology/README.md) |

### Related literature

Cluis et al. (1988) formulated Equation 4:5.1.1, and Neitsch et al. (2011) documented the SWAT 2009 power-law Equations 4:5.1.2–4:5.1.4.

### Changes from SWAT 2009

SWAT+ replaces Equations 4:5.1.2–4:5.1.4 in `swr_subwq` with `0.1 * 100 * (sedorgn + surqno3) / qdr`, substituting nitrogen concentrations for phosphorus and scaling `chl_a` by `cnv_kg` (`area_ha`) in `hru_hyds`.
