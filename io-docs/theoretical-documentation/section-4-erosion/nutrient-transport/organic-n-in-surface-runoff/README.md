# Organic N in Surface Runoff

Organic N attached to soil particles is transported by surface runoff and eroded sediment to the main channel using a sediment-loading function (McElroy et al., 1976; Williams and Hann, 1978):

$$orgN_{\text{surf}} = 0.001\,conc_{\text{orgN}}\,\frac{sed}{area_{hru}}\,\varepsilon_{\text{N:sed}} \qquad \text{4:2.2.1}$$

where:
* $orgN_{\text{surf}}$ is organic nitrogen transported with sediment in surface runoff ($\text{kg N/ha}$),
* $conc_{\text{orgN}}$ is organic nitrogen concentration in the surface soil layer ($\text{g N/metric ton soil}$),
* $sed$ is daily sediment yield (metric tons),
* $area_{hru}$ is HRU area (ha),
* $\varepsilon_{\text{N:sed}}$ is the nitrogen enrichment ratio (dimensionless; see [Enrichment Ratio](enrichment-ratio.md)).

Under static soil carbon mode, surface organic N concentration is computed from active and stable humic N pools:

$$conc_{\text{orgN}} = 100\,\frac{orgN_{\text{sta},1} + orgN_{\text{act},1}}{\rho_b\,depth_1} \qquad \text{4:2.2.2}$$

where $orgN_{\text{sta},1}$ and $orgN_{\text{act},1}$ are stable and active humic organic N masses in the surface soil layer ($\text{kg N/ha}$), $\rho_b$ is first-layer bulk density ($\text{Mg/m}^{3}$), and $depth_1$ is first-layer depth ($\text{mm}$). Under dynamic CENTURY/SWAT-C cycling (see [Chapter 3:5 Carbon](../../../section-3-nutrients-pesticides/carbon/README.md)), surface organic N includes slow humus, passive humus, and above-ground residue N, and the routine also calculates coupled sediment organic carbon loss and vertical/lateral microbial carbon movement (Zhang et al., 2013):

$$f_{\text{ero}} = \frac{sed / area_{hru}}{M_{\text{soil},1} / 1000}, \qquad C_{\text{sed}} = f_{\text{ero}}\,C_{\text{tot},1}$$

$$C_{\text{loss,mic}} = C_{\text{mic},1}\left(1 - \exp\!\left[-\frac{w_{\text{tot}}}{V_{\text{ul},1} + k_{d,\text{C}}}\right]\right)$$

where:
* $f_{\text{ero}}$ is the eroded fraction of surface soil mass (dimensionless),
* $M_{\text{soil},1}$ is fine-earth soil mass in layer 1 ($\text{kg/ha}$),
* $C_{\text{sed}}$ and $C_{\text{tot},1}$ are eroded organic C ($\text{kg C/ha}$) and total non-microbial layer-1 organic C ($\text{kg C/ha}$),
* $C_{\text{loss,mic}}$ and $C_{\text{mic},1}$ are mobilized and total layer-1 microbial C ($\text{kg C/ha}$),
* $w_{\text{tot}} = Q_{\text{surf}} + w_{\text{perc},1} + Q_{\text{lat},1}$ is total water outflow from layer 1 ($\text{mm}$), $V_{\text{ul},1}$ is layer-1 drainable porosity ($\text{mm}$), and $k_{d,\text{C}} = 0.0001\,k_{oc}\,C_{\text{tot},1}$ is the carbon sorption term ($\text{mm}$). Mobilized microbial C is partitioned between vertical percolation, horizontal runoff plus lateral flow, and sediment enrichment, followed by subsurface microbial C leaching in deeper layers.

### Source Code Implementation

