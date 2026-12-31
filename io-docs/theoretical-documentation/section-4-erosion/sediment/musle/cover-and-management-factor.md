# Cover and Management Factor

The USLE cover and management factor, $C_{\text{USLE}}$, is defined as the ratio of soil loss from land cropped under specified conditions to the corresponding loss from clean-tilled, continuous fallow (Wischmeier and Smith, 1978). The plant canopy affects erosion by reducing the effective rainfall energy of intercepted raindrops. Water drops falling from the canopy may regain appreciable velocity, but it will be less than the terminal velocity of free-falling raindrops. The average fall height of drops from the canopy and the density of the canopy determine the reduction in rainfall energy expended at the soil surface. A given percentage of residue on the soil surface is more effective than the same percentage of canopy cover: residue intercepts falling raindrops so near the surface that drops regain no fall velocity, and it obstructs runoff flow, reducing its velocity and transport capacity.

Because surface residue and living plant biomass change throughout the growth cycle of the plant community, SWAT+ updates $C_{\text{USLE}}$ daily from surface crop residue and standing above-ground living biomass using an exponential cover formulation:

$$S_{\text{rsd}} = \sum_{ipl=1}^{n_{pl}} 2\,f_{\text{rsd},ipl}\,\frac{M_{\text{rsd},ipl} + 1}{1000} \qquad \text{4:1.1.10}$$

where:

* $S_{\text{rsd}}$ is the community-summed residue cover exponent (dimensionless),
* $n_{pl}$ is the number of plants in the HRU plant community (dimensionless),
* $f_{\text{rsd},ipl}$ is the plant-specific residue cover coefficient (dimensionless), and
* $M_{\text{rsd},ipl}$ is the above-ground surface residue mass for plant $ipl$ (kg/ha).

$$S_{\text{bio}} = \sum_{ipl=1}^{n_{pl}} f_{\text{bio},ipl}\,\frac{M_{\text{ag},ipl}}{1000} \qquad \text{4:1.1.11}$$

where:

* $S_{\text{bio}}$ is the community-summed growing-biomass cover exponent (dimensionless),
* $n_{pl}$ is the number of plants in the HRU plant community (dimensionless),
* $f_{\text{bio},ipl}$ is the plant-specific biomass cover coefficient (dimensionless), and
* $M_{\text{ag},ipl}$ is the standing above-ground living biomass for plant $ipl$ (kg/ha).

$$C_{\text{USLE}} = \exp\!\left(-S_{\text{rsd}}\right)\exp\!\left(-S_{\text{bio}}\right) \qquad \text{4:1.1.12}$$

where:

