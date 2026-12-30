# 3:1.2 Mineralization & Decomposition / Immobilization

Decomposition is the breakdown of fresh organic residue into simpler organic components. Mineralization is the microbial conversion of organic, plant-unavailable nitrogen to inorganic, plant-available nitrogen. Immobilization is the microbial conversion of plant-available inorganic soil nitrogen to plant-unavailable organic nitrogen.

Bacteria decompose organic material to obtain energy for growth processes. Plant residue is broken down into glucose, which is then oxidized to release energy:

$$\text{C}_{6}\text{H}_{12}\text{O}_{6} + 6\text{O}_{2} \xrightarrow{\text{energy released}} 6\text{CO}_{2} + 6\text{H}_{2}\text{O}$$

where:

* $\text{C}_{6}\text{H}_{12}\text{O}_{6}$ is glucose,
* $\text{O}_{2}$ is oxygen,
* $\text{CO}_{2}$ is carbon dioxide, and
* $\text{H}_{2}\text{O}$ is water.

The energy released by the oxidation of glucose is used for cell processes, including protein synthesis, which requires nitrogen. If the decomposing residue contains enough nitrogen to meet bacterial demand, excess nitrogen is released into soil solution as $\text{NH}_{4}^{+}$; if residue nitrogen is insufficient, microbes immobilize inorganic $\text{NH}_{4}^{+}$ and $\text{NO}_{3}^{-}$ from soil solution. A general relationship between residue $\text{C:N}$ ratio and net mineralization/immobilization is:

* $\text{C:N} > 30:1$: net immobilization occurs (net decrease in soil $\text{NH}_{4}^{+}$ and $\text{NO}_{3}^{-}$)
* $20:1 \le \text{C:N} \le 30:1$: approximate equilibrium (little net change between immobilization and mineralization)
* $\text{C:N} < 20:1$: net mineralization occurs (net gain in soil $\text{NH}_{4}^{+}$ and $\text{NO}_{3}^{-}$)

In its default static-carbon mode, SWAT+ uses net mineralization algorithms adapted from the PAPRAN mineralization model (Seligman and van Keulen, 1981). Two subsurface organic pools are considered: the active organic N pool associated with soil humus ([3:1.2.1 Humus Mineralization](3-1.2.1-humus-mineralization.md)) and the fresh organic N pool associated with subsurface crop residue ([3:1.2.2 Residue Decomposition & Mineralization](3-1.2.2-residue-decomposition-and-mineralization.md)), alongside surface residue decay. Mineralization and decomposition in a soil layer occur only when its temperature is above $0\,^\circ\text{C}$. Soil in the thin $10\ \text{mm}$ surface layer takes its temperature and water from the second layer, while surface residue uses the surface layer itself. SWAT+ does not calculate immobilization as a separate step: residue poor in nitrogen or phosphorus decomposes more slowly, and mineralized nitrogen is added to nitrate. When coupled carbon–nitrogen cycling is enabled instead, multi-pool litter and humus transformations are simulated as documented in [Carbon](../../carbon/README.md).

Two environmental factors account for temperature and moisture effects on mineralization and decomposition. The nutrient cycling temperature factor is calculated as:

$$\gamma_{\text{tmp},ly} = 0.9 \frac{T_{\text{soil},k}}{T_{\text{soil},k} + \exp(9.93 - 0.312\, T_{\text{soil},k})} + 0.1 \qquad \text{3:1.2.1}$$

where:

* $\gamma_{\text{tmp},ly}$ is the nutrient cycling temperature factor for layer $ly$ (dimensionless), and
* $T_{\text{soil},k}$ is the soil temperature ($^\circ\text{C}$, evaluated at $k = 2$ when $ly = 1$ and $k = ly$ for deeper layers).

The nutrient cycling soil-water factor is calculated as:

$$\gamma_{\text{sw},ly} = 0.1 + 0.9 \sqrt{\frac{SW_{k}}{FC_{k}}} \qquad \text{3:1.2.2}$$

where:

* $\gamma_{\text{sw},ly}$ is the nutrient cycling water factor for layer $ly$ (dimensionless),
* $SW_{k}$ is the soil water content of the regulating layer above the wilting point ($\text{mm H}_{2}\text{O}$), and
* $FC_{k}$ is the available water content at field capacity of the regulating layer ($\text{mm H}_{2}\text{O}$).

These factors are combined into a composite environmental scaling factor:

$$\gamma_{\text{csf},ly} = \sqrt{\gamma_{\text{tmp},ly}\, \gamma_{\text{sw},ly}} \qquad \text{3:1.2.3}$$

where:

* $\gamma_{\text{csf},ly}$ is the combined temperature and soil-water cycling factor (dimensionless),
* $\gamma_{\text{tmp},ly}$ is the temperature factor (dimensionless), and
* $\gamma_{\text{sw},ly}$ is the soil-water factor (dimensionless).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Carbon-model dispatch (`cswat`) | — | SWAT+ switch. [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L388-L404) routes `bsn_cc%cswat == 0` through `rsd_decomp` + `nut_nminrl`, whereas `bsn_cc%cswat == 2` calls `cbn_surfrsd_decomp`, `cbn_rsd_transfer`, and `cbn_zhang2` ([Carbon](../../carbon/README.md)). |
| Temperature factor | 3:1.2.1 | Direct (with layer-1 substitution and floor). Uses layer `kk = 2` for layer `k = 1` when `tmp > 0.` and floors `cdg = Max(0.1, cdg)`. |
| Soil-water factor | 3:1.2.2 | Changed from SWAT 2009. Replaces linear `SW / FC` with `sut = 0.1 + 0.9 * Sqrt(st / fc)` floored at `0.05` (with layer `kk = 2` for layer `1`). |
| Combined factor | 3:1.2.3 | Direct. Computes `csf = Sqrt(cdg * sut)` with `xx = cdg * sut` clamped to `[0., 1.e6]`. |

Environmental temperature and soil-water factors for static-carbon mineralization are computed in [`nut_nminrl.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nminrl.f90#L91-L114):

[`nut_nminrl.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nminrl.f90#L91-L114)

```fortran
      do k = 1, soil(j)%nly

        if (k == 1) then
          kk = 2
        else
          kk = k
        end if

        !! mineralization can occur only if temp above 0 deg
        if (soil(j)%phys(kk)%tmp > 0.) then
          !! compute soil water factor
          sut = .1 + .9 * Sqrt(soil(j)%phys(kk)%st / soil(j)%phys(kk)%fc)
          sut = Max(.05, sut)

          !!compute soil temperature factor
          xx = soil(j)%phys(kk)%tmp
          cdg = .9 * xx / (xx + Exp(9.93 - .312 * xx)) + .1
          cdg = Max(.1, cdg)

          !! compute combined factor
          xx = cdg * sut
          if (xx < 0.) xx = 0.
          if (xx > 1.e6) xx = 1.e6
          csf = Sqrt(xx)
```

Note that `soil(j)%phys(kk)%fc` stores available water capacity between wilting point and field capacity (`AWC`, $\text{mm}$), so `st / fc` is the mobile soil-water fraction above wilting point. Subsurface humus mineralization, residue decomposition, and denitrification in `nut_nminrl` follow directly inside this layer loop and are documented in [Humus Mineralization](3-1.2.1-humus-mineralization.md), [Residue Decomposition & Mineralization](3-1.2.2-residue-decomposition-and-mineralization.md), and [Denitrification](../3-1.4-denitrification.md).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\text{C}_{6}\text{H}_{12}\text{O}_{6}$, $\text{O}_{2}$, $\text{CO}_{2}$, $\text{H}_{2}\text{O}$ | Not stored | Conceptual glucose-oxidation stoichiometry (not tracked explicitly in SWAT+) |
| $\gamma_{\text{tmp},ly}$ | `cdg` | Soil-temperature nutrient cycling factor (`dimensionless`), floored at `0.1` in `nut_nminrl` |
| $T_{\text{soil},k}$ | `soil(j)%phys(kk)%tmp` | Daily soil-layer temperature (`deg C`), using `kk = 2` for `k = 1` |
| $\gamma_{\text{sw},ly}$ | `sut` | Soil-water nutrient cycling factor (`dimensionless`), floored at `0.05` in `nut_nminrl` |
| $SW_{k}$, $FC_{k}$ | `soil(j)%phys(kk)%st`, `soil(j)%phys(kk)%fc` | Layer mobile soil water (`st`, mm) and plant-available water capacity (`fc`, from [`awc`](../../../../introduction-1/soils/soils.sol/awc.md) in `soils.sol`, mm) |
| $\gamma_{\text{csf},ly}$ | `csf` | Combined factor `Sqrt(cdg * sut)` (`dimensionless`) passed to humus and residue mineralization |

### Changes from SWAT 2009

* The soil-water factor (Eq. 3:1.2.2) is now $0.1 + 0.9\sqrt{SW/FC}$ rather than the simple ratio $SW/FC$ of SWAT 2009. The new form never falls below $0.1$, so the $0.05$ lower limit of SWAT 2009 no longer comes into play.
* The thin surface layer takes its temperature and water from the second soil layer.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §3:1.2, Eqs. 3:1.2.1–3:1.2.2, pp. 187–188. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=211)
* Seligman, N. G., and H. van Keulen. (1981). PAPRAN: A simulation model of annual pasture production limited by rainfall and nitrogen. In M. J. Frissel and J. A. van Veen (eds.), *Simulation of Nitrogen Behaviour of Soil-Plant Systems*, Proc. Workshop, Wageningen, Jan.–Feb. 1980, pp. 192–221.