**Classification: Dual-mode (`cswat == 0` vs `cswat == 2`).** Depending on `bsn_cc%cswat` (dispatched by `hru_control`; see [Carbon Changes](../../../section-3-nutrients-pesticides/carbon/changes-from-previous-version.md)), SWAT+ executes either static `nut_orgn` or coupled CENTURY/SWAT-C `nut_orgnc2`. Note that `nut_orgn` excludes fresh soil residue `rsd` N from Equation 4:2.2.2 (`L34`), and both routines read `phys(1)%d` (the full depth of soil layer 1, replacing the 10 mm surface slice of SWAT 2009) and scale `wt1` identically (`10000. * bd * d` in `nut_orgn` vs `bd * d / 100.` plus `.001 * ...` in `nut_orgnc2`).

Static-carbon sediment organic N removal executes in [`nut_orgn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_orgn.f90#L34-L65):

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

Under CENTURY/SWAT-C (`bsn_cc%cswat == 2`), [`nut_orgnc2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_orgnc2.f90#L66-L101) computes organic N detachment and pool updates (notice line 87 updates `pl_mass(j)%abg_rsd(1)%n` using index `1` instead of loop counter `ipl`):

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

Sediment, runoff, lateral, and vertical organic C losses in [`nut_orgnc2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_orgnc2.f90#L107-L180) execute immediately afterward:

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

Notice in `nut_orgnc2` lines 131–136 (from source reading): `horiz_conc` is computed with `prmt_44 * vert_conc`, but `c_surlat` on line 136 multiplies by `vert_conc` instead of `horiz_conc`, and `hsc_d(j)%latq_c = latc_clyr` (`L182`) sums layers `2..nly` while omitting layer 1 (`soil(j)%ly(1)%latc`). Also note lines 113–115 and `L82-L92` update `abg_rsd` pools without a non-negativity guard if `sedorgn > c_ly1`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $orgN_{\text{surf}}$ (kg N/ha) | `sedorgn(j)` | Calculated in `nut_orgn` or `nut_orgnc2` |
| $orgN_{\text{sta},1}$, $orgN_{\text{act},1}$ (kg N/ha) | `soil1(j)%hsta(1)%n`, `soil1(j)%hact(1)%n` | Humic N pools under `cswat == 0` |
| $\varepsilon_{\text{N:sed}}$ | `er` (`hru(j)%hyd%erorgn` or `enratio`) | [orgn\_enrich](../../../../introduction-1/hydrology/hydrology.hyd/orgn_enrich.md) or [Enrichment Ratio](enrichment-ratio.md) |
| $\rho_b$ ($\text{Mg/m}^{3}$), $depth_1$ (mm) | `soil(j)%phys(1)%bd`, `soil(j)%phys(1)%d` | [bd](../../../../introduction-1/soils/soils.sol/bd.md), [dp](../../../../introduction-1/soils/soils.sol/dp.md) in `soils.sol` |
| $k_{oc}$, runoff/perc ratio | `cb_wtr_coef%prmt_21`, `cb_wtr_coef%prmt_44` | [prmt\_21](../../../../introduction-1/carbon/carbon.bsn/prmt_21.md), [prmt\_44](../../../../introduction-1/carbon/carbon.bsn/prmt_44.md) in `carbon.bsn` |
| $C_{\text{sed}}$, $C_{\text{surq}}$, $C_{\text{perc}}$ (kg C/ha) | `hsc_d(j)%sed_c`, `%surq_c`, `%perc_c` | Calculated daily in `nut_orgnc2` |

### Related literature

McElroy et al. (1976) and Williams and Hann (1978) formulated Equations 4:2.2.1 and 4:2.2.2, and Zhang et al. (2013) introduced the coupled CENTURY/SWAT-C organic carbon and nitrogen detachment and microbial leaching equations in `nut_orgnc2`.

### Changes from SWAT 2009

SWAT+ keeps Equations 4:2.2.1 and 4:2.2.2 in `nut_orgn` using the full depth of layer 1 (`phys(1)%d`) rather than a 10 mm layer and omitting fresh residue N in static mode, while adding `nut_orgnc2` for `cswat == 2` to compute sediment organic C, residue N/C loss, and microbial C leaching across the profile.
