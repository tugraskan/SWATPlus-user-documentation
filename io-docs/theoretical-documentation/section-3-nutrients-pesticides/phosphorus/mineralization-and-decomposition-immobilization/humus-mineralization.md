# Humus Mineralization

In SWAT+, the organic phosphorus of the humus fraction is mineralized in proportion to humus nitrogen mineralization. The phosphorus released equals the mineralized nitrogen multiplied by the phosphorus-to-nitrogen ratio of the humus organic pools, scaled by $1.4$:

$$P_{\text{mina},ly} = 1.4\, N_{\text{mina},ly}\, \frac{\text{orgP}_{\text{hum},ly}}{\text{orgN}_{\text{act},ly} + \text{orgN}_{\text{sta},ly}}$$

where:

* $P_{\text{mina},ly}$ is the phosphorus mineralized from the humus organic pool ($\text{kg P}\,\text{ha}^{-1}$),
* $N_{\text{mina},ly}$ is the active humus nitrogen mineralized in layer $ly$ ($\text{kg N}\,\text{ha}^{-1}$, see [Humus Mineralization (N)](../../chapter-3-1-nitrogen/3-1.2-mineralization-and-decomposition-immobilization/3-1.2.1-humus-mineralization.md)),
* $\text{orgP}_{\text{hum},ly}$ is the humic organic phosphorus in layer $ly$ ($\text{kg P}\,\text{ha}^{-1}$),
* $\text{orgN}_{\text{act},ly}$ is the active humic organic nitrogen in layer $ly$ ($\text{kg N}\,\text{ha}^{-1}$), and
* $\text{orgN}_{\text{sta},ly}$ is the stable humic organic nitrogen in layer $ly$ ($\text{kg N}\,\text{ha}^{-1}$).

The mineralized amount cannot exceed the humic organic phosphorus available in the layer. Phosphorus mineralized from the humus pool is added to the labile (solution) P pool of the layer.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Humus P mineralization ($P_{\text{mina},ly}$) | — | Divergent from SWAT 2009 (replaces Eqs. 3:2.2.3–3:2.2.5). SWAT+ reads and deducts only one humic organic P pool, `hsta%p`, scaling mineralized humus N (`hmn`) by `1.4 * hsta%p / (hsta%n + hact%n)` whenever `hsta%n + hact%n > 1.e-6` and capping `hmp` at `hsta%p`. |

In static-carbon mode (`bsn_cc%cswat == 0`), `hmp` is computed from `hmn` and capped at `soil1(j)%hsta(k)%p` in [`nut_nminrl.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nminrl.f90#L130-L137):

[`nut_nminrl.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nminrl.f90#L130-L137)

```fortran
          !! compute humus mineralization on active organic p
          xx = soil1(j)%hsta(k)%n + soil1(j)%hact(k)%n
          if (xx > 1.e-6) then
            hmp = 1.4 * hmn * soil1(j)%hsta(k)%p / xx
          else
            hmp = 0.
          end if
          hmp = Min(hmp, soil1(j)%hsta(k)%p)
```

The mineralized phosphorus is moved from `hsta(k)%p` to `mp(k)%lab` in [`nut_nminrl.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nminrl.f90#L141-L142):

[`nut_nminrl.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nminrl.f90#L141-L142)

```fortran
          soil1(j)%hsta(k)%p = soil1(j)%hsta(k)%p - hmp
          soil1(j)%mp(k)%lab = soil1(j)%mp(k)%lab + hmp
```

and the daily nutrient-balance outputs are accumulated (after resetting `hnb_d(j)%org_lab_p = 0.` at [`nut_nminrl.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nminrl.f90#L84)) in [`nut_nminrl.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nminrl.f90#L144-L145):

[`nut_nminrl.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nminrl.f90#L144-L145)

```fortran
          hnb_d(j)%act_nit_n = hnb_d(j)%act_nit_n + hmn
          hnb_d(j)%org_lab_p = hnb_d(j)%org_lab_p + hmp
```

Although the source comment states "active organic p", the pool read and decremented is `soil1(j)%hsta(k)%p` (`soil1(j)%hact(k)%p` is initialized in `soil_nutcarb_init` and receives surface residue decomposition in `rsd_decomp`, but is never read by `nut_nminrl`). The factor `1.4` is hardcoded, and temperature, moisture, and [`orgn\_min`](../../../../introduction-1/basin-1/parameters.bsn/orgn_min.md) (`cmn`) enter only through `hmn` (note that basin `cmn` calibration has the startup-order disconnect described in [3:1.2.1](../../chapter-3-1-nitrogen/3-1.2-mineralization-and-decomposition-immobilization/3-1.2.1-humus-mineralization.md), and calibrating `hum_c_p` in [`cal_parm_select.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L1138-L1141) is overwritten by `soil_nutcarb_init`, indexes `ly` instead of `jj`, and targets `hact%p` rather than `hsta%p`).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $P_{\text{mina},ly}$ | `hmp` | Daily humus P mineralization transferred to `soil1(j)%mp(k)%lab` and summed into [`org\_lab\_p`](../../../../swat+-output-files/nutrient-balance/org_lab_p.md) ($\text{kg P}\,\text{ha}^{-1}$) |
| $N_{\text{mina},ly}$ | `hmn` | Owned by [3:1.2.1](../../chapter-3-1-nitrogen/3-1.2-mineralization-and-decomposition-immobilization/3-1.2.1-humus-mineralization.md); depends on [`orgn\_min`](../../../../introduction-1/basin-1/parameters.bsn/orgn_min.md) (`hru(j)%nut%cmn`) |
| $\text{orgP}_{\text{hum},ly}$ | `soil1(j)%hsta(k)%p` | Stable humic organic P pool ($\text{kg P}\,\text{ha}^{-1}$) |
| $\text{orgN}_{\text{act},ly}$ | `soil1(j)%hact(k)%n` | Active humic organic N pool ($\text{kg N}\,\text{ha}^{-1}$) |
| $\text{orgN}_{\text{sta},ly}$ | `soil1(j)%hsta(k)%n` | Stable humic organic N pool ($\text{kg N}\,\text{ha}^{-1}$) |

### Changes from SWAT 2009

* SWAT 2009 equations 3:2.2.3 and 3:2.2.4 (active and stable humic P partitioning) and 3:2.2.5 (mineralization from the active humic P pool) are replaced by a single mineralization calculation scaled to humus nitrogen mineralization `hmn`.
* The humic P pool read and decremented by this routine is `hsta%p`; no active humic P pool (`hact%p`) is mineralized here.

### Related literature

* Jones, C. A., C. V. Cole, A. N. Sharpley, and J. R. Williams. (1984). A simplified soil and plant phosphorus model. I. Documentation. *Soil Science Society of America Journal*, 48, 800–805.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §3:2.2, Eqs. 3:2.2.3–3:2.2.5. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
