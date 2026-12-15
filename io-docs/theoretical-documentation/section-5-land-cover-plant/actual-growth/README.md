# Actual Growth

Actual daily plant growth departs from potential growth whenever temperature, soil water deficit, excess soil water (aeration), nutrient deficiency, or salinity stress limits assimilation, and harvest removals can further reflect crop-specific water stress and harvest efficiency. This chapter documents:

- [Growth Constraints](growth-constraints/README.md) — daily stress factor evaluation and basin stress bypass options.
- [Actual Growth](actual-growth/README.md) — combining individual stresses into the daily growth regulation factor and scaling potential biomass and leaf area.
- [Actual Yield](actual-yield/README.md) — water-deficit adjustments to harvest index, harvest efficiency, and harvest index overrides.

### Source Code Implementation

**Classification: Direct implementation with additional stress terms (`pl_biomass_gro` accumulates seasonal stress-days for all active stresses).**

After computing the daily growth factor `reg` and actual biomass increment (owned in [Actual Growth](actual-growth/README.md)), [`pl_biomass_gro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_biomass_gro.f90#L154-L159) accumulates seasonal stress-day totals (`1 - strsx`) for each crop in the HRU community:

```fortran
          !! sum plant stresses
          pcom(j)%plstr(ipl)%sum_w = pcom(j)%plstr(ipl)%sum_w + (1. - pcom(j)%plstr(ipl)%strsw)
          pcom(j)%plstr(ipl)%sum_tmp = pcom(j)%plstr(ipl)%sum_tmp + (1.-pcom(j)%plstr(ipl)%strst)
          pcom(j)%plstr(ipl)%sum_n = pcom(j)%plstr(ipl)%sum_n + (1. - pcom(j)%plstr(ipl)%strsn)
          pcom(j)%plstr(ipl)%sum_p = pcom(j)%plstr(ipl)%sum_p + (1. - pcom(j)%plstr(ipl)%strsp)
          pcom(j)%plstr(ipl)%sum_a = pcom(j)%plstr(ipl)%sum_a + (1. - pcom(j)%plstr(ipl)%strsa)
```

Note that `sum_w`, `sum_tmp`, `sum_n`, `sum_p`, and `sum_a` convert each SWAT+ satisfaction factor (`strsx`, where `1` means no stress) back into a stress fraction (`1 - strsx`), matching the `[0, 1]` stress definition (`0` = no stress) used in the theoretical equations below.

Table: SWAT+ actual growth and yield control variables.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Cumulative stress days | `sum_w`, `sum_tmp`, `sum_n`, `sum_p`, `sum_a` | Accumulated daily as `1 - strsx` in `pl_biomass_gro` |
| Community stress-bypass code | `bsn_cc%nostress` | [nostress](../../../introduction-1/basin-1/codes.bsn/nostress.md) in `codes.bsn` |

### Related literature

Daily plant stress factors, growth regulation, and harvest adjustments follow Neitsch et al. (2011).

### Changes from SWAT 2009

SWAT+ stores individual stress factors as satisfaction fractions (`0` = full stress, `1` = no stress) and extends the legacy four-stress formulation with soil aeration (`strsa`) and optional soil salinity (`strss`).
