# Cover and Management Factor

The USLE cover and management factor, $C_{\text{USLE}}$, is defined as the ratio of soil loss from land cropped under specified conditions to the corresponding loss from clean-tilled, continuous fallow (Wischmeier and Smith, 1978). The plant canopy affects erosion by reducing the effective rainfall energy of intercepted raindrops. Water drops falling from the canopy may regain appreciable velocity, but it will be less than the terminal velocity of free-falling raindrops. The average fall height of drops from the canopy and the density of the canopy determine the reduction in rainfall energy expended at the soil surface. A given percentage of residue on the soil surface is more effective than the same percentage of canopy cover: residue intercepts falling raindrops so near the surface that drops regain no fall velocity, and it obstructs runoff flow, reducing its velocity and transport capacity.

Because surface residue and living plant biomass change throughout the growth cycle of the plant community, SWAT+ updates $C_{\text{USLE}}$ daily from surface crop residue and standing above-ground living biomass using an exponential cover formulation:

$$S_{\text{rsd}} = \sum_{ipl=1}^{n_{pl}} 2\,f_{\text{rsd},ipl}\,\frac{M_{\text{rsd},ipl} + 1}{1000} \qquad \text{4:1.1.10}$$

where:

* $S_{\text{rsd}}$ is the community-summed residue cover exponent (dimensionless),
* $n_{pl}$ is the number of plants in the HRU plant community (dimensionless),
* $f_{\text{rsd},ipl}$ is the residue cover coefficient for plant $ipl$ (ha/metric ton), and
* $M_{\text{rsd},ipl}$ is the above-ground surface residue mass for plant $ipl$ (kg/ha).

$$S_{\text{bio}} = \sum_{ipl=1}^{n_{pl}} f_{\text{bio},ipl}\,\frac{M_{\text{ag},ipl}}{1000} \qquad \text{4:1.1.11}$$

where:

* $S_{\text{bio}}$ is the community-summed growing-biomass cover exponent (dimensionless),
* $n_{pl}$ is the number of plants in the HRU plant community (dimensionless),
* $f_{\text{bio},ipl}$ is the biomass cover coefficient for plant $ipl$ (ha/metric ton), and
* $M_{\text{ag},ipl}$ is the standing above-ground living biomass for plant $ipl$ (kg/ha).

$$C_{\text{USLE}} = \exp\!\left(-S_{\text{rsd}}\right)\exp\!\left(-S_{\text{bio}}\right) \qquad \text{4:1.1.12}$$

where:

* $C_{\text{USLE}}$ is the daily cover and management factor (dimensionless),
* $S_{\text{rsd}}$ is the community-summed residue cover exponent (dimensionless), and
* $S_{\text{bio}}$ is the community-summed growing-biomass cover exponent (dimensionless).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Residue cover exponent | 4:1.1.10 | New in SWAT+. Summed over every plant in the HRU. |
| Living biomass cover exponent | 4:1.1.11 | New in SWAT+. Summed over every plant in the HRU; see known implementation issues below. |
| Cover and management factor | 4:1.1.12 | Replaces the SWAT 2009 equations. Each exponential is kept between `1.e-8` and `1.`; see known implementation issues below. |

SWAT+ calculates the factor on days with surface runoff, just before [MUSLE](README.md) ([`surface.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L76-L79)):

[`ero_cfactor.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_cfactor.f90#L55-L71)

```fortran
      do ipl = 1, pcom(j)%npl
        idp = pcom(j)%plcur(ipl)%idplt
        rsd_sumfac = rsd_sumfac + 2. * pldb(idp)%ero_rsdfac * (pl_mass(j)%abg_rsd(ipl)%m + 1.) / 1000.
        ab_gr_t = ab_gr_t + pldb(idp)%ero_biofac * pl_mass(j)%ab_gr(ipl)%m / 1000.
      end do
      !ab_gr_t = pl_mass(j)%ab_gr(1)%m / 1000.
      !fg_frac = ab_gr_t / (ab_gr_t + exp_w(1.175 - 1.748 * ab_gr_t)

      rsd_covfact = exp_w(-rsd_sumfac)
      rsd_covfact = Max(1.e-8, rsd_covfact)
      rsd_covfact = Min(1., rsd_covfact)

      bio_covfact = exp_w(-ab_gr_t)
      bio_covfact = Max(1.e-8, bio_covfact)
      bio_covfact = Min(1., bio_covfact)

      c = Max(1.e-10, rsd_covfact * bio_covfact)
```

The result is [stored](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_cfactor.f90#L80) in `usle_cfac`. The 1 kg/ha added to each plant's residue has a negligible effect. An HRU with no plants has a factor of 1.

With the Green & Ampt option, the overland flow erosion calculation repeats this formula [without the factor of 2](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_ovrsed.f90#L179-L193) on residue. The factor also limits how much sediment from upslope can cross the HRU; see [Landscape Run-On](../../../section-2-hydrology/chapter-2-1-surface-runoff/2-1.6-landscape-run-on.md).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $C_{\text{USLE}}$ | `usle_cfac(ihru)` (`c`) | Calculated from the equation above |
| $S_{\text{rsd}}$, $S_{\text{bio}}$ | `rsd_sumfac`, `ab_gr_t` | Calculated from the equations above |
| $n_{pl}$ | `pcom(j)%npl` | Set by the plant community in [plant.ini](../../../../introduction-1/landuse-and-management/plant.ini/README.md) |
| $f_{\text{rsd},ipl}$ | `pldb(idp)%ero_rsdfac` | Input: [ero\_rsdfac](../../../../introduction-1/databases/plants.plt/ero_rsdfac.md) in `plants.plt`; a value of zero or less is [replaced with 0.75](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plantparm_init.f90#L30) |
| $f_{\text{bio},ipl}$ | `pldb(idp)%ero_biofac` | Input: [ero\_biofac](../../../../introduction-1/databases/plants.plt/ero_biofac.md) in `plants.plt` |
| $M_{\text{rsd},ipl}$ (kg/ha) | `pl_mass(j)%abg_rsd(ipl)%m` | Tracked daily for each plant |
| $M_{\text{ag},ipl}$ (kg/ha) | `pl_mass(j)%ab_gr(ipl)%m` | Tracked daily for each plant |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (2)</summary>

* **A biomass coefficient of zero is not replaced with a default:** the [default check](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plantparm_init.f90#L30-L31) meant for `ero_biofac` tests `ero_rsdfac` a second time. With an entered value of 0, the plant's living biomass gives no protection from erosion (from source reading).
* **Two basin settings have no effect:** [rsd\_cover](../../../../introduction-1/basin-1/parameters.bsn/rsd_cover.md) can still be [calibrated](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L464-L465) and [c\_fact](../../../../introduction-1/basin-1/codes.bsn/c_fact.md) is still read, but this calculation uses neither (from source reading).

</details>

### Changes from SWAT 2009

* SWAT 2009 calculated the factor from surface residue and a minimum factor for one land cover (Equations 4:1.1.10 and 4:1.1.11 in the report). SWAT+ uses the residue and living biomass of every plant in the HRU. The equation numbers on this page refer to the SWAT+ equations.
* The minimum cover factor is no longer an input. Each plant has a residue coefficient and a biomass coefficient instead.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:1.1.2, Eqs. 4:1.1.10–4:1.1.11, pp. 256–257. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=281)
* Wischmeier, W. H., and D. D. Smith. (1978). *Predicting Rainfall Erosion Losses: A Guide to Conservation Planning*. Agriculture Handbook No. 537, USDA Science and Education Administration.
