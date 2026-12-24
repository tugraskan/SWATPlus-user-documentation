# Section 4: Erosion

<figure><img src="../../.gitbook/assets/image (1).png" alt=""><figcaption></figcaption></figure>

Transport of sediment, nutrients, pesticides, pathogens, and organic matter from land areas to water bodies is a consequence of soil weathering, rainfall impact, surface runoff, and subsurface drainage. Soil and water conservation planning requires quantitative models linking upland detachment and transport factors with downstream water quality loadings.

Section 4 reviews the five chapters describing HRU upland erosion and constituent transport processes to the stream network:

* [Chapter 4:1 Sediment](sediment/README.md): MUSLE/USLE sediment yield, soil erodibility ($K$), APEX-style cover and management ($C$), support practice ($P$), topographic ($LS$), coarse fragments, rainfall erosivity ($EI_{30}$), snow-cover attenuation, surface runoff lag, and lateral/tile sediment transport.
* [Chapter 4:2 Nutrient Transport](nutrient-transport/README.md): Nitrate extraction across surface runoff, tile drainage, lateral flow, and percolation; organic N and coupled C transport; soluble and sediment-attached phosphorus; CREAMS enrichment ratios; and surface/subsurface nutrient lag.
* [Chapter 4:3 Pesticide Transport](pesticide-transport/README.md): Solid-solution phase partitioning ($K_p$, $K_{oc}$), soluble transport across runoff/tile/lateral/percolation pathways, sorbed pesticide detachment, enrichment ratio, and unlagged pesticide delivery.
* [Chapter 4:4 Bacteria Transport](bacteria-transport/README.md): User-defined pathogen runoff extraction, sediment-bound pathogen loading, CREAMS enrichment ratio, and unimplemented surface bacteria lag.
* [Chapter 4:5 Water Quality Parameters](water-quality-parameters/README.md): Landscape chlorophyll a proxy, carbonaceous biological oxygen demand (CBOD), carbon enrichment, dissolved oxygen saturation, and CBOD oxygen attenuation.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Sediment yield and lag | — | Active (`ero_ysed`, `ero_cfactor`, `ero_eiusle`, `stor_surfstor`, `swr_latsed`); see [Chapter 4:1](sediment/README.md). |
| Nutrient transport and lag | — | Active (`nut_nlch`, `nut_orgn`/`nut_orgnc2`, `nut_solp`, `nut_psed`, `stor_surfstor`, `swr_substor`); see [Chapter 4:2](nutrient-transport/README.md). |
| Pesticide transport | — | Active partitioning and transport (`pest_lch`, `pest_pesty`), unlagged in `stor_surfstor` and `swr_substor`; see [Chapter 4:3](pesticide-transport/README.md). |
| Pathogen transport | — | Active in `path_ls_runoff` with `%surq` overwrite/zeroing in `hru_hyds` and unimplemented `surf_bs(9:12,:)` lag; see [Chapter 4:4](bacteria-transport/README.md). |
| Water quality parameters | — | Unconditional daily execution (`swr_subwq`) computing `chl_a`, `cbodu`, and `doxq`; see [Chapter 4:5](water-quality-parameters/README.md). |
| Surface hydrograph loading | — | Direct. Transfers HRU daily sediment (`sedyld`, metric tons) and scaled nutrient loads (`sedorgn`, `sedorgp + sedminpa + sedminps`, `surqno3`, `surqsolp + hls_d(j)%tilelabp` via `cnv_kg`, kg) into surface outflow hydrograph slot `3`. |

This section overview owns no numbered theory equations; individual process equations are owned by the five chapter pages linked above. After upland erosion, nutrient, pesticide, pathogen, and lag routines complete, [`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L67-L72) packs upland sediment, organic N, sediment-attached P, surface nitrate, and soluble plus tile P into surface hydrograph slot `3`:

[`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L67-L72)

```fortran
      ob(icmd)%hd(3)%sed = sedyld(j)                  !!sedyld
      ob(icmd)%hd(3)%orgn = sedorgn(j) * cnv_kg       !!sedorgn
      ob(icmd)%hd(3)%sedp = (sedorgp(j) + sedminpa(j) +                 &
                        sedminps(j)) * cnv_kg         !!sedorgp & sedminps
      ob(icmd)%hd(3)%no3 = surqno3(j) * cnv_kg        !!surqno3 & latno3 & no3gw
      ob(icmd)%hd(3)%solp = (surqsolp(j) + hls_d(j)%tilelabp) * cnv_kg      !!surqsolp & sedminpa
```

### Changes from SWAT 2009

Relative to SWAT 2009, SWAT+ replaces empirical C-factor equations with APEX residue/biomass curves (`ero_cfactor`), runs dual-mode organic N/C transport (`nut_orgn` vs. `nut_orgnc2`), adds subsurface tile leaching for nitrate, labile P, and pesticides, drops surface/subsurface lag for pesticides and pathogens, and updates HRU chlorophyll a, CBOD, and dissolved oxygen in `swr_subwq`.

### Related literature

* Arnold, J. G., R. Srinivasan, R. S. Muttiah, and J. R. Williams. (1998). Large area hydrologic modeling and assessment: Part I. Model development. *Journal of the American Water Resources Association*, 34(1), 73–89. [DOI](https://doi.org/10.1111/j.1752-1688.1998.tb05961.x)
* Bieger, K., J. G. Arnold, H. Rathjens, M. J. White, D. D. Bosch, P. M. Allen, M. Volk, and R. Srinivasan. (2017). Introduction to SWAT+, a completely restructured version of the Soil and Water Assessment Tool. *Journal of the American Water Resources Association*, 53(1), 115–130. [DOI](https://doi.org/10.1111/1752-1688.12482)
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 4. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
