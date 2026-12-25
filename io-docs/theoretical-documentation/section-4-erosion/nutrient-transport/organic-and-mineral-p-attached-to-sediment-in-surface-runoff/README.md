# Organic and Mineral P Attached to Sediment in Surface Runoff

Organic and mineral phosphorus sorbed to soil particles in the surface soil layer are transported with eroded sediment in surface runoff. SWAT+ adapts the loading function developed by McElroy et al. (1976) and modified by Williams and Hann (1978) to calculate sediment-attached phosphorus transport and partition it across organic, active mineral, and stable mineral phosphorus pools.

The amount of phosphorus transported with sediment is calculated as:

$$sedP_{\text{surf}} = 0.001\,conc_{\text{sedP}}\,\frac{sed}{area_{hru}}\,\varepsilon_{\text{P:sed}} \qquad \text{4:2.4.1}$$

where:

- $sedP_{\text{surf}}$ is the sediment-attached phosphorus transported to the main channel in surface runoff ($\text{kg P/ha}$),
- $conc_{\text{sedP}}$ is the concentration of phosphorus attached to sediment in the top soil layer ($\text{g P/metric ton soil}$),
- $sed$ is the sediment yield on a given day (metric tons),
- $area_{hru}$ is the HRU area (ha), and
- $\varepsilon_{\text{P:sed}}$ is the phosphorus enrichment ratio (dimensionless).

The sediment-attached phosphorus concentration in layer 1 is calculated from the combined humic, manure/residue organic, active mineral, and stable mineral phosphorus pools:

$$conc_{\text{sedP}} = 100\,\frac{\left(minP_{\text{act},1} + minP_{\text{sta},1} + orgP_{\text{hum},1} + orgP_{\text{frsh},1}\right)}{\rho_{b,1}\,d_{1}} \qquad \text{4:2.4.2}$$

where:

- $conc_{\text{sedP}}$ is the concentration of phosphorus attached to sediment in the top soil layer ($\text{g P/metric ton soil}$),
- $minP_{\text{act},1}$ is the active mineral phosphorus in layer 1 ($\text{kg P/ha}$),
- $minP_{\text{sta},1}$ is the stable mineral phosphorus in layer 1 ($\text{kg P/ha}$),
- $orgP_{\text{hum},1}$ is the humic organic phosphorus in layer 1 ($\text{kg P/ha}$),
- $orgP_{\text{frsh},1}$ is the fresh/manure organic phosphorus in layer 1 ($\text{kg P/ha}$),
- $\rho_{b,1}$ is the bulk density of layer 1 ($\text{Mg/m}^{3}$), and
- $d_{1}$ is the thickness of layer 1 ($\text{mm}$).

The factor $100$ converts $\text{kg/ha}$ divided by $\text{Mg/m}^{3}\cdot\text{mm}$ (i.e., per $10\,\text{Mg/ha}$ per $\text{mm}$) into $\text{g/metric ton}$ ($10^{3}/10 = 100$), and the factor $0.001$ in Equation 4:2.4.1 converts $\text{g P/metric ton}\times\text{metric ton/ha}$ to $\text{kg P/ha}$.

In SWAT+, the total sediment-bound load is partitioned into organic phosphorus, active mineral phosphorus, and stable mineral phosphorus.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Sediment-attached P yield | 4:2.4.1 | Direct (`nut_psed`). Evaluates `1000. * frac * sedyld(j) / area_ha` using `erorgp` when `> 0.001` or `enratio` from `pest_enrsb`. |
| Surface sediment-P concentration and partitioning | 4:2.4.2 | Divergent (`nut_psed`). Double-counts `man(1)%p` in `sedp_attach`/`fr_orgp` (and double-subtracts it), and swaps `mp(1)%sta` vs. `mp(1)%act` fractions. |

