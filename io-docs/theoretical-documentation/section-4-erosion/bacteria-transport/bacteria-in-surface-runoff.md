# Bacteria in Surface Runoff

Because bacteria have low mobility in soil water, surface runoff interacts only partially with bacteria stored in the surface soil solution. In the legacy SWAT formulation (Neitsch et al., 2011), surface runoff losses of less-persistent bacteria from the top 10 mm of soil are calculated as:

$$bact_{\text{lp,surf}} = \frac{bact_{\text{lpsol}}\,Q_{\text{surf}}}{\rho_b\,depth_{\text{surf}}\,k_{\text{bact,surf}}} \qquad \text{4:4.1.1}$$

where:

* $bact_{\text{lp,surf}}$ is less-persistent bacteria lost in surface runoff ($\text{\# cfu/m}^{2}$),
* $bact_{\text{lpsol}}$ is less-persistent bacteria in surface soil solution ($\text{\# cfu/m}^{2}$),
* $Q_{\text{surf}}$ is daily surface runoff ($\text{mm H}_{2}\text{O}$),
* $\rho_b$ is soil bulk density ($\text{Mg/m}^{3}$),
* $depth_{\text{surf}}$ is the interacting surface soil thickness (millimeters, $10\,\text{mm}$ in SWAT 2009), and
* $k_{\text{bact,surf}}$ is the bacteria soil partitioning coefficient ($\text{m}^{3}\text{/Mg}$).

Surface runoff losses of persistent bacteria are calculated analogously:

$$bact_{\text{p,surf}} = \frac{bact_{\text{psol}}\,Q_{\text{surf}}}{\rho_b\,depth_{\text{surf}}\,k_{\text{bact,surf}}} \qquad \text{4:4.1.2}$$

where:

* $bact_{\text{p,surf}}$ is persistent bacteria lost in surface runoff ($\text{\# cfu/m}^{2}$),
* $bact_{\text{psol}}$ is persistent bacteria in surface soil solution ($\text{\# cfu/m}^{2}$),
* $Q_{\text{surf}}$ is daily surface runoff ($\text{mm H}_{2}\text{O}$),
* $\rho_b$ is soil bulk density ($\text{Mg/m}^{3}$),
* $depth_{\text{surf}}$ is the interacting surface soil thickness (millimeters, $10\,\text{mm}$ in SWAT 2009), and
* $k_{\text{bact,surf}}$ is the bacteria soil partitioning coefficient ($\text{m}^{3}\text{/Mg}$).

In SWAT+, the unified pathogen loop operates on soil layer 1 using each pathogen's linear distribution parameter.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Bacteria in surface runoff | 4:4.1.1–4:4.1.2 | Modified (`path_ls_runoff`). Single pathogen array loop where `path_kd` cancels `path_db%kd`, denominator uses `phys(1)%d`, and `Max` overwrites `%surq` with the entire layer-1 pool. |

Inside [`path_ls_runoff.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/path_ls_runoff.f90#L24-L30), SWAT+ evaluates surface runoff pathogen extraction for each simulated pathogen `ipath`:

[`path_ls_runoff.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/path_ls_runoff.f90#L24-L30)

```fortran
        path_kd = path_db(ipath_db)%kd
        !! compute soluble bacteria in the surface runoff
        hpath_bal(j)%path(ipath)%surq = path_kd * cs_soil(j)%ly(1)%path(ipath) * qday /                        &
                 (soil(j)%phys(1)%bd * soil(j)%phys(1)%d * path_db(ipath_db)%kd)
        hpath_bal(j)%path(ipath)%surq = Min(hpath_bal(j)%path(ipath)%surq, cs_soil(j)%ly(1)%path(ipath))
        hpath_bal(j)%path(ipath)%surq = Max(cs_soil(j)%ly(1)%path(ipath), 0.)
        cs_soil(j)%ly(1)%path(ipath) = cs_soil(j)%ly(1)%path(ipath) - hpath_bal(j)%path(ipath)%surq
```

By source reading, lines 24–30 exhibit three critical discrepancies relative to Equations 4:4.1.1 and 4:4.1.2:

1. `path_kd` appears in the numerator and `path_db(ipath_db)%kd` appears in the denominator, so they cancel identically (and zero `kd` divides by zero).
2. The denominator uses soil layer-1 depth `soil(j)%phys(1)%d` rather than a hardcoded `10.` mm constant; [`soils_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soils_init.f90#L71-L81) automatically creates a `10.` mm top layer when the entered first layer exceeds `19.5` mm (without custom `soil_lyr_depths.sol`), whereas thinner top layers or custom depth files set `phys(1)%d` directly.
3. Line 29 sets `hpath_bal(j)%path(ipath)%surq = Max(cs_soil(j)%ly(1)%path(ipath), 0.)`, overwriting the runoff partitioning calculation with the entire remaining layer-1 pathogen pool every day (even when `qday == 0.`), which drains `cs_soil(j)%ly(1)%path(ipath)` to `0.` before sediment pathogen calculation begins.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $bact_{\text{lp,surf}}$, $bact_{\text{p,surf}}$ | `hpath_bal(j)%path(ipath)%surq` | Computed daily in `path_ls_runoff` ($\text{\# cfu/m}^{2}$; overwritten by `Max(cs_soil(j)%ly(1)%path(ipath), 0.)` at `#L29`) |
| $bact_{\text{lpsol}}$, $bact_{\text{psol}}$ | `cs_soil(j)%ly(1)%path(ipath)` | Unified layer-1 pathogen pool ($\text{\# cfu/m}^{2}$); initialized from [`soil`](../../../introduction-1/initialization/path_hru.ini/soil.md) in `path_hru.ini` |
| $Q_{\text{surf}}$ | `qday` | Daily surface runoff depth ($\text{mm H}_{2}\text{O}$); see [Chapter 2:1](../../section-2-hydrology/chapter-2-1-surface-runoff/README.md) |
| $\rho_b$ | `soil(j)%phys(1)%bd` | Input: [bd](../../../introduction-1/soils/soils.sol/bd.md) in `soils.sol` ($\text{Mg/m}^{3}$) |
| $depth_{\text{surf}}$ | `soil(j)%phys(1)%d` | Derived from [dp](../../../introduction-1/soils/soils.sol/dp.md) in `soils.sol` (`10.` mm when `ly(1)%z > 19.5` mm, or configured layer-1 depth) |
| $k_{\text{bact,surf}}$ | `path_db(ipath_db)%kd` | Input: [kd](../../../introduction-1/databases/pathogens.pth/kd.md) in `pathogens.pth` ($\text{m}^{3}\text{/Mg}$; cancels identically in `path_ls_runoff`) |

### Changes from SWAT 2009

* Consolidates Equations 4:4.1.1 and 4:4.1.2 into a single pathogen array loop using layer-1 depth (`phys(1)%d`) rather than a hardcoded 10 mm depth.
* Multiplies by `path_kd` in the numerator (canceling `kd` in the denominator), overwrites `%surq` with `Max(cs_soil(j)%ly(1)%path(ipath), 0.)`, and relies on `sol_plt_ini(isp_ini)%path` instead of `cs_db%path_num(ipath)`.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:4.1, Eqs. 4:4.1.1–4:4.1.2. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