* $C_{\text{USLE}}$ is the daily cover and management factor (dimensionless),
* $S_{\text{rsd}}$ is the community-summed residue cover exponent (dimensionless), and
* $S_{\text{bio}}$ is the community-summed growing-biomass cover exponent (dimensionless).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Residue cover exponent | 4:1.1.10 | New in SWAT+. Sums `2. * ero_rsdfac * (abg_rsd + 1.) / 1000.` across all HRU plants in [`ero_cfactor.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_cfactor.f90#L55-L59). |
| Living biomass cover exponent | 4:1.1.11 | New in SWAT+. Sums `ero_biofac * ab_gr / 1000.` across all HRU plants in [`ero_cfactor.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_cfactor.f90#L55-L59). |
| Daily cover and management factor | 4:1.1.12 | Modified from SWAT 2009. Replaces legacy `4:1.1.10`–`4:1.1.11` with bounded exponential factors `[1.e-8, 1.]` and product floor `1.e-10`. |

SWAT+ replaces the SWAT 2009 minimum-$C$ and surface-residue interpolation with an APEX-derived community residue-and-biomass exponential product in [`ero_cfactor.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_cfactor.f90#L55-L80):

[`ero_cfactor.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_cfactor.f90#L55-L80)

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

      !! erosion output variables
      ero_output(j)%ero_d%c = c
      ero_output(j)%ero_d%rsd_m = pl_mass(j)%abg_rsd_tot%m
      ero_output(j)%ero_d%grcov_frac = grcov_frac
      ero_output(j)%ero_d%rsd_covfact = rsd_covfact
      ero_output(j)%ero_d%bio_covfact = bio_covfact

      usle_cfac(ihru) = c
```

[`ero_cfactor.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_cfactor.f90#L57-L76) adds `1. kg/ha` inside `(pl_mass(j)%abg_rsd(ipl)%m + 1.)`, evaluates exponentials through `exp_w` ([`utils.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/utils.f90#L76-L86), which returns `0.0` for arguments below `-80.0`), bounds `rsd_covfact` and `bio_covfact` to `[1.e-8, 1.]` with `c >= 1.e-10`, and leaves `grcov_frac` at `0.`. In [`plantparm_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plantparm_init.f90#L30-L31), the default fallback check meant for `ero_biofac` tests `ero_rsdfac <= 0.0` a second time and assigns `0.02` to `ero_rsdfac` (an unreachable branch after line 30 sets `ero_rsdfac = 0.75`), so an explicit `0.` input for `ero_biofac` is not replaced (struct defaults are `0.75` and `0.2` in [`plant_data_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_data_module.f90#L95-L96)). In addition, basin parameter `rsd_cover` is no longer read by `ero_cfactor`, and [`ero_ovrsed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_ovrsed.f90#L179-L193) evaluates the same formulation for overland flow detachment without the factor of `2.` on `ero_rsdfac`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $C_{\text{USLE}}$ | `usle_cfac(ihru)` (`c`) | Calculated daily in [`ero_cfactor.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_cfactor.f90#L71-L80) |
| $S_{\text{rsd}}$, $S_{\text{bio}}$ | `rsd_sumfac`, `ab_gr_t` | Summed across `pcom(j)%npl` plants in [`ero_cfactor.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_cfactor.f90#L55-L59) |
| $n_{pl}$ | `pcom(j)%npl` | Number of plants in the HRU plant community |
| $f_{\text{rsd},ipl}$ | `pldb(idp)%ero_rsdfac` | [ero\_rsdfac](../../../../introduction-1/databases/plants.plt/ero_rsdfac.md) in `plants.plt` (struct default `0.75`) |
| $f_{\text{bio},ipl}$ | `pldb(idp)%ero_biofac` | [ero\_biofac](../../../../introduction-1/databases/plants.plt/ero_biofac.md) in `plants.plt` (struct default `0.2`) |
| $M_{\text{rsd},ipl}$ (kg/ha) | `pl_mass(j)%abg_rsd(ipl)%m` | Surface plant residue dry mass |
| $M_{\text{ag},ipl}$ (kg/ha) | `pl_mass(j)%ab_gr(ipl)%m` | Standing above-ground living plant biomass |

### Changes from SWAT 2009

* Replaces SWAT 2009's single-species minimum-C interpolation, $C_{\text{USLE}} = \exp\left[(\ln 0.8 - \ln C_{\text{USLE,mn}})\exp(-0.00115\,rsd_{\text{surf}}) + \ln C_{\text{USLE,mn}}\right]$ (TR-406 Eq. 4:1.1.10) and $C_{\text{USLE,mn}} = 1.463\ln C_{\text{USLE,aa}} + 0.1034$ (TR-406 Eq. 4:1.1.11), with an exponential residue-and-biomass formulation summed across all plants in an HRU plant community (Equations 4:1.1.10–4:1.1.12).
* Eliminates use of the minimum cover factor input and the basin residue-cover parameter in the daily cover and management calculation, replacing them with plant-specific residue and biomass cover coefficients.

### Related literature

* Arnold, J. G., and J. R. Williams. (1995). SWRRB—A watershed scale model for soil and water resources management. In V. P. Singh (Ed.), *Computer Models of Watershed Hydrology* (pp. 847–908). Water Resources Publications.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:1.1, Eqs. 4:1.1.10–4:1.1.11, pp. 256–257. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=281)
* Williams, J. R. (1995). The EPIC model. In V. P. Singh (Ed.), *Computer Models of Watershed Hydrology* (pp. 909–1000). Water Resources Publications.
* Wischmeier, W. H., and D. D. Smith. (1978). *Predicting Rainfall Erosion Losses: A Guide to Conservation Planning*. Agriculture Handbook No. 537, USDA Science and Education Administration.
