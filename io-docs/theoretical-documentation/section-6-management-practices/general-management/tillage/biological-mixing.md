# Biological Mixing

Biological mixing is the redistribution of soil constituents and organic matter caused by soil biota such as earthworms. It can become significant in systems where soil is tilled infrequently, typically increasing as management shifts from conventional tillage to conservation tillage to no-till. In daily biological mixing, the active zone is bounded by the configured mixing depth, the total soil profile depth, and the first frozen soil layer encountered from the surface. Soil moisture governs recovery after mechanical tillage disturbance, and soil temperature scales daily mixing activity.

The initial depth limit is the lesser of the configured biological mixing depth and the soil profile depth:

$$
D_0 = \min(D_{\text{set}},\,D_{\text{soil}})
$$

where:

* $D_0$ is the initial biological mixing depth limit (mm),
* $D_{\text{set}}$ is the configured maximum biological mixing depth (mm), and
* $D_{\text{soil}}$ is the total depth of the soil profile (mm).

The effective mixing depth $D$ is the portion of $D_0$ above the first frozen layer. When $D$ is positive, layer mixing efficiencies adjusted for post-tillage recovery and soil temperature are averaged by thickness across the contributing layers:

$$
\overline{E} = \frac{1}{D}\sum_i h_i\,E_i\,F(T_i)
$$

where:

* $\overline{E}$ is the effective depth-weighted biological mixing efficiency (dimensionless),
* $D$ is the effective biological mixing depth above the first frozen layer (mm),
* $h_i$ is the thickness of soil layer $i$ within the effective mixing depth (mm),
* $E_i$ is the mixing efficiency of layer $i$ after accounting for post-tillage disturbance recovery (dimensionless), and
* $F(T_i)$ is the biological temperature response factor evaluated at soil layer temperature $T_i$ (dimensionless; $T_i$ in $^{\circ}\text{C}$).

