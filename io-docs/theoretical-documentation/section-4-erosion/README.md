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

**Classification: Overview.** This section overview owns no numbered theory equations. It owns the HRU surface hydrograph constituent assembly block executed after upland erosion, nutrient, pesticide, pathogen, and lag routines complete, transferring upland sediment and nutrient loads to the HRU surface outflow hydrograph. Individual process equations and routine dispatches are owned by the five chapter overviews and process pages linked above.

| Process | Relationship to current SWAT+ code |
| --- | --- |
| Sediment yield and lag | Active (`ero_ysed`, `ero_cfactor`, `ero_eiusle`, `stor_surfstor`, `swr_latsed`); see [Chapter 4:1](sediment/README.md). |
| Nutrient transport and lag | Active (`nut_nlch`, `nut_orgn`/`nut_orgnc2`, `nut_solp`, `nut_psed`, `stor_surfstor`, `swr_substor`); see [Chapter 4:2](nutrient-transport/README.md). |
| Pesticide transport | Active partitioning/transport (`pest_lch`, `pest_pesty`), unlagged in `stor_surfstor`/`swr_substor`; see [Chapter 4:3](pesticide-transport/README.md). |
| Pathogen transport | Active in `path_ls_runoff` with `%surq` overwrite/zeroing in `hru_hyds` and unimplemented `surf_bs(9:12,:)` lag; see [Chapter 4:4](bacteria-transport/README.md). |
| Water quality parameters | Unconditional daily execution (`swr_subwq`) computing `chl_a`, `cbodu`, `doxq`; see [Chapter 4:5](water-quality-parameters/README.md). |
| Surface hydrograph loading | Direct. Transfers HRU daily sediment and nutrient loads (including `tilelabp`) into surface outflow hydrograph slot `3`. |

During HRU hydrograph assembly, [`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L67-L72) loads upland sediment, organic N, sediment-attached P, surface nitrate, and soluble plus tile P into surface hydrograph slot `3`:

```fortran
      ob(icmd)%hd(3)%sed = sedyld(j)                  !!sedyld
      ob(icmd)%hd(3)%orgn = sedorgn(j) * cnv_kg       !!sedorgn
      ob(icmd)%hd(3)%sedp = (sedorgp(j) + sedminpa(j) +                 &
                        sedminps(j)) * cnv_kg         !!sedorgp & sedminps
      ob(icmd)%hd(3)%no3 = surqno3(j) * cnv_kg        !!surqno3 & latno3 & no3gw
      ob(icmd)%hd(3)%solp = (surqsolp(j) + hls_d(j)%tilelabp) * cnv_kg      !!surqsolp & sedminpa
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Surface sediment yield (metric tons) | `ob(icmd)%hd(3)%sed` | Assigned from `sedyld(j)` in `hru_hyds` |
| Surface organic N and P loads (kg) | `ob(icmd)%hd(3)%orgn`, `%sedp` | Scaled from `sedorgn`, `sedorgp`, `sedminpa`, `sedminps` via `cnv_kg` (`area_ha`) |
| Surface nitrate and soluble P loads (kg) | `ob(icmd)%hd(3)%no3`, `%solp` | Scaled from `surqno3` and `surqsolp + tilelabp` via `cnv_kg` (`area_ha`) |

### Related literature

Arnold et al. (1998) and Neitsch et al. (2011) describe the SWAT landscape erosion and nonpoint-source constituent transport framework. Individual equation citations appear on the chapter pages above.

### Changes from SWAT 2009

Relative to SWAT 2009, SWAT+ replaces empirical C-factor equations with APEX residue/biomass curves (`ero_cfactor`), runs dual-mode organic N/C transport (`nut_orgn` vs. `nut_orgnc2`), adds subsurface tile leaching for nitrate, labile P, and pesticides, drops surface/subsurface lag for pesticides and pathogens, and updates HRU chlorophyll a, CBOD, and dissolved oxygen in `swr_subwq`.
