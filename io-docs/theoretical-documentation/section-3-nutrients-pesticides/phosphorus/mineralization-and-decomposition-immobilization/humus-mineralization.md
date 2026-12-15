# Humus Mineralization

In SWAT+ the organic phosphorus of the humus fraction is mineralized in proportion to the humus nitrogen mineralization. The phosphorus released equals the mineralized nitrogen multiplied by the phosphorus-to-nitrogen ratio of the humus organic pools, scaled by 1.4:

$$P_{\text{mina},ly} = 1.4\, N_{\text{mina},ly}\, \frac{\text{orgP}_{\text{hum},ly}}{\text{orgN}_{\text{act},ly} + \text{orgN}_{\text{sta},ly}}$$

where $P_{\text{mina},ly}$ is the phosphorus mineralized from the humus organic pool (kg P/ha), $N_{\text{mina},ly}$ is the active humus nitrogen mineralized in the layer (kg N/ha, see [Humus Mineralization (N)](../../chapter-3-1-nitrogen/3-1.2-mineralization-and-decomposition-immobilization/3-1.2.1-humus-mineralization.md)), $\text{orgP}_{\text{hum},ly}$ is the humic organic phosphorus in the layer (kg P/ha), and $\text{orgN}_{\text{act},ly}$ and $\text{orgN}_{\text{sta},ly}$ are the active and stable humic organic nitrogen (kg N/ha).

The mineralized amount cannot exceed the humic organic phosphorus available in the layer. Phosphorus mineralized from the humus pool is added to the labile (solution) P pool of the layer.

### Source Code Implementation

| Process / Equation | Relationship to current SWAT+ code |
| --- | --- |
| Humus P mineralization $P_{\text{mina},ly}$ | **Divergent** — SWAT 2009 equations 3:2.2.3–3:2.2.5 partition humic P into active and stable parts and apply $\beta_{\text{min}}(\gamma_{\text{tmp}}\gamma_{\text{sw}})^{1/2}$ to the active part. SWAT+ keeps one humic organic P pool, `hsta%p`, and scales the mineralized N `hmn` by `hsta%p / (hsta%n + hact%n)`. The humus P is removed from `hsta%p`, not from `hact%p`. |

In [`nut_nminrl.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nminrl.f90#L130-L137), `hmp` is computed from `hmn` and capped at the pool:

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

The P is then moved from the humic pool to the labile pool in [`nut_nminrl.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nminrl.f90#L141-L142):

```fortran
          soil1(j)%hsta(k)%p = soil1(j)%hsta(k)%p - hmp
          soil1(j)%mp(k)%lab = soil1(j)%mp(k)%lab + hmp
```

and the daily summaries are accumulated in [`nut_nminrl.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nminrl.f90#L144-L145):

```fortran
          hnb_d(j)%act_nit_n = hnb_d(j)%act_nit_n + hmn
          hnb_d(j)%org_lab_p = hnb_d(j)%org_lab_p + hmp
```

The code comment says "active organic p", but the pool read and reduced is `hsta%p`; the variable name and the comment disagree. The `hmp` line also never uses `cmn` or `csf` directly; temperature and water enter only through `hmn`. The zeroing of `org_lab_p` is on the [overview page](README.md).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $P_{\text{mina},ly}$ | `hmp` | Daily humus P mineralization (kg P/ha), capped at `hsta%p` |
| $N_{\text{mina},ly}$ | `hmn` | Owned by [3:1.2.1](../../chapter-3-1-nitrogen/3-1.2-mineralization-and-decomposition-immobilization/3-1.2.1-humus-mineralization.md); depends on [orgn\_min](../../../../introduction-1/basin-1/parameters.bsn/orgn_min.md) |
| $\text{orgP}_{\text{hum},ly}$ | `soil1(j)%hsta(k)%p` | Humic organic P pool (kg P/ha) |
| $\text{orgN}_{\text{act},ly}$, $\text{orgN}_{\text{sta},ly}$ | `soil1(j)%hact(k)%n`, `soil1(j)%hsta(k)%n` | Humic organic N pools (kg N/ha) |
| 1.4 | `1.4` | Built-in constant |
| Labile P pool | `soil1(j)%mp(k)%lab` | Receives `hmp` (kg P/ha) |

### Changes from SWAT 2009

* SWAT 2009 equations 3:2.2.3 and 3:2.2.4 (active and stable P partitioning) and 3:2.2.5 (mineralization from the active pool) are replaced by a single mineralization scaled to the humus nitrogen mineralization.
* The P taken from the humic pool and the pool used in the ratio is `hsta%p`; no separate active humic P pool is used in this routine.

### Related literature

* Neitsch et al. (2011), Section 3:2.2, give equations 3:2.2.3–3:2.2.5 for humus P mineralization.
* Jones et al. (1984) describe the underlying phosphorus mineralization formulation.
