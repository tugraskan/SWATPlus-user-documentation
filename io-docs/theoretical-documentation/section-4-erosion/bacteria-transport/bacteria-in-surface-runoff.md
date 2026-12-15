# Bacteria in Surface Runoff

Because bacteria have low mobility in soil water, surface runoff interacts only partially with bacteria stored in the surface soil solution. In the legacy SWAT formulation (Neitsch et al., 2011), surface runoff losses of less-persistent and persistent bacteria from the top 10 mm of soil are calculated as:

$$bact_{\text{lp,surf}} = \frac{bact_{\text{lpsol}}\,Q_{\text{surf}}}{\rho_b\,depth_{\text{surf}}\,k_{\text{bact,surf}}} \qquad \text{4:4.1.1}$$

$$bact_{\text{p,surf}} = \frac{bact_{\text{psol}}\,Q_{\text{surf}}}{\rho_b\,depth_{\text{surf}}\,k_{\text{bact,surf}}} \qquad \text{4:4.1.2}$$

where:

- $bact_{\text{lp,surf}}$ and $bact_{\text{p,surf}}$ are less-persistent and persistent bacteria lost in surface runoff ($\text{\# cfu/m}^{2}$),
- $bact_{\text{lpsol}}$ and $bact_{\text{psol}}$ are less-persistent and persistent bacteria in surface soil solution ($\text{\# cfu/m}^{2}$),
- $Q_{\text{surf}}$ is daily surface runoff ($\text{mm H}_{2}\text{O}$),
- $\rho_b$ is soil bulk density ($\text{Mg/m}^{3}$),
- $depth_{\text{surf}}$ is the interacting surface soil thickness ($\text{mm}$, $10\,\text{mm}$ in SWAT 2009), and
- $k_{\text{bact,surf}}$ is the bacteria soil partitioning coefficient ($\text{m}^{3}\text{/Mg}$).

In SWAT+, the unified pathogen formulation operates on the full thickness of soil layer 1 using each pathogen's linear distribution parameter.

### Source Code Implementation

**Classification: Modified implementation (unified pathogen loop, full layer-1 depth, `kd` cancellation, and `Max` pool-draining overwrite).**

Inside [`path_ls_runoff.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/path_ls_runoff.f90#L24-L30), SWAT+ evaluates surface runoff pathogen extraction for each simulated pathogen `ipath`:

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
2. The denominator uses the full thickness of soil layer 1 (`soil(j)%phys(1)%d`) rather than `10.` mm.
3. Line 29 sets `hpath_bal(j)%path(ipath)%surq = Max(cs_soil(j)%ly(1)%path(ipath), 0.)`, overwriting the runoff partitioning calculation with the entire remaining layer-1 pathogen pool every day (even when `qday == 0.`), which drains `cs_soil(j)%ly(1)%path(ipath)` to `0.` before sediment pathogen calculation begins.

Table 4:4-1: SWAT+ input variables that pertain to bacteria in surface runoff.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\rho_b$ ($\text{Mg/m}^{3}$) | `soil(j)%phys(1)%bd` | [bd](../../../introduction-1/soils/soils.sol/bd.md) in `soils.sol` |
| $depth_{\text{surf}}$ (mm) | `soil(j)%phys(1)%d` | [dp](../../../introduction-1/soils/soils.sol/dp.md) in `soils.sol` |
| $k_{\text{bact,surf}}$ ($\text{m}^{3}\text{/Mg}$) | `path_db(ipath_db)%kd` | [kd](../../../introduction-1/databases/pathogens.pth/kd.md) in `pathogens.pth` |
| $Q_{\text{surf}}$ (mm) | `qday` | Daily surface runoff depth; see [Chapter 2:1](../../section-2-hydrology/chapter-2-1-surface-runoff/README.md) |
| Runoff pathogen load ($\text{\# cfu/m}^{2}$) | `hpath_bal(j)%path(ipath)%surq` | Calculated daily in `path_ls_runoff` |

### Related literature

Surface runoff bacteria extraction follows the SWAT 2009 partitioning formulation (Neitsch et al., 2011).

### Changes from SWAT 2009

- Consolidates Equations 4:4.1.1 and 4:4.1.2 into a single pathogen array loop using full layer 1 thickness (`phys(1)%d`) rather than 10 mm.
- Multiplies by `path_kd` in the numerator (canceling `kd` in the denominator), overwrites `%surq` with `Max(cs_soil(j)%ly(1)%path(ipath), 0.)`, and relies on `sol_plt_ini(isp_ini)%path` instead of `cs_db%path_num(ipath)`.
