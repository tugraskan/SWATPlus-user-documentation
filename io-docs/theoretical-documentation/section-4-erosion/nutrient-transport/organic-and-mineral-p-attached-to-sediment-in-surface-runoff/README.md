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

where $minP_{\text{act},1}$ is the active mineral phosphorus in layer 1 ($\text{kg P/ha}$), $minP_{\text{sta},1}$ is the stable mineral phosphorus in layer 1 ($\text{kg P/ha}$), $orgP_{\text{hum},1}$ is the humic organic phosphorus in layer 1 ($\text{kg P/ha}$), $orgP_{\text{frsh},1}$ is the fresh/manure organic phosphorus in layer 1 ($\text{kg P/ha}$), $\rho_{b,1}$ is the bulk density of layer 1 ($\text{Mg/m}^{3}$), and $d_{1}$ is the thickness of layer 1 ($\text{mm}$). The factor $100$ converts $\text{kg/ha}$ divided by $\text{Mg/m}^{3}\cdot\text{mm}$ (i.e., per $10\,\text{Mg/ha}$ per $\text{mm}$) into $\text{g/metric ton}$ ($10^{3}/10 = 100$), and the factor $0.001$ in Equation 4:2.4.1 converts $\text{g P/metric ton}\times\text{metric ton/ha}$ to $\text{kg P/ha}$.

In SWAT+, the total sediment-bound load is partitioned into organic phosphorus, active mineral phosphorus, and stable mineral phosphorus.

### Source Code Implementation

**Classification: Modified implementation (SWAT+ soil-layer pools, enrichment ratio override, and source-code pool bugs).**

In [`nut_psed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_psed.f90#L56-L64), SWAT+ sums the sediment-attached P pools in layer 1, computes pool fractions (`fr_orgp`, `fr_actmin`, `fr_stamin`), and calculates the soil mass of layer 1 (`wt1`, $\text{kg/ha}$):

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

By source reading, [`nut_psed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_psed.f90#L56-L60) contains several pool-accounting discrepancies relative to Equations 4:2.4.1–4:2.4.2:

- `soil1(j)%man(1)%p` is added twice in both `sedp_attach` and `fr_orgp` (instead of an above-ground or residue P pool), and both `sed_manp` and `sed_rsd_manp` subtract from `soil1(j)%man(1)%p` inside the organic P update block.
- `fr_actmin` reads `soil1(j)%mp(1)%sta` while `fr_stamin` reads `soil1(j)%mp(1)%act`, swapping the active and stable mineral fractions before subtracting `sedminpa` from `mp(1)%act` and `sedminps` from `mp(1)%sta`.

Table: SWAT+ input variables that pertain to sediment-attached phosphorus transport.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $orgP_{\text{hum},1}$, $orgP_{\text{frsh},1}$ ($\text{kg P/ha}$) | `soil1(j)%hsta(1)%p`, `soil1(j)%man(1)%p` | Layer-1 humic and manure organic P pools |
| $minP_{\text{act},1}$, $minP_{\text{sta},1}$ ($\text{kg P/ha}$) | `soil1(j)%mp(1)%act`, `soil1(j)%mp(1)%sta` | Layer-1 active and stable mineral P pools |
| $\varepsilon_{\text{P:sed}}$ | `er` (`hru(j)%hyd%erorgp` or `enratio`) | [Enrichment Ratio](enrichment-ratio.md) |
| $\rho_{b,1}$ ($\text{Mg/m}^{3}$), $d_1$ (mm) | `soil(j)%phys(1)%bd`, `soil(j)%phys(1)%d` | [bd](../../../../introduction-1/soils/soils.sol/bd.md), [dp](../../../../introduction-1/soils/soils.sol/dp.md) in `soils.sol` |
| $sedP_{\text{surf}}$ ($\text{kg P/ha}$) | `sedorgp(j)`, `sedminpa(j)`, `sedminps(j)` | Calculated daily in `nut_psed` |

### Related literature

Equations 4:2.4.1 and 4:2.4.2 adapt the sediment-attached nutrient loading approach of McElroy et al. (1976) and Williams and Hann (1978).

### Changes from SWAT 2009

- Consolidates SWAT 2009's sediment-P loading calculation into [`nut_psed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_psed.f90#L56-L105) using full layer 1 thickness (`soil(j)%phys(1)%d`) instead of a 10 mm surface layer.
- Replaces SWAT 2009's organic/mineral soil arrays with SWAT+ carbon/phosphorus pool types (`soil1(j)%hsta(1)%p`, `soil1(j)%man(1)%p`, `soil1(j)%mp(1)%act`, `soil1(j)%mp(1)%sta`), introducing the duplicate `man(1)%p` term and swapped active/stable fractions noted above.
