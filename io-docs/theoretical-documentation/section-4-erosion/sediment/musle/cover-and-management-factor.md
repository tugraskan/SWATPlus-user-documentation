# Cover and Management Factor

The USLE cover and management factor, $C_{USLE}$, is defined as the ratio of soil loss from land cropped under specified conditions to the corresponding loss from clean-tilled, continuous fallow (Wischmeier and Smith, 1978). Plant canopy reduces rainfall kinetic energy by intercepting raindrops, while surface residue intercepts drops near the soil surface and obstructs overland runoff velocity and transport capacity.

Because surface residue and living plant biomass change throughout the year, SWAT+ updates $C_{USLE}$ daily from surface crop residue and above-ground plant biomass using an exponential cover formulation:

$$S_{\text{rsd}} = \sum_{ipl=1}^{n_{pl}} 2\,f_{\text{rsd},ipl}\,\frac{M_{\text{rsd},ipl} + 1}{1000}, \qquad S_{\text{bio}} = \sum_{ipl=1}^{n_{pl}} f_{\text{bio},ipl}\,\frac{M_{\text{ag},ipl}}{1000}$$

$$C_{USLE} = \exp\!\left(-S_{\text{rsd}}\right)\exp\!\left(-S_{\text{bio}}\right)$$

where:
* $C_{USLE}$ is the daily cover and management factor (dimensionless),
* $S_{\text{rsd}}$ is the community-summed residue cover exponent (dimensionless),
* $S_{\text{bio}}$ is the community-summed growing-biomass cover exponent (dimensionless),
* $n_{pl}$ is the number of plants in the HRU plant community,
* $f_{\text{rsd},ipl}$ and $f_{\text{bio},ipl}$ are plant-specific residue and biomass cover coefficients (dimensionless),
* $M_{\text{rsd},ipl}$ is the above-ground surface residue mass for plant $ipl$ ($\text{kg/ha}$),
* $M_{\text{ag},ipl}$ is the standing above-ground living biomass for plant $ipl$ ($\text{kg/ha}$).

### Source Code Implementation

**Classification: Modified.** SWAT+ replaces the SWAT 2009 `rsd_surf` and `usle_c_min` equation (legacy Equation 4:1.1.10) with an APEX-style community residue-plus-biomass exponential product in `ero_cfactor`, bounding each factor to `[1.e-8, 1.]` and their product `c` to a floor of `1.e-10`.

Daily cover factor calculation is performed in [`ero_cfactor.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_cfactor.f90#L55-L80):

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

Notice `ero_cfactor` adds `1. kg/ha` inside `(pl_mass(j)%abg_rsd(ipl)%m + 1.)`, uses `exp_w` (which returns 0 below `-80`), and leaves `grcov_frac` at `0.` (`ero_output%ero_d%grcov_frac = 0.`). The APEX-style equations above remain unnumbered pending section-wide renumbering.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $C_{USLE}$ | `usle_cfac(ihru)` (`c`) | Calculated daily in `ero_cfactor` |
| $f_{\text{rsd},ipl}$ | `pldb(idp)%ero_rsdfac` | [ero\_rsdfac](../../../../introduction-1/databases/plants.plt/ero_rsdfac.md) in `plants.plt` |
| $f_{\text{bio},ipl}$ | `pldb(idp)%ero_biofac` | [ero\_biofac](../../../../introduction-1/databases/plants.plt/ero_biofac.md) in `plants.plt` |
| $M_{\text{rsd},ipl}$ (kg/ha) | `pl_mass(j)%abg_rsd(ipl)%m` | Surface plant residue dry mass |
| $M_{\text{ag},ipl}$ (kg/ha) | `pl_mass(j)%ab_gr(ipl)%m` | Standing above-ground plant biomass |
| $S_{\text{rsd}}$, $S_{\text{bio}}$ | `rsd_sumfac`, `ab_gr_t` | Summed across `pcom(j)%npl` plants |

### Related literature

Wischmeier and Smith (1978) defined $C_{USLE}$ relative to clean-tilled continuous fallow, and Williams (1995) / Arnold and Williams (1995) documented earlier SWAT/EPIC residue cover formulations; SWAT+ adapts the APEX exponential residue-plus-biomass cover calculation.

### Changes from SWAT 2009

SWAT 2009 calculated $C_{USLE} = \exp\!\left[(\ln 0.8 - \ln C_{USLE,mn})\exp(-0.00115\,rsd_{surf}) + \ln C_{USLE,mn}\right]$ (Equation 4:1.1.10) with $C_{USLE,mn} = 1.463\ln C_{USLE,aa} + 0.1034$ (Equation 4:1.1.11). SWAT+ removes the `usle_c_min` interpolation and computes $C_{USLE}$ directly across multi-plant communities from surface residue and standing biomass using `ero_rsdfac` and `ero_biofac`.
