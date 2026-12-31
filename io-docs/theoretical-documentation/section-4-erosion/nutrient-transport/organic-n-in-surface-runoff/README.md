# Organic N in Surface Runoff

Organic nitrogen attached to soil particles may be transported by surface runoff to the main channel. Because this form of nitrogen is associated with sediment loading from the HRU, changes in sediment yield are reflected directly in organic nitrogen loading. The amount of organic nitrogen transported with sediment to the stream is calculated with a loading function developed by McElroy et al. (1976) and modified by Williams and Hann (1978):

$$orgN_{\text{surf}} = 0.001\,conc_{\text{orgN}}\,\frac{sed}{\text{area}_{\text{hru}}}\,\varepsilon_{\text{N:sed}} \qquad \text{4:2.2.1}$$

where:

* $orgN_{\text{surf}}$ is organic nitrogen transported to the main channel in surface runoff (kg N/ha),
* $conc_{\text{orgN}}$ is organic nitrogen concentration in the surface soil layer (g N/metric ton soil),
* $sed$ is daily sediment yield (metric tons),
* $\text{area}_{\text{hru}}$ is HRU area (ha), and
* $\varepsilon_{\text{N:sed}}$ is the nitrogen enrichment ratio (dimensionless; see [Enrichment Ratio](enrichment-ratio.md)).

### Static-Carbon Organic N Concentration

Under static soil carbon mode, surface organic nitrogen concentration is computed from active and stable humic nitrogen pools:

$$conc_{\text{orgN}} = 100\,\frac{orgN_{\text{sta},1} + orgN_{\text{act},1}}{\rho_b\,depth_1} \qquad \text{4:2.2.2}$$

where:

* $conc_{\text{orgN}}$ is organic nitrogen concentration in the surface soil layer (g N/metric ton soil),
* $orgN_{\text{sta},1}$ is stable humic organic N mass in the surface soil layer (kg N/ha),
* $orgN_{\text{act},1}$ is active humic organic N mass in the surface soil layer (kg N/ha),
* $\rho_b$ is first-layer bulk density ($\text{Mg/m}^{3}$), and
* $depth_1$ is first-layer depth (mm).

### Coupled Carbon and Organic N Transport

Under dynamic soil carbon cycling (see [Chapter 3:5 Carbon](../../../section-3-nutrients-pesticides/carbon/README.md)), surface organic nitrogen sums slow humus, passive humus, and above-ground residue nitrogen in Equation 4:2.2.2, and the routine additionally computes coupled sediment organic carbon loss and vertical and lateral microbial carbon movement (Zhang et al., 2013). The eroded fraction of surface fine-earth soil mass is:

$$f_{\text{ero}} = \frac{sed / \text{area}_{\text{hru}}}{M_{\text{soil},1} / 1000} \qquad \text{4:2.2.3}$$

where:

* $f_{\text{ero}}$ is the eroded fraction of surface soil mass (dimensionless),
* $sed$ is daily sediment yield (metric tons),
* $\text{area}_{\text{hru}}$ is HRU area (ha), and
* $M_{\text{soil},1}$ is fine-earth soil mass in layer 1 (kg/ha).

The non-microbial sediment organic carbon loss from layer 1 is:

$$C_{\text{sed}} = f_{\text{ero}}\,C_{\text{tot},1} \qquad \text{4:2.2.4}$$

where:

* $C_{\text{sed}}$ is eroded non-microbial organic C (kg C/ha),
* $f_{\text{ero}}$ is the eroded fraction of surface soil mass (dimensionless), and
* $C_{\text{tot},1}$ is total non-microbial layer-1 organic C (kg C/ha).

Microbial biomass carbon mobilized from layer 1 is governed by an exponential partitioning relation:

$$C_{\text{loss,mic}} = C_{\text{mic},1}\left(1 - \exp\!\left[-\frac{w_{\text{tot}}}{V_{\text{ul},1} + k_{d,\text{C}}}\right]\right) \qquad \text{4:2.2.5}$$

where:

* $C_{\text{loss,mic}}$ is mobilized layer-1 microbial C (kg C/ha),
* $C_{\text{mic},1}$ is total layer-1 microbial C (kg C/ha),
* $w_{\text{tot}} = Q_{\text{surf}} + w_{\text{perc},1} + Q_{\text{lat},1}$ is total water outflow from layer 1 (mm H2O),
* $V_{\text{ul},1}$ is layer-1 drainable porosity volume (mm H2O), and
* $k_{d,\text{C}} = 0.0001\,k_{oc}\,C_{\text{tot,all},1}$ is the carbon sorption term (mm H2O), with $k_{oc}$ the organic carbon partition coefficient and $C_{\text{tot,all},1}$ total layer-1 organic C including microbial C (kg C/ha).