The resulting efficiency $\overline{E}$ plays the same role as implement mixing efficiency in the [tillage redistribution equations](README.md): each participating layer retains its unmixed portion and receives a depth-weighted share of the pooled material.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Initial depth limit $D_0$ | Unnumbered | Direct in [`mgt_biomix.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_biomix.f90#L114-L116) (daily mode, `bmix_depth`); annual mode caps at `50.` mm in [`mgt_newtillmix_cswat0.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L100-L104). |
| Depth-weighted efficiency $\overline{E}$ | Unnumbered | Direct in [`mgt_biomix.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_biomix.f90#L154-L198); partial-layer branch omits updating `stemp` and reuses the prior full layer's temperature. |

#### Daily (`cswat == 2`) and annual (`cswat == 0`) dispatch

In [`till_parm_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/till_parm_read.f90#L46-L61), SWAT+ reads a `"biomix"` row from `tillage.til` into `bmix_eff` and `bmix_depth`, falling back to `0.2` and `50.` mm only when the file exists without a `"biomix"` row (leaving both at `0.` when the file is missing or `"null"`, [`#L22-L25`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/till_parm_read.f90#L22-L25), [`tillage_data_module.f90#L7-L8`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/tillage_data_module.f90#L7-L8)).

When `bsn_cc%cswat == 2`, [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L396-L403) invokes `mgt_biomix` daily when `bmix_eff > 1.e-6`. Like the mechanical mixers, `mgt_biomix` raises positive `dtil < 10.` mm to `11.` mm ([`#L123-L126`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_biomix.f90#L123-L126)). It zeroes `soil%ly(l)%bmix` on the day of tillage and recovers it daily toward `init_bmix` using `bio_consf` (scaled by `st / fc` below field capacity, [`#L133-L152`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_biomix.f90#L133-L152)).

[`mgt_biomix.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_biomix.f90#L114-L116)

```fortran
      if (bmix_eff > 1.e-6) then
        kk = soil(jj)%nly
        dtil = Min(soil(jj)%phys(kk)%d, bmix_depth) ! bmix_depth as read from tillage.till
```

For each layer warmer than `1.e-6` °C, `org_con%tmpf == 3` uses the logistic temperature response while other options call [`fcgd.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/fcgd.f90#L14-L27) (returning `0.` outside `[tn, tx]`). The loop halts at the first layer at or below `1.e-6` °C (`dtil` becomes the previous layer bottom, or `0.` at layer 1). In the partial-layer branch ([`#L167-L176`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_biomix.f90#L167-L176)), `stemp` is not reassigned, so it carries the previous full layer's temperature (or `0.` if layer 1 exceeds `dtil`):

[`mgt_biomix.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_biomix.f90#L154-L166)

```fortran
            if (soil(jj)%phys(l)%tmp > 1.e-6) then
              if (soil(jj)%phys(l)%d <= dtil) then
                emix = bmix
                ! Adjust the amount of mixing based on the fcgd temperature function.
                stemp = soil(jj)%phys(l)%tmp
                if (org_con%tmpf == 2) then
                  emix = emix * fcgd(stemp)
                elseif (org_con%tmpf == 3) then
                  emix = emix * (0.9 * (stemp/(stemp + exp(9.93 - 0.312 * stemp))) + 0.1)
                else
                  emix = emix * fcgd(stemp)
                endif
                emix_sum = emix_sum + emix * soil(jj)%phys(l)%thick
```

[`mgt_biomix.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_biomix.f90#L194-L198)

```fortran
          if (dtil > 1.e-6) then
            ! Calculate the weighted average emix. This will apply to both how
            ! much surface residue is mixed into the soil and to how much
            ! mixing occurs within the soil.
            avg_emix = emix_sum/dtil
```

`mgt_biomix` shares the `cswat == 2` mechanical mixer's non-conservative residue withdrawal/allocation weights ([`#L275-L280`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_biomix.f90#L275-L280)), uses layer-1 bulk density `soil(jj)%phys(1)%bd` in `sol_mass(l)` ([`#L201-L205`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_biomix.f90#L201-L205)), and leaves bulk-density, pesticide, pathogen, and salt redistribution inactive ([`#L118-L121`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_biomix.f90#L118-L121), [`#L301-L305`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_biomix.f90#L301-L305)). These defects are tracked in [Model issues](../../../../../MODEL_ISSUES.md).

When `bsn_cc%cswat == 0`, [`time_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_control.f90#L339-L342) calls `mgt_newtillmix_cswat0` once at year-end if `hru(j)%hyd%biomix > 1.e-6`, capping `dtil` at `50.` mm ([`mgt_newtillmix_cswat0.f90#L100-L104`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L100-L104)) without frozen-layer or temperature scaling.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $D_0$ | `dtil` (before freeze truncation) | Computed in [`mgt_biomix.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_biomix.f90#L116) (or `50.` mm cap in `cswat == 0`) |
| $D_{\text{set}}$ | `bmix_depth` (or `50.` mm in `cswat == 0`) | `"biomix"` [mix_dp](../../../../introduction-1/databases/tillage.til/mix_dp.md) in `tillage.til` (fallback `50.` mm) |
| $D_{\text{soil}}$ | `soil(jj)%phys(kk)%d` | Bottom depth of deepest soil layer |
| $\overline{E}$ | `avg_emix` (`emix_sum / dtil`) | Computed in [`mgt_biomix.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_biomix.f90#L198) |
| $D$ | `dtil` (truncated at first layer $\le 10^{-6}\ ^{\circ}\text{C}$) | Effective mixing depth in [`mgt_biomix.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_biomix.f90#L181-L190) |
| $h_i$ | `phys(l)%thick` or `dtil - phys(l-1)%d` | Intersected layer thickness (mm) |
| $E_i$ | `bmix` (`soil(jj)%ly(l)%bmix`) | Recovered from `init_bmix` via `bio_consf` ([`mgt_biomix.f90#L133-L152`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_biomix.f90#L133-L152)) |
| $F(T_i)$ | `fcgd(stemp)` or logistic (`tmpf == 3`) | Evaluated using `org_con%tmpf`, `tn`, `top`, `tx` |
| $T_i$ | `stemp` (`soil(jj)%phys(l)%tmp`) | Soil layer temperature ($^{\circ}\text{C}$) |

### Changes from SWAT 2009

* Reduces the annual static-carbon biological mixing depth cap from 300 mm to 50 mm (without temperature or frozen-layer gating), using the HRU [bio_mix](../../../../introduction-1/hydrology/hydrology.hyd/bio_mix.md) efficiency.
* Adds daily temperature-weighted, freeze-limited, and disturbance-recovery-adjusted biological mixing under the coupled carbon–nitrogen option.

Table 6:1-6: SWAT 2009 tillage and biological mixing variables mapped to SWAT+ equivalents (replaces legacy Table 6:1-6 image).

| SWAT 2009 variable | SWAT+ field | Origin |
| --- | --- | --- |
| `MONTH/DAY` or `HUSC` (`.mgt`) | `mon`/`day` or `hu_sch` | `management.sch` (`mgt_operatn`) |
| `MGT_OP = 6` (`.mgt`) | `op_typ = till` (or `till` / `tillage` action) | `management.sch` or `lum.dtl` |
| `TILLAGE_ID` (`.mgt`) | `op_data1` (or `option`) | Implement name matching `tillage.til` |
| `CNOP` (`.mgt`) | Separate `cnup` / `cn_update` operation | `management.sch` or `lum.dtl` |
| `BIOMIX` (`.mgt`) | `hyd_db%biomix` (`cswat == 0`) or `"biomix"` row (`cswat == 2`) | [bio_mix](../../../../introduction-1/hydrology/hydrology.hyd/bio_mix.md) or `tillage.til` |
| `EFFMIX` (`till.dat`) | `tilldb%effmix` | [mix_eff](../../../../introduction-1/databases/tillage.til/mix_eff.md) in `tillage.til` |
| `DEPTIL` (`till.dat`) | `tilldb%deptil` | [mix_dp](../../../../introduction-1/databases/tillage.til/mix_dp.md) in `tillage.til` |

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:1.6 and §6:1.6.1, Table 6:1-6, pp. 360–362. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=388)
