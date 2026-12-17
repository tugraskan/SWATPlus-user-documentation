# Phosphorus/Chlorophyll a Correlations

A number of empirically derived equations have been developed to calculate chlorophyll $a$ level as a function of total phosphorus concentration. Legacy SWAT uses an equation developed by Rast and Lee (1978) to calculate chlorophyll $a$ concentration in the water body:

$$\text{Chla} = 0.551 \cdot p^{0.76} \qquad \text{8:3.3.1}$$

where $\text{Chla}$ is the chlorophyll $a$ concentration ($\mu\text{g/L}$) and $p$ is the total phosphorus concentration ($\mu\text{g/L}$). The equation was modified to include a user-defined adjustment coefficient:

$$\text{Chla} = \text{Chla}_{\text{co}} \cdot 0.551 \cdot p^{0.76} \qquad \text{8:3.3.2}$$

The user-defined coefficient $\text{Chla}_{\text{co}}$ adjusts predicted chlorophyll $a$ concentration for limitations other than phosphorus. When $\text{Chla}_{\text{co}} = 1.00$, Equation 8:3.3.2 is equivalent to Equation 8:3.3.1.

While evaluation of water quality by Secchi-disk depth measurements is subjective, general correlations between Secchi-disk depth and public perception of water quality for Annabessacook Lake in Maine (USEPA, 1980) are summarized in Table 8:3-3.

Table 8:3-3: Relationship between Secchi-disk depth and public perception of water quality (USEPA, 1980).

| Secchi-Disk Depth ($\text{m}$) | Public Perception |
| --- | --- |
| $< 1.0$ | visible algal blooms; severe aesthetic impairment; very unsatisfactory |
| $1.0\text{--}1.9$ | algae blooms still evident; quality unacceptable for most uses |
| $2.0\text{--}2.9$ | some complaints of declining water quality; some impairment of water use |
| $3.0\text{--}3.9$ | satisfactory quality; no impairment of water use |
| $4.0\text{--}4.9$ | excellent water quality; a positive factor encouraging use of lake |
| $5.0+$ | exceptional quality |

### Source Code Implementation

**Classification: Significantly modified (`res_nutrient` comments out the Rast and Lee phosphorus correlation Equation 8:3.3.2 and sets stored chlorophyll $a$ to a fixed `1 ug/L` equivalent `(wbody%flo + ht2%flo) * 1.e-6` whenever total P exceeds `1.e-4 mg/L`; Secchi-disk depth is not implemented).**

In [res_nutrient.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_nutrient.f90), total phosphorus concentration `tpco` ($\mu\text{g/L}$) is computed from `wbody%solp + wbody%sedp`, the legacy Rast and Lee equation (`!chlaco = wbody_prm%nut%chlar * 0.551 * (tpco**0.76)`) is commented out, and `wbody%chla` is assigned `(wbody%flo + ht2%flo) * 1.e-6` kg whenever `tpco > 1.e-4`:

[res_nutrient.f90#L100-L108](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_nutrient.f90#L100-L108)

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

Table 8:3-4 reconciles the historical chlorophyll and Secchi input variables (`.pnd`/`.lwq`) against SWAT+ `nutrients.res`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| `CHLA` / `CHLAW` / `CHLAR` | Repurposed as `nsolr`; formula commented out | [chla\_co](../../../../introduction-1/reservoirs/nutrients.res/chla_co.md) in `nutrients.res` |
| `SECCI` / `SECCIW` / `SECCIR` | Repurposed as `psolr`; Secchi unused | [secchi\_co](../../../../introduction-1/reservoirs/nutrients.res/secchi_co.md) in `nutrients.res` |
| `wbody%chla` (`kg`) | `(wbody%flo + ht2%flo) * 1.e-6` when `tpco > 1.e-4` | Fixed `1 ug/L` concentration in `res_nutrient` (`wetland_control` omits `chla` copy) |

### Related literature

- Rast, W., and G.F. Lee. 1978. *Summary Analysis of the North American Project (US Portion) OECD Eutrophication Project*. USEPA-600/3-78-008.
- USEPA. 1980. *Lake Restoration in Cobbossee Watershed*. EPA-624/2-80-027.
