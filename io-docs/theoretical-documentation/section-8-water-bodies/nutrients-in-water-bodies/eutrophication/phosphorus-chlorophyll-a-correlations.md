# Phosphorus/Chlorophyll a Correlations

In empirical trophic-state models, total phosphorus concentration is commonly used to estimate chlorophyll-a concentration (Rast and Lee, 1978). After daily nutrient settling, SWAT+ evaluates total phosphorus concentration in the water body from post-settling soluble and sediment-bound phosphorus divided by total stored plus outflow water volume:

$$
p = 10^6\,\frac{M_{\text{solP}} + M_{\text{sedP}}}{V + V_{\text{out}}} \qquad \text{8:3.3.1}
$$

where:

- $p$ is the total phosphorus concentration in the water body ($\mu\text{g/L}$).
- $M_{\text{solP}}$ is the post-settling soluble phosphorus mass in the water body ($\text{kg}$).
- $M_{\text{sedP}}$ is the post-settling sediment-bound phosphorus mass in the water body ($\text{kg}$).
- $V$ is the remaining post-water-balance stored water volume ($\text{m}^3$).
- $V_{\text{out}}$ is the daily outflow water volume ($\text{m}^3$).
- $10^6$ converts kilograms per cubic meter to micrograms per liter.

Although legacy SWAT applied the empirical Rast and Lee (1978) power-law correlation to estimate chlorophyll-a from $p$, that correlation and Secchi-disk depth calculations are inactive in SWAT+.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Total phosphorus concentration | 8:3.3.1 | Direct in `res_nutrient` (`tpco`); see known implementation issues below |

In `res_nutrient`, `tpco` ($\mu\text{g/L}$) is computed from `wbody%solp + wbody%sedp` and compared with `1.e-4` before `wbody%chla` is set, ahead of the outflow partitioning in [Total Balance](../total-balance.md):

[res_nutrient.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_nutrient.f90#L100-L108)

```fortran
      !! calculate chlorophyll-a and water clarity
      chlaco = 0.
      wbody%chla = 0.
      tpco = 1.e+6 * (wbody%solp + wbody%sedp) / (wbody%flo + ht2%flo)
      if (tpco > 1.e-4) then
        !! equation 29.1.6 in SWAT manual
        !chlaco = wbody_prm%nut%chlar * 0.551 * (tpco**0.76)
        wbody%chla = (wbody%flo + ht2%flo) * 1.e-6
      endif
```

In [`nutrients.res`](../../../../introduction-1/reservoirs/nutrients.res/README.md), the historical [`chla_co`](../../../../introduction-1/reservoirs/nutrients.res/chla_co.md) and [`secchi_co`](../../../../introduction-1/reservoirs/nutrients.res/secchi_co.md) input columns are repurposed as soluble nitrogen and phosphorus loss rates (`nsolr` and `psolr`; see [Nutrient Transformations](../nutrient-transformations.md)), and neither chlorophyll-a calibration multipliers nor Secchi-disk depth calculations are active.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Total phosphorus concentration $p$ | `tpco` | `1.e+6 * (wbody%solp + wbody%sedp) / (wbody%flo + ht2%flo)` in `res_nutrient` ($\mu\text{g/L}$) |
| Post-settling soluble P mass $M_{\text{solP}}$ | `wbody%solp` | Updated soluble P mass after settling in [Nutrient Transformations](../nutrient-transformations.md) (kg) |
| Post-settling sediment-bound P mass $M_{\text{sedP}}$ | `wbody%sedp` | Updated sediment-bound P mass after settling in [Nutrient Transformations](../nutrient-transformations.md) (kg) |
| Post-balance stored volume $V$ | `wbody%flo` | Reservoir or wetland water volume at `res_nutrient` entry ($\text{m}^3$) |
| Outflow water volume $V_{\text{out}}$ | `ht2%flo` | Daily release volume ([Reservoir Outflow](../../impoundment-water-routing/reservoirs/outflow/README.md) or [Wetland Outflow](../../impoundment-water-routing/ponds-wetlands/outflow/README.md); $\text{m}^3$) |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (1)</summary>

* **Chlorophyll-a is a fixed placeholder:** the Rast and Lee correlation is commented out, and whenever `tpco > 1.e-4` `wbody%chla` is set to `(wbody%flo + ht2%flo) * 1.e-6`, which is `1 μg/L` whatever the phosphorus level ([`res_nutrient.f90#L100-L108`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_nutrient.f90#L100-L108)). Reported chlorophyll-a does not reflect nutrient conditions (from source reading).

</details>

### Changes from SWAT 2009

- SWAT 2009 computed water-body chlorophyll-a concentration via the Rast and Lee (1978) power law ($\text{Chla} = \text{Chla}_{\text{co}} \cdot 0.551\,p^{0.76}$, formerly Eqs. 8:3.3.1–8:3.3.2) and estimated Secchi-disk depth from chlorophyll-a.
- SWAT+ omits Secchi-disk depth calculations, does not apply the Rast and Lee chlorophyll-a equation, and repurposes the legacy `chla_co` and `secchi_co` columns in `nutrients.res` as soluble N and P loss rates (`nsolr`, `psolr`).

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §8:3.3.1, Eqs. 8:3.3.1–8:3.3.2, p. 545. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=574)
- Rast, W., and G. F. Lee. (1978). *Summary Analysis of the North American Project (US Portion) OECD Eutrophication Project*. USEPA-600/3-78-008.