In [`nut_psed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_psed.f90#L56-L64), SWAT+ sums the sediment-attached P pools in layer 1, computes pool fractions (`fr_orgp`, `fr_actmin`, `fr_stamin`), and calculates the soil mass of layer 1 (`wt1`, $\text{kg/ha}$):

[`nut_psed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_psed.f90#L56-L64)

```fortran
        sedp_attach = soil1(j)%hsta(1)%p + soil1(j)%man(1)%p + soil1(j)%man(1)%p + soil1(j)%mp(1)%sta + soil1(j)%mp(1)%act
        if (sedp_attach > 1.e-9) then
          fr_orgp = (soil1(j)%hsta(1)%p + soil1(j)%man(1)%p  + soil1(j)%man(1)%p) / sedp_attach
          fr_actmin = soil1(j)%mp(1)%sta / sedp_attach
          fr_stamin = soil1(j)%mp(1)%act / sedp_attach
        end if

        !! kg/ha = t/m3 * mm * 10,000 m2/ha * m/1000 mm * 1000 kg/t
        wt1 = 10000. * soil(j)%phys(1)%bd * soil(j)%phys(1)%d
```

After selecting the enrichment ratio (`er`, see [Enrichment Ratio](enrichment-ratio.md)), [`nut_psed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_psed.f90#L72-L105) evaluates Equations 4:2.4.1–4:2.4.2 (`frac * 1000. * sedyld / area_ha`) and updates the layer 1 soil P pools:

[`nut_psed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_psed.f90#L72-L105)

```fortran
        frac = sedp_attach * er / wt1
        !! kg/ha = t / ha * 1000. kg/t
        sedp = 1000. * frac * sedyld(j) / hru(j)%area_ha

        if (sedp > 1.e-9) then
          sedorgp(j) = sedp * fr_orgp
          sedminpa(j) = sedp * fr_actmin
          sedminpa(j) = amin1 (sedminpa(j), soil1(j)%mp(1)%act)
          soil1(j)%mp(1)%act = soil1(j)%mp(1)%act - sedminpa(j)
          sedminps(j) = sedp * fr_stamin
          sedminps(j) = amin1 (sedminps(j), soil1(j)%mp(1)%sta)
          soil1(j)%mp(1)%sta = soil1(j)%mp(1)%sta - sedminps(j)

          sed_orgp = soil1(j)%hsta(1)%p + soil1(j)%man(1)%p
          if (sed_orgp > 1.e-6) then
            sed_hump = sedorgp(j) * (soil1(j)%hsta(1)%p / sed_orgp)
            sed_hump = amin1 (sed_hump, soil1(j)%hsta(1)%p)
            soil1(j)%hsta(1)%p = soil1(j)%hsta(1)%p - sed_hump

            sed_manp = sedorgp(j) * (soil1(j)%man(1)%p / sed_orgp)
            sed_manp = amin1 (sed_manp, soil1(j)%man(1)%p)
            soil1(j)%man(1)%p = soil1(j)%man(1)%p - sed_manp

            sed_rsd_manp = sedorgp(j) * (soil1(j)%man(1)%p / sed_orgp)
            sed_rsd_manp = amin1 (sed_rsd_manp, soil1(j)%man(1)%p)
            soil1(j)%man(1)%p = soil1(j)%man(1)%p - sed_rsd_manp
          end if
        else
          sedorgp(j) = 0.
          sedminpa(j) = 0.
          sedminpa(j) = 0.
          sedminps(j) = 0.
          sedminps(j) = 0.
        end if
```

By source reading, [`nut_psed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_psed.f90#L56-L98) contains several pool-accounting discrepancies relative to Equations 4:2.4.1–4:2.4.2:

- `soil1(j)%man(1)%p` is added twice in both `sedp_attach` and `fr_orgp` (instead of an above-ground or residue P pool), and both `sed_manp` and `sed_rsd_manp` subtract from `soil1(j)%man(1)%p` inside the organic P update block.
- `fr_actmin` reads `soil1(j)%mp(1)%sta` while `fr_stamin` reads `soil1(j)%mp(1)%act`, swapping the active and stable mineral fractions before subtracting `sedminpa` from `mp(1)%act` and `sedminps` from `mp(1)%sta`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $sedP_{\text{surf}}$ | `sedorgp(j)`, `sedminpa(j)`, `sedminps(j)` (summed from `sedp`) | Calculated daily in `nut_psed` ($\text{kg P/ha}$) |
| $conc_{\text{sedP}}$ | `100. * sedp_attach / (bd * d)` | Surface sediment-attached P concentration ($\text{g P/metric ton soil}$) |
| $sed$ | `sedyld(j)` | Daily HRU sediment yield (metric tons); see [Chapter 4:1](../../sediment/README.md) |
| $area_{hru}$ | `hru(j)%area_ha` | HRU area (ha) |
| $\varepsilon_{\text{P:sed}}$ | `er` (`hru(j)%hyd%erorgp` or `enratio`) | [Enrichment Ratio](enrichment-ratio.md) |
| $minP_{\text{act},1}$, $minP_{\text{sta},1}$ | `soil1(j)%mp(1)%act`, `soil1(j)%mp(1)%sta` | Layer-1 active and stable mineral P pools ($\text{kg P/ha}$) |
| $orgP_{\text{hum},1}$, $orgP_{\text{frsh},1}$ | `soil1(j)%hsta(1)%p`, `soil1(j)%man(1)%p` | Layer-1 humic and manure organic P pools ($\text{kg P/ha}$) |
| $\rho_{b,1}$, $d_1$ | `soil(j)%phys(1)%bd`, `soil(j)%phys(1)%d` | [bd](../../../../introduction-1/soils/soils.sol/bd.md), [dp](../../../../introduction-1/soils/soils.sol/dp.md) in `soils.sol` ($\text{Mg/m}^{3}$, $\text{mm}$) |

### Changes from SWAT 2009

- Consolidates SWAT 2009's sediment-P loading calculation into [`nut_psed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_psed.f90#L56-L105) using `soil(j)%phys(1)%d` (split to 10 mm by `soils_init` when the input first layer exceeds 19.5 mm).
- Replaces SWAT 2009's organic/mineral soil arrays with SWAT+ carbon/phosphorus pool types (`soil1(j)%hsta(1)%p`, `soil1(j)%man(1)%p`, `soil1(j)%mp(1)%act`, `soil1(j)%mp(1)%sta`), introducing the duplicate `man(1)%p` term and swapped active/stable fractions noted above.

### Related literature

* McElroy, A. D., S. Y. Chiu, J. W. Nebgen, A. Aleti, and F. W. Bennett. (1976). *Loading functions for assessment of water pollution from nonpoint sources*. Environmental Protection Technology Series, EPA 600/2-76-151.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:2.4, Eqs. 4:2.4.1–4:2.4.2. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
* Williams, J. R., and R. W. Hann. (1978). *Optimal operation of large agricultural watersheds with water quality constraints*. Texas Water Resources Institute, Technical Report No. 96.
