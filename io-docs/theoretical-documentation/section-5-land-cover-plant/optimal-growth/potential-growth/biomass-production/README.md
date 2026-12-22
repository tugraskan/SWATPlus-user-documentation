# Biomass Production

Daily solar radiation intercepted by a plant canopy is calculated using Beer’s law (Monsi and Saeki, 1953). In SWAT+, an empirical $0.05$ offset is added to leaf area index when computing intercepted photosynthetically active radiation:

$$
H_{\text{phosyn}} = 0.5\,H_{\text{day}}\,\left(1 - \exp\!\left[-k_l\,\left(LAI + 0.05\right)\right]\right) \qquad \text{5:2.1.1}
$$

where:

- $H_{\text{phosyn}}$ is intercepted photosynthetically active radiation on a given day ($\text{MJ m}^{-2}$).
- $H_{\text{day}}$ is incident total solar radiation ($\text{MJ m}^{-2}$).
- $k_l$ is the light extinction coefficient (dimensionless).
- $LAI$ is the leaf area index (dimensionless).

Photosynthetically active radiation comprises wavelengths between $400$ and $700\,\text{nm}$ (McCree, 1972). Although direct-beam radiation averages roughly $45\%$ PAR and diffuse radiation roughly $60\%$ (Monteith, 1972; Ross, 1975), studies across Europe and Israel show $50\%$ is a representative daily mean (Monteith, 1972; Szeicz, 1974; Stanhill and Fuchs, 1977).

Assuming canopy photosynthesis varies linearly with intercepted radiant energy (Monteith, 1977), potential daily dry biomass production is:

$$
\Delta bio = RUE \cdot H_{\text{phosyn}} \qquad \text{5:2.1.2}
$$

where:

- $\Delta bio$ is the potential increase in total plant biomass on a given day ($\text{kg/ha}$).
- $RUE$ is the radiation-use efficiency ($\text{(kg/ha)/(MJ/m}^{2}\text{)}$).
- $H_{\text{phosyn}}$ is intercepted photosynthetically active radiation on a given day ($\text{MJ m}^{-2}$).

Cumulative potential plant biomass on day $d$ is:

$$
bio = \sum_{i=1}^{d} \Delta bio_i \qquad \text{5:2.1.3}
$$

where:

- $bio$ is total plant biomass ($\text{kg ha}^{-1}$).
- $d$ is the number of days since planting.
- $\Delta bio_i$ is daily biomass accumulation on day $i$ ($\text{kg/ha}$).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 5:2.1.1 Intercepted photosynthetically active radiation | $H_{\text{phosyn}} = 0.5\,H_{\text{day}}\,\left(1 - \exp\!\left[-k_l\,\left(LAI + 0.05\right)\right]\right)$ | **Modified in `pl_community`**: the `0.05` leaf area offset is not in SWAT 2009 |
| 5:2.1.2 Potential daily biomass | $\Delta bio = RUE \cdot H_{\text{phosyn}}$ | **Exact match in `pl_biomass_gro`** using climate-adjusted `beadj`; negative results are set to `0.` |
| 5:2.1.3 Accumulated biomass | $bio = \sum_{i=1}^{d} \Delta bio_i$ | **Implemented with actual growth in `pl_partition`**: `tot(ipl)%m` accumulates the stress-reduced increment, not the potential one |