Mobilized microbial carbon is partitioned among vertical percolation, horizontal surface runoff plus lateral flow, and sediment enrichment, followed by subsurface microbial carbon leaching through deeper soil layers.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Sediment organic N loading | 4:2.2.1 | Direct ([`nut_orgn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_orgn.f90#L34-L65) for `cswat == 0`; [`nut_orgnc2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_orgnc2.f90#L66-L92) for `cswat == 2`). Uses `erorgn` when `> 0.001` or `enratio` from `pest_enrsb`. |
| Surface organic N concentration | 4:2.2.2 | Dual-mode (`nut_orgn` sums `hsta(1)%n + hact(1)%n`; `nut_orgnc2` sums `hp(1)%n + hs(1)%n + abg_rsd_tot%n`). |
| Coupled soil and microbial C transport | 4:2.2.3–4:2.2.5 | New in SWAT+ (`nut_orgnc2` when `cswat == 2`). Caps `ero_fr` at `0.9`, excludes rock fraction from fine-earth `sol_mass`, and routes microbial C across layers `2..nly`. |

Depending on `bsn_cc%cswat` (dispatched by `hru_control`; see [Carbon Sub-model Description](../../../section-3-nutrients-pesticides/carbon/sub-model-description.md)), SWAT+ executes either static `nut_orgn` (`cswat == 0`) or coupled CENTURY/SWAT-C `nut_orgnc2` (`cswat == 2`). Both routines read `phys(1)%d` (split to `10.` mm in [`soils_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soils_init.f90#L96) when the input first layer exceeds `19.5` mm) and scale soil mass equivalently (`10000. * bd * d` in `nut_orgn` vs. `bd * d / 100.` with `.001` scaling in `nut_orgnc2`). Static `nut_orgn` excludes fresh soil residue N from Equation 4:2.2.2.

Static-carbon sediment organic N removal executes in [`nut_orgn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_orgn.f90#L34-L65):

[`nut_orgn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_orgn.f90#L34-L65)

```fortran
      orgn_kgha = soil1(j)%hsta(1)%n + soil1(j)%hact(1)%n
      !! kg/ha = t/m3 * mm * 10,000 m2/ha * m/1000 mm * 1000 kg/t
      wt1 = 10000. * soil(j)%phys(1)%bd * soil(j)%phys(1)%d

      if (hru(j)%hyd%erorgn > .001) then
        er = hru(j)%hyd%erorgn
      else
        er = enratio
      end if

      frac = orgn_kgha * er / wt1

      !! HRU calculations
      !! kg/ha = t / ha * 1000. kg/t
      sedorgn(j) = 1000. * frac * sedyld(j) / hru(j)%area_ha

      !! update soil nitrogen pools only for HRU calculations
      if (orgn_kgha > 1.e-6) then
       soil1(j)%hact(1)%n = soil1(j)%hact(1)%n - sedorgn(j) * (soil1(j)%hact(1)%n / orgn_kgha)
       soil1(j)%hsta(1)%n = soil1(j)%hsta(1)%n - sedorgn(j) * (soil1(j)%hsta(1)%n / orgn_kgha)

       if (soil1(j)%hact(1)%n < 0.) then
         sedorgn(j) = sedorgn(j) + soil1(j)%hact(1)%n
         soil1(j)%hact(1)%n = 0.
       end if

       if (soil1(j)%hsta(1)%n < 0.) then
         sedorgn(j) = sedorgn(j) + soil1(j)%hsta(1)%n
         soil1(j)%hsta(1)%n = 0.
       end if

      end if
```

Under CENTURY/SWAT-C (`bsn_cc%cswat == 2`), [`nut_orgnc2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_orgnc2.f90#L66-L101) computes organic N detachment and pool updates (line 102 resets `c_microb_sed = 0.` before the carbon block):

[`nut_orgnc2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_orgnc2.f90#L66-L101)

```fortran
      c_ly1 = soil1(j)%hp(1)%n + soil1(j)%hs(1)%n + pl_mass(j)%abg_rsd_tot%n
      !! wt = sol_bd(1,j) * sol_z(1,j) * 10. (tons/ha) -> wt1 = wt/1000
      wt1 = soil(j)%phys(1)%bd * soil(j)%phys(1)%d / 100.

      if (hru(j)%hyd%erorgn > .001) then
        er = hru(j)%hyd%erorgn
      else
        er = enratio
      end if

      !! organic n leaving hru
      conc = c_ly1 * er / wt1
      sedorgn(j) = .001 * conc * sedyld(j) / hru(j)%area_ha

      !! update soil carbon organic nitrogen pools
      if (c_ly1 > 1.e-6) then
        n_left_rto = (1. - sedorgn(j) / c_ly1)
        soil1(j)%tot(1)%n = soil1(j)%tot(1)%n * n_left_rto
        soil1(j)%hs(1)%n = soil1(j)%hs(1)%n * n_left_rto
        soil1(j)%hp(1)%n = soil1(j)%hp(1)%n * n_left_rto
        do ipl = 1, pcom(j)%npl
          pl_mass(j)%abg_rsd(1)%n =   pl_mass(j)%abg_rsd(1)%n * n_left_rto
        end do
        soil1(j)%meta(1)%n = soil1(j)%meta(1)%n * n_left_rto
        soil1(j)%str(1)%n = soil1(j)%str(1)%n * n_left_rto
        soil1(j)%lig(1)%n = soil1(j)%lig(1)%n * n_left_rto
      end if

      !! Calculate runoff and leached C&N from microbial biomass
      latc_clyr = 0.
      sol_mass = (soil(j)%phys(1)%d / 1000.) * 10000. * soil(j)%phys(1)%bd * 1000. * (1- soil(j)%phys(1)%rock / 100.)

      c_surlat = 0.
      c_vert = 0.
      c_microb = 0.
      c_sed = 0.
```

Sediment, runoff, lateral, and vertical organic C losses execute immediately afterward in [`nut_orgnc2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_orgnc2.f90#L107-L180):

[`nut_orgnc2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_orgnc2.f90#L107-L180)

```fortran
      soil1(j)%tot(1)%c = soil1(j)%hp(1)%c + soil1(j)%hs(1)%c + soil1(j)%meta(1)%c + soil1(j)%str(1)%c !Total organic carbon in layer 1
      ero_fr = MIN((sedyld(j)/hru(j)%area_ha) / (sol_mass / 1000.),.9) !fraction of soil erosion of total soil mass
      c_sed = ero_fr * soil1(j)%tot(1)%c
      soil1(j)%tot(1)%c = soil1(j)%tot(1)%c * (1.- ero_fr)
      soil1(j)%hs(1)%c = soil1(j)%hs(1)%c * (1.- ero_fr)
      soil1(j)%hp(1)%c = soil1(j)%hp(1)%c * (1.- ero_fr)
      do ipl = 1, pcom(j)%npl
        pl_mass(j)%abg_rsd(ipl)%c = pl_mass(j)%abg_rsd(ipl)%c * (1.- ero_fr)
      end do

      !! microbial carbon loss with runoff and sediment - first soil layer
      if (soil1(j)%microb(1)%c > .01) then
        !KOC FOR CARBON LOSS IN WATER AND SEDIMENT(500._1500.) KD = KOC * C
        koc = cb_wtr_coef%prmt_21
        soil1(j)%tot(1)%c = soil1(j)%str(1)%c + soil1(j)%meta(1)%c + soil1(j)%hp(1)%c +  &
                                                 soil1(j)%hs(1)%c + soil1(j)%microb(1)%c
        c_microb_fac = .0001 * koc * soil1(j)%tot(1)%c
        flo_loss_co = soil(j)%phys(1)%ul + c_microb_fac
        flo_tot = surfq(j) + soil(j)%ly(1)%prk + soil(j)%ly(1)%flat
        c_microb_loss = 0.
        if (flo_tot > 1.E-10) then
          !loss of biomass C
          c_microb_loss = soil1(j)%microb(1)%c * (1. - EXP(-flo_tot / flo_loss_co))
          !! cb_wtr_coef%prmt_44 is the ratio of soluble C conc - runoff/perc (0.1-1.)
          vert_conc = c_microb_loss / (soil(j)%ly(1)%prk + cb_wtr_coef%prmt_44 * (surfq(j) +  &
                                                                        soil(j)%ly(1)%flat))
          horiz_conc = cb_wtr_coef%prmt_44 * vert_conc
          c_vert = vert_conc * soil(j)%ly(1)%prk
          soil1(j)%microb(1)%c = soil1(j)%microb(1)%c - c_microb_loss
          c_surlat = vert_conc * (surfq(j) + soil(j)%ly(1)%flat)
          !! microbial carbon loss with sediment
          if (ero_fr > 0.) then
            c_horiz = c_microb_fac * soil1(j)%microb(1)%c / flo_loss_co
            c_microb_sed = ero_fr * c_horiz
          end if
        end if
      end if

      soil1(j)%microb(1)%c = soil1(j)%microb(1)%c - c_microb_sed
      soil1(j)%tot(1)%c = soil1(j)%str(1)%c + soil1(j)%meta(1)%c + soil1(j)%hp(1)%c +        &
                                                soil1(j)%hs(1)%c + soil1(j)%microb(1)%c
      hsc_d(j)%surq_c = c_surlat * (surfq(j) / (surfq(j) + soil(j)%ly(1)%flat + 1.e-6))

      soil(j)%ly(1)%latc = c_surlat * (soil(j)%ly(1)%flat / (surfq(j) + soil(j)%ly(1)%flat + &
                                                                                      1.e-6))
      soil(j)%ly(1)%percc = c_vert
      hsc_d(j)%sed_c = c_sed + c_microb_sed

      !! percolation and lateral flow of microbial carbon in lower soil layers
      do ly = 2, soil(j)%nly
        c_microb_perc = soil1(j)%microb(ly)%c + c_vert
        c_vert = 0.
        if (c_microb_perc >=.01) then
          flo_tot = soil(j)%ly(ly)%prk + soil(j)%ly(ly)%flat
          if (flo_tot > 0.) then
            c_vert = c_microb_perc * (1. - EXP(-flo_tot / (soil(j)%phys(ly)%por *         &
                                       soil(j)%phys(ly)%thick - soil(j)%phys(ly)%wpmm)))
          end if
        end if
        soil(j)%ly(ly)%latc = c_vert * (soil(j)%ly(ly)%flat/(soil(j)%ly(ly)%prk +         &
                                                             soil(j)%ly(ly)%flat+1.e-6))
        soil(j)%ly(ly)%percc = c_vert - soil(j)%ly(ly)%latc
        soil1(j)%microb(ly)%c = c_microb_perc - c_vert

        !! calculate carbon in percolate and lateral flow
        if (ly == soil(j)%nly) then
          hsc_d(j)%perc_c = soil(j)%ly(ly)%percc
        end if
        latc_clyr = latc_clyr + soil(j)%ly(ly)%latc

        soil1(j)%tot(ly)%c = soil1(j)%str(ly)%c + soil1(j)%meta(ly)%c + soil1(j)%hp(ly)%c +   &
                                                    soil1(j)%hs(ly)%c + soil1(j)%microb(ly)%c
        soil1(j)%seq(ly)%c = soil1(j)%hp(ly)%c + soil1(j)%hs(ly)%c + soil1(j)%microb(ly)%c
      end do
```

Four implementation discrepancies apply in [`nut_orgnc2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_orgnc2.f90#L82-L182) from source reading: lines 86–88 scale `pl_mass(j)%abg_rsd(1)%n` repeatedly using index `1` instead of loop counter `ipl`; lines 82–92 apply `n_left_rto = 1. - sedorgn(j) / c_ly1` without a `>= 0.` clamp; `c_surlat` on line 136 multiplies by `vert_conc` instead of `horiz_conc` (ignoring `cb_wtr_coef%prmt_44`, [prmt\_44](../../../../introduction-1/carbon/carbon.bsn/prmt_44.md) in `carbon.bsn`); and `hsc_d(j)%latq_c = latc_clyr` (line 182) sums layers `2..nly` while omitting layer 1 (`soil(j)%ly(1)%latc`).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $orgN_{\text{surf}}$ | `sedorgn(j)` | Calculated in [`nut_orgn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_orgn.f90#L48) or [`nut_orgnc2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_orgnc2.f90#L78) (kg N/ha) |
| $conc_{\text{orgN}}$ | `100. * orgn_kgha / (bd * d)` or `conc` (`c_ly1 / wt1`) | Surface organic N concentration (g N/metric ton soil) |
| $sed$ | `sedyld(j)` | Daily HRU sediment yield (metric tons); see [Chapter 4:1](../../sediment/README.md) |
| $\text{area}_{\text{hru}}$ | `hru(j)%area_ha` | Copied from `ob(iob)%area_ha` ([area](../../../../introduction-1/connectivity/hru.con/area.md) in `hru.con`) |
| $\varepsilon_{\text{N:sed}}$ | `er` (`hru(j)%hyd%erorgn` or `enratio`) | [orgn\_enrich](../../../../introduction-1/hydrology/hydrology.hyd/orgn_enrich.md) or [Enrichment Ratio](enrichment-ratio.md) |
| $orgN_{\text{sta},1}$, $orgN_{\text{act},1}$ | `soil1(j)%hsta(1)%n`, `soil1(j)%hact(1)%n` | Humic N pools under `cswat == 0` (kg N/ha) |
| $\rho_b$, $depth_1$ | `soil(j)%phys(1)%bd`, `soil(j)%phys(1)%d` | [bd](../../../../introduction-1/soils/soils.sol/bd.md), [dp](../../../../introduction-1/soils/soils.sol/dp.md) in `soils.sol` ($\text{Mg/m}^{3}$, mm) |
| $f_{\text{ero}}$ | `ero_fr` (capped at `0.9`) | Eroded fine-earth fraction in [`nut_orgnc2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_orgnc2.f90#L108) |
| $M_{\text{soil},1}$ | `sol_mass` | Fine-earth layer-1 soil mass in [`nut_orgnc2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_orgnc2.f90#L96) (kg/ha) |
| $C_{\text{sed}}$ | `c_sed` (added with `c_microb_sed` into `hsc_d(j)%sed_c`) | Calculated daily in [`nut_orgnc2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_orgnc2.f90#L109) (kg C/ha) |
| $C_{\text{tot},1}$, $C_{\text{tot,all},1}$ | `soil1(j)%tot(1)%c` (before vs. after adding `microb(1)%c`) | Layer-1 organic C pools in [`nut_orgnc2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_orgnc2.f90#L107-L122) (kg C/ha) |
| $C_{\text{loss,mic}}$, $C_{\text{mic},1}$ | `c_microb_loss`, `soil1(j)%microb(1)%c` | Mobilized and stored layer-1 microbial C (kg C/ha) |
| $w_{\text{tot}}$ | `flo_tot` (`surfq + prk + flat`) | Total layer-1 water outflow (mm H2O) |
| $V_{\text{ul},1}$ | `soil(j)%phys(1)%ul` | Layer-1 drainable porosity volume (mm H2O) |
| $k_{d,\text{C}}$ | `c_microb_fac` | Carbon sorption term in [`nut_orgnc2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_orgnc2.f90#L123) (mm H2O) |
| $k_{oc}$ | `cb_wtr_coef%prmt_21` | [prmt\_21](../../../../introduction-1/carbon/carbon.bsn/prmt_21.md) in `carbon.bsn` |

### Changes from SWAT 2009

* Preserves Equations 4:2.2.1 and 4:2.2.2 in static-carbon mode, using the first HRU soil layer (split to 10 mm during initialization when the input first layer exceeds 19.5 mm) and omitting fresh soil residue nitrogen from the static pool sum.
* Adds a coupled carbon and organic nitrogen surface-runoff mode (Equations 4:2.2.3–4:2.2.5) that includes above-ground residue nitrogen, eroded non-microbial organic carbon, and microbial carbon partitioning across soil layers.

### Related literature

* McElroy, A. D., S. Y. Chiu, J. W. Nebgen, A. Aleti, and F. W. Bennett. (1976). *Loading functions for assessment of water pollution from nonpoint sources*. Environmental Protection Technology Series, EPA 600/2-76-151.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:2.2, Eqs. 4:2.2.1–4:2.2.2, p. 271. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=296)
* Williams, J. R., and R. W. Hann. (1978). *Optimal operation of large agricultural watersheds with water quality constraints*. Texas Water Resources Institute, Technical Report No. 96.
* Zhang, X., R. C. Izaurralde, J. G. Arnold, J. R. Williams, and R. Srinivasan. (2013). Modifying the Soil and Water Assessment Tool to simulate cropland carbon flux: model development and initial evaluation. *Science of the Total Environment*, 463–464, 810–822. [DOI](https://doi.org/10.1016/j.scitotenv.2013.06.056)
