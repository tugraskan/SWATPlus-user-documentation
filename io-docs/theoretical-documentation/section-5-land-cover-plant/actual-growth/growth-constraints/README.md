# Growth Constraints

Plant growth in SWAT+ can be limited daily by six environmental factors:

- [Water Stress](water-stress.md) — soil water deficit limiting transpiration, soil waterlogging aeration stress, and optional salinity stress.
- [Temperature Stress](temperature-stress.md) — sub-optimal or extreme air temperatures.
- [Nitrogen Stress](nitrogen-stress.md) — plant nitrogen deficiency relative to optimal nitrogen content.
- [Phosphorus Stress](phosphorus-stress.md) — plant phosphorus deficiency relative to optimal phosphorus content.

Users can disable all plant stresses or nutrient stresses only via the basin-wide stress bypass option.

### Source Code Implementation

**Classification: Direct implementation (`pl_biomass_gro` applies `bsn_cc%nostress` overrides before combining all six stress factors).**

Before evaluating `reg` in [`pl_biomass_gro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_biomass_gro.f90#L107-L120), SWAT+ resets all six stress satisfaction factors to `1.` when `bsn_cc%nostress == 1`, or nutrient stress factors (`strsn`, `strsp`) only when `bsn_cc%nostress == 2`:

```fortran
          if (bsn_cc%nostress == 1) then
            pcom(j)%plstr(ipl)%strsw = 1.
            pcom(j)%plstr(ipl)%strst = 1.
            pcom(j)%plstr(ipl)%strsn = 1.
            pcom(j)%plstr(ipl)%strsp = 1.
            pcom(j)%plstr(ipl)%strsa = 1.
            pcom(j)%plstr(ipl)%strss = 1. !rtb salt
          end if

          !! code to turn off nutrient plant stress only
          if (bsn_cc%nostress == 2) then
            pcom(j)%plstr(ipl)%strsn = 1.
            pcom(j)%plstr(ipl)%strsp = 1.
          end if
```

Table: SWAT+ stress-override options in `pl_biomass_gro`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Stress simulation flag | `bsn_cc%nostress` (`0`, `1`, `2`) | [nostress](../../../../introduction-1/basin-1/codes.bsn/nostress.md) in `codes.bsn` (`1` disables all stress, `2` disables `strsn`/`strsp`) |

### Related literature

Plant growth constraint definitions and the `nostress` override follow Neitsch et al. (2011).

### Changes from SWAT 2009

SWAT+ expands the `nostress == 1` bypass to include aeration (`strsa`) and salinity (`strss`) satisfaction factors alongside water, temperature, nitrogen, and phosphorus.