Equation 5:2.1.1 is evaluated inside [`pl_community.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_community.f90#L112-L123) for every active, non-dormant plant (`idorm == "n" .and. gro == "y"`):

```fortran
      comp_light = "n"
      !! check to see if inter row cropping or competition for light (canopy shadowing)
      if (comp_light == "n") then
        !! calculate photosynthetically active radiation for each plant
        do ipl = 1, pcom(j)%npl
          if (pcom(j)%plcur(ipl)%idorm == "n" .and. pcom(j)%plcur(ipl)%gro == "y")then
            idp = pcom(j)%plcur(ipl)%idplt
            pl_db => pldb(idp)
            par(ipl) = (1. - Exp(-pldb(idp)%ext_coef * (pcom(j)%plg(ipl)%lai + .05)))
            par(ipl) = .5 * w%solrad * (1. - Exp(-pldb(idp)%ext_coef * (pcom(j)%plg(ipl)%lai + .05)))
          end if
        end do
```

By source reading, `comp_light = "n"` is hardcoded at line 112, making the entire multi-plant shading `else` branch unreachable—and even within that unreachable branch, line 175 overwrites the computed shading factor via `htfac(ipl) = 1.` before evaluating `par(ipl)` in [`pl_community.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_community.f90#L174-L178):

```fortran
            htfac(ipl) = fi * htfac(ipl)
            htfac(ipl) = 1.
            par(ipl) = .5 * htfac(ipl) * w%solrad * (1. -                  &
              Exp(-pldb(idp)%ext_coef * (pcom(j)%plg(ipl)%lai + .05)))
          end do
```

Notice also at lines 120–121 that `par(ipl)` is evaluated without `.5 * w%solrad` and immediately overwritten on the next line. Using climate-adjusted radiation-use efficiency `beadj` (see [Impact of Climate on Radiation-Use Efficiency](impact-of-climate-on-radiation-use-efficiency.md)), [`pl_biomass_gro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_biomass_gro.f90#L65-L66) evaluates Equation 5:2.1.2:

```fortran
          bioday = beadj * par(ipl)
          if (bioday < 0.) bioday = 0.
```

The running total (Equation 5:2.1.3) is updated in [`pl_partition.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_partition.f90#L35-L36) after stress has been applied to the increment:

```fortran
      pl_mass(j)%tot(ipl)%m = pl_mass(j)%tot(ipl)%m + pl_mass_up%m
      pl_mass(j)%tot(ipl)%c = pl_mass(j)%tot(ipl)%c + pl_mass_up%c
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $k_l$ | `pldb(idp)%ext_coef` | [ext\_co](../../../../../introduction-1/databases/plants.plt/ext_co.md) in `plants.plt` (default `0.65` in `plantparm_init`) |
| $H_{\text{day}}$ ($\text{MJ m}^{-2}$) | `w%solrad` | Daily solar radiation; see [Chapter 1:1](../../../../section-1-climate/chapter-1-1-energy/solar-radiation/README.md) |
| $H_{\text{phosyn}}$ ($\text{MJ m}^{-2}$) | `par(ipl)` | Intercepted PAR in `pl_community` (`lai + 0.05` offset) |
| $\Delta bio$ ($\text{kg/ha}$) | `bioday` | Computed daily in `pl_biomass_gro` |
| $RUE$ | `beadj` | Climate-adjusted in `pl_biomass_gro`; see [Impact of Climate on Radiation-Use Efficiency](impact-of-climate-on-radiation-use-efficiency.md) |
| $LAI$ | `pcom(j)%plg(ipl)%lai` | Updated in [Canopy Cover and Height](../canopy-cover-and-height.md) |
| $bio$, $\Delta bio_i$ (kg/ha) | `pl_mass(j)%tot(ipl)%m`, `pl_mass_up%m` | Whole-plant mass and its daily increment in `pl_partition` |

### Changes from SWAT 2009

- Equation 5:2.1.1 adds `0.05` to `lai` inside `Exp(-ext_coef * (lai + .05))`, allowing initial emergence biomass even when `lai == 0.`.
- `pl_community` hardcodes `comp_light = "n"` (leaving the multi-plant canopy-competition `else` block unreachable, with line 175 also forcing `htfac(ipl) = 1.`).

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §5:2.1.1, Eqs. 5:2.1.1–5:2.1.3 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- McCree, K.J. 1972. The action spectrum, absorption and quantum yield of photosynthesis in crop plants. Agric. Met. 9:191-216.
- Monsi, M. and T. Saeki. 1953. Uber den Lictfaktor in den Pflanzengesellschaften und sein Bedeutung fur die Stoffproduktion. Japan J. Bot. 14:22-52.
- Monteith, J.L. 1972. Solar radiation and productivity in tropical ecosystems. J. Appl. Ecol. 9:747-766.
- Monteith, J.L. 1977. Climate and the efficiency of crop production in Britian. Phil. Trans. Res. Soc. London Ser. B 281:277-329.
- Ross, J. 1975. Radiative transfer in plant communities. p. 13-55 _In_ J.L. Monteith (ed.) Vegetation and the atmosphere, Vol. 1. Academic Press, London.
- Stanhill, G. and M. Fuchs. 1977. The relative flux density of photosynthetically active radiation. J. Appl. Ecol. 14:317-322.
- Szeicz, G. 1974. Solar radiation for plant growth. J. Appl. Ecol. 11:617-636.
