# Biomass Production

The amount of daily solar radiation intercepted by the leaf area of the plant is calculated using Beer's law (Monsi and Saeki, 1953). SWAT+ adds 0.05 to the leaf area index, so that a plant with no leaf area yet still intercepts a little radiation:

$$H_{\text{phosyn}} = 0.5\,H_{\text{day}}\,\left(1 - \exp\!\left[-k_l\,\left(LAI + 0.05\right)\right]\right) \qquad \text{5:2.1.1}$$

where:

- $H_{\text{phosyn}}$ is the amount of intercepted photosynthetically active radiation on a given day (MJ/m²)
- $H_{\text{day}}$ is the incident total solar radiation (MJ/m²)
- $0.5\,H_{\text{day}}$ is the incident photosynthetically active radiation (MJ/m²)
- $k_l$ is the light extinction coefficient
- $LAI$ is the leaf area index

Photosynthetically active radiation is radiation with a wavelength between 400 and 700 nm (McCree, 1972). Direct solar beam radiation contains roughly 45% photosynthetically active radiation, while diffuse radiation contains around 60% (Monteith, 1972; Ross, 1975). The fraction of photosynthetically active radiation will vary from day to day with variation in overcast conditions, but studies in Europe and Israel indicate that 50% is a representative mean value (Monteith, 1972; Szeicz, 1974; Stanhill and Fuchs, 1977).

Radiation-use efficiency is the amount of dry biomass produced per unit intercepted solar radiation. The radiation-use efficiency is defined in the plant growth database and is assumed to be independent of the plant's growth stage. It is adjusted for [atmospheric carbon dioxide and vapor pressure deficit](impact-of-climate-on-radiation-use-efficiency.md). The maximum increase in biomass on a given day that will result from the intercepted photosynthetically active radiation is estimated (Monteith, 1977):

$$\Delta bio = RUE \cdot H_{\text{phosyn}} \qquad \text{5:2.1.2}$$

where:

- $\Delta bio$ is the potential increase in total plant biomass on a given day (kg/ha)
- $RUE$ is the radiation-use efficiency of the plant ((kg/ha)/(MJ/m²), or $10^{-1}$ g/MJ)
- $H_{\text{phosyn}}$ is the intercepted photosynthetically active radiation on a given day (MJ/m²)

Equation 5:2.1.2 assumes that the photosynthetic rate of a canopy is a linear function of radiant energy.

The total biomass on a given day, $d$, is calculated as:

$$bio = \sum_{i=1}^{d} \Delta bio_i \qquad \text{5:2.1.3}$$

where:

- $bio$ is the total plant biomass on a given day (kg/ha)
- $\Delta bio_i$ is the increase in total plant biomass on day $i$ (kg/ha)
- $d$ is the day being calculated

The daily increase added to the total is the potential increase after [growth stresses](../../../actual-growth/actual-growth/README.md) are applied. Leaf fall, harvest, grazing, and other losses reduce the total.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Intercepted radiation | 5:2.1.1 | Implemented with 0.05 added to the leaf area index; see known implementation issues below |
| Potential daily biomass | 5:2.1.2 | Implemented with the climate-adjusted radiation-use efficiency |
| Total biomass | 5:2.1.3 | Kept as a running total of stress-reduced daily increases |

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $H_{\text{phosyn}}$ | `par(ipl)` | Calculated in `pl_community` |
| $H_{\text{day}}$ | `w%solrad` | Daily solar radiation; see [Solar Radiation](../../../../section-1-climate/chapter-1-1-energy/solar-radiation/README.md) |
| $k_l$ | `pldb(idp)%ext_coef` | [ext_co](../../../../../introduction-1/databases/plants.plt/ext_co.md) in plants.plt; 0.65 when left at zero |
| $LAI$ | `pcom(j)%plg(ipl)%lai` | The plant's leaf area index at the start of the day |
| $\Delta bio$, $\Delta bio_i$ | `bioday` | Calculated in `pl_biomass_gro` |
| $RUE$ | `beadj` | [bm_e](../../../../../introduction-1/databases/plants.plt/untitled-17.md) in plants.plt, after climate adjustment |
| $bio$ | `pl_mass(j)%tot(ipl)%m` | Updated in `pl_partition` |
| $d$, $i$ | — | One update per day |

**Intercepted radiation.** This is calculated for each growing, non-dormant plant from its own leaf area. The first assignment of `par(ipl)` below is overwritten by the next line. [pl_community.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_community.f90#L116-L123):

```fortran
        do ipl = 1, pcom(j)%npl
          if (pcom(j)%plcur(ipl)%idorm == "n" .and. pcom(j)%plcur(ipl)%gro == "y")then
            idp = pcom(j)%plcur(ipl)%idplt
            pl_db => pldb(idp)
            par(ipl) = (1. - Exp(-pldb(idp)%ext_coef * (pcom(j)%plg(ipl)%lai + .05)))
            par(ipl) = .5 * w%solrad * (1. - Exp(-pldb(idp)%ext_coef * (pcom(j)%plg(ipl)%lai + .05)))
          end if
        end do
```

**Potential biomass.** This is calculated only [until the plant reaches maturity](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_biomass_gro.f90#L39). [pl_biomass_gro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_biomass_gro.f90#L65-L66):

```fortran
          bioday = beadj * par(ipl)
          if (bioday < 0.) bioday = 0.
```

**Total biomass.** The stress-reduced increase (see [Actual Growth](../../../actual-growth/actual-growth/README.md)) is added to the plant's total. [pl_partition.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_partition.f90#L34-L36):

```fortran
      !! update plant mass for daily biomass/c increase
      pl_mass(j)%tot(ipl)%m = pl_mass(j)%tot(ipl)%m + pl_mass_up%m
      pl_mass(j)%tot(ipl)%c = pl_mass(j)%tot(ipl)%c + pl_mass_up%c
```

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (1)</summary>

* **No light competition between plants:** The plants of a mixed community do not share one total of incoming radiation, so their intercepted amounts can add up to more than the incoming photosynthetically active radiation. The code that would divide radiation among them cannot run, because its switch is fixed to off ([`pl_community.f90#L112-L114`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_community.f90#L112-L114)) (from source reading).

</details>

### Changes from SWAT 2009

- Equation 5:2.1.1 adds 0.05 to the leaf area index, which the SWAT 2009 report does not show.
### Related literature

- McCree, K.J. 1972. The action spectrum, absorption and quantum yield of photosynthesis in crop plants. Agric. Met. 9:191-216.
- Monsi, M. and T. Saeki. 1953. Uber den Lictfaktor in den Pflanzengesellschaften und sein Bedeutung fur die Stoffproduktion. Japan J. Bot. 14:22-52.
- Monteith, J.L. 1972. Solar radiation and productivity in tropical ecosystems. J. Appl. Ecol. 9:747-766.
- Monteith, J.L. 1977. Climate and the efficiency of crop production in Britian. Phil. Trans. Res. Soc. London Ser. B 281:277-329.
- Ross, J. 1975. Radiative transfer in plant communities. p. 13-55 _In_ J.L. Monteith (ed.) Vegetation and the atmosphere, Vol. 1. Academic Press, London.
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 5:2.1.1, Equations 5:2.1.1–5:2.1.3, pp. 317–318. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=343)
- Stanhill, G. and M. Fuchs. 1977. The relative flux density of photosynthetically active radiation. J. Appl. Ecol. 14:317-322.
- Szeicz, G. 1974. Solar radiation for plant growth. J. Appl. Ecol. 11:617-636.
