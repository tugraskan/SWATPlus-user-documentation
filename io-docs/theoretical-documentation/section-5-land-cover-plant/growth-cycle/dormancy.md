# Dormancy

SWAT+ assumes perennials, herbaceous perennials, and temperature-driven cold-season annuals enter dormancy when daylength approaches the minimum annual daylength at the latitude of the weather station assigned to the HRU. While dormant, plants cease biomass growth, nutrient uptake, leaf expansion, and root growth.

The threshold daylength governing entry into and exit from dormancy is:

$$
T_{DL,\text{thr}} = T_{DL,\text{mn}} + t_{\text{dorm}} \qquad \text{5:1.2.1}
$$

where:

- $T_{DL,\text{thr}}$ is the threshold daylength ($\text{h}$).
- $T_{DL,\text{mn}}$ is the minimum annual daylength at the weather station's latitude ($\text{h}$).
- $t_{\text{dorm}}$ is the dormancy threshold, the margin added to the minimum daylength ($\text{h}$).

When daily daylength drops below $T_{DL,\text{thr}}$ in autumn, eligible plants enter dormancy; they resume active growth once daylength equals or exceeds $T_{DL,\text{thr}}$.

By default, the dormancy threshold depends on latitude. Poleward of $40^{\circ}$ it is one hour:

$$
t_{\text{dorm}} = 1.0 \qquad \text{if } \phi > 40^{\circ}\text{ N or S} \qquad \text{5:1.2.2}
$$

where:

- $t_{\text{dorm}}$ is the dormancy threshold ($\text{h}$).
- $\phi$ is the latitude expressed as a positive value (degrees).

Between $20^{\circ}$ and $40^{\circ}$ it increases linearly from zero to one hour:

$$
t_{\text{dorm}} = \frac{\phi - 20}{20} \qquad \text{if } 20^{\circ}\text{ N or S} \le \phi \le 40^{\circ}\text{ N or S} \qquad \text{5:1.2.3}
$$

where:

- $t_{\text{dorm}}$ is the dormancy threshold ($\text{h}$).
- $\phi$ is the latitude expressed as a positive value (degrees).

Closer to the equator it is negative:

$$
t_{\text{dorm}} = -1.0 \qquad \text{if } \phi < 20^{\circ}\text{ N or S} \qquad \text{5:1.2.4}
$$

where:

- $t_{\text{dorm}}$ is the dormancy threshold ($\text{h}$).
- $\phi$ is the latitude expressed as a positive value (degrees).

Setting $t_{\text{dorm}} = -1.0$ below $20^{\circ}$ ensures that daylength never drops below $T_{DL,\text{mn}} + t_{\text{dorm}}$, disabling photoperiod dormancy in tropical latitudes. Users may also supply a positive basin-wide threshold, which replaces the latitude-based value everywhere, including the tropics.

The response at the start of dormancy depends on the plant's life form. Perennials drop their seed and fruit to the surface residue, and their leaf area index is limited to a species-specific winter minimum. In herbaceous perennials the above-ground growth dies back, and part of its nitrogen and phosphorus moves to the roots. Cold-season annuals keep their biomass, and they go dormant only if they have accumulated less than 75% of the heat units needed for maturity.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Threshold daylength | 5:1.2.1 | Rearranged in `pl_dormant`, which compares `daylength - dormhr(j)` with `daylmn`. |
| Dormancy threshold above $40^{\circ}$ | 5:1.2.2 | Direct in `cli_initwgn`, unless the basin override is set. |
| Dormancy threshold from $20^{\circ}$ to $40^{\circ}$ | 5:1.2.3 | Direct in `cli_initwgn`, unless the basin override is set. |
| Dormancy threshold below $20^{\circ}$ | 5:1.2.4 | Direct in `cli_initwgn`, unless the basin override is set. SWAT 2009 used `0.` instead of `-1.`. |

The threshold `wgn_pms(iwgn)%daylth` is set once, when the weather generator is initialized. A basin value `bsn_prm%dorm_hr` of `1.e-6` or more replaces the latitude rule. The calculation is in [`cli_initwgn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_initwgn.f90#L136-L148):

```fortran
      if (bsn_prm%dorm_hr < 1.e-6) then
        dl = 0.
         if (Abs(wgn(iwgn)%lat) > 40.) then
          dl = 1.
         else if (Abs(wgn(iwgn)%lat) < 20.) then
          dl = -1.
         else
         dl = (Abs(wgn(iwgn)%lat) - 20.) / 20.
         end if
      else
         dl = bsn_prm%dorm_hr
      end if
      wgn_pms(iwgn)%daylth = dl
```

[`hydro_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hydro_init.f90#L106) then copies the threshold to `dormhr(j)` for each HRU. Dormancy transitions for temperature-driven plants (`pldb(idp)%trig == "temp_gro"` in `pl_grow`) are evaluated daily in [`pl_dormant.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_dormant.f90#L29-L105):

```fortran
      if (pcom(j)%plcur(ipl)%idorm == "n" .and. wst(iwst)%weat%daylength - dormhr(j) < wgn_pms(iwgn)%daylmn) then

        !! beginning of temperature based perennial dormant period - above ground senescence
        if (pldb(idp)%typ == "perennial") then
          pcom(j)%plcur(ipl)%idorm = "y"

          !! subtract seed/fruit mass from pools
          seed_drop = pl_mass(j)%seed(ipl)
          pl_mass(j)%seed(ipl) = plt_mass_z
          pl_mass(j)%ab_gr(ipl) = pl_mass(j)%ab_gr(ipl) - seed_drop
          pl_mass(j)%tot(ipl) = pl_mass(j)%tot(ipl) - seed_drop

          !! add seed/fruit mass to residue pool
          pl_mass(j)%abg_rsd(ipl) = pl_mass(j)%abg_rsd(ipl) + seed_drop
          pl_mass(j)%abg_rsd_tot = pl_mass(j)%abg_rsd_tot + seed_drop

          pcom(j)%plcur(ipl)%idorm = "y"
          pcom(j)%plcur(ipl)%phuacc = 0.
          pcom(j)%plstr(ipl)%strsw = 1.
          !! cap winter LAI at lai_min - only acts if autumn senescence did not finish (issue #245)
          pcom(j)%plg(ipl)%lai = min (pcom(j)%plg(ipl)%lai, pldb(idp)%alai_min)
        end if   ! beginning of dormancy for perennial

        !! beginning of temperature based perennial dormant period - above ground senescence
        if (pldb(idp)%typ == "herb_perennial") then
          pcom(j)%plcur(ipl)%idorm = "y"

          !! all above ground biomass dies off - add to residue pool
          !! 60% of n and p in above ground biomass is translocated to roots, 40% goes to residue pool
          pl_mass(j)%root(ipl)%n = pl_mass(j)%root(ipl)%n + 0.6 * pl_mass(j)%ab_gr(ipl)%n
          pl_mass(j)%root(ipl)%p = pl_mass(j)%root(ipl)%p + 0.6 * pl_mass(j)%ab_gr(ipl)%p

          !! 40% of n and p in above ground biomass goes to residue pool
          pl_mass(j)%abg_rsd(ipl)%n = pl_mass(j)%abg_rsd(ipl)%n + 0.4 * pl_mass(j)%ab_gr(ipl)%n
          pl_mass(j)%abg_rsd_tot%n = pl_mass(j)%abg_rsd_tot%n + 0.4 * pl_mass(j)%ab_gr(ipl)%n
          pl_mass(j)%abg_rsd(ipl)%p = pl_mass(j)%abg_rsd(ipl)%p + 0.4 * pl_mass(j)%ab_gr(ipl)%p
          pl_mass(j)%abg_rsd_tot%p = pl_mass(j)%abg_rsd_tot%p + 0.4 * pl_mass(j)%ab_gr(ipl)%p

          !! 100% of m and c in above ground biomass goes to residue pool
          pl_mass(j)%abg_rsd(ipl)%m = pl_mass(j)%abg_rsd(ipl)%m + pl_mass(j)%ab_gr(ipl)%m
          pl_mass(j)%abg_rsd_tot%m = pl_mass(j)%abg_rsd_tot%m + pl_mass(j)%ab_gr(ipl)%m
          pl_mass(j)%abg_rsd(ipl)%c = pl_mass(j)%abg_rsd(ipl)%c + pl_mass(j)%ab_gr(ipl)%c
          pl_mass(j)%abg_rsd_tot%c = pl_mass(j)%abg_rsd_tot%c + pl_mass(j)%ab_gr(ipl)%c

          pcom(j)%plcur(ipl)%idorm = "y"
          pcom(j)%plcur(ipl)%phuacc = 0.
          pcom(j)%plstr(ipl)%strsw = 1.
          pcom(j)%plg(ipl)%lai = 0.
        end if   ! beginning of dormancy for perennial

        !! beginning of cool season annual dormant period
        if (pldb(idp)%typ == "cold_annual") then
          if (pcom(j)%plcur(ipl)%phuacc < 0.75) then
            pcom(j)%plcur(ipl)%idorm = "y"
            pcom(j)%plstr(ipl)%strsw = 1.
          end if
        end if  ! beginning of cool season annual dormant period

      end if    ! beginning of dormancy

      !! check if end of dormant period
      if (pcom(j)%plcur(ipl)%idorm == "y" .and. wst(iwst)%weat%daylength - dormhr(j) >=   &
                                                                wgn_pms(iwgn)%daylmn) then
        if (pldb(idp)%typ == "perennial" .or. pldb(idp)%typ == "herb_perennial") then
          !! end of perennial dormant period
          pcom(j)%plcur(ipl)%idorm = "n"
          pcom(j)%plcur(ipl)%phuacc = 0.
          pcom(j)%plg(ipl)%d_senes = 0
        end if

        !! end of cool season annual dormant period
        if (pldb(idp)%typ == "cold_annual") then
          pcom(j)%plcur(ipl)%idorm = "n"
          pcom(j)%plcur(ipl)%phuacc = 0.
        end if

      end if    ! end of dormant period
```

From source reading, the code behaves as follows:

- `perennial` plants transfer only `seed` biomass (`seed_drop`) to residue at dormancy ([lines 36–43](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_dormant.f90#L36-L43)), and winter LAI is capped at [lai\_min](../../../introduction-1/databases/plants.plt/lai_min.md), `pldb(idp)%alai_min` ([line 49](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_dormant.f90#L49)). Trees belong to this category. The input [bm\_dieoff](../../../introduction-1/databases/plants.plt/bm_dieoff.md), `pldb(idp)%bm_dieoff`, is not used here; it applies only to year-end mortality in `pl_mortality`.
- `herb_perennial` plants transfer 100% of above-ground mass and carbon and 40% of above-ground nitrogen and phosphorus to surface residue, and 60% of the nitrogen and phosphorus to roots ([lines 58–71](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_dormant.f90#L58-L71)). The routine never clears `ab_gr` or subtracts it from `tot`, `leaf`, `stem`, or `seed`, so the biomass and nutrients are duplicated on dormancy entry.
- `cold_annual` plants enter dormancy only if `phuacc < 0.75` ([line 81](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_dormant.f90#L81)). `cold_annual_tuber` has no dormancy check in `pl_dormant`.
- When dormancy ends, the heat-unit fraction `phuacc` is reset to zero for perennials, herbaceous perennials, and cold annuals ([lines 92–103](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_dormant.f90#L92-L103)).
- Moisture-driven plants (`trig == "moisture_gro"`) bypass `pl_dormant` completely in `pl_grow`.
- On the first simulation day, [`hydro_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hydro_init.f90#L118-L124) applies the daylength test to every growing plant without checking its type or trigger. A plant type that `pl_dormant` does not release, such as `warm_annual` or `cold_annual_tuber`, stays dormant until a kill operation resets it. A planting operation cannot release it, because planting skips a plant that is already growing ([`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L94-L98)).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $T_{DL,\text{thr}}$ (h) | `wgn_pms(iwgn)%daylmn + dormhr(j)` | Not stored; the comparison in `pl_dormant` is rearranged |
| $T_{DL,\text{mn}}$ (h) | `wgn_pms(iwgn)%daylmn` | Minimum annual daylength from `cli_initwgn`; see [Section 1](../../section-1-climate/chapter-1-1-energy/sun-earth-relationships/solar-noon-sunrise-sunset-and-daylength.md) |
| $t_{\text{dorm}}$ (h) | `dormhr(j)`, copied from `wgn_pms(iwgn)%daylth` | [dorm\_hr](../../../introduction-1/basin-1/parameters.bsn/dorm_hr.md) in `parameters.bsn`, or the latitude rule in `cli_initwgn` |
| $\phi$ (degrees) | `Abs(wgn(iwgn)%lat)` | Weather-generator station [latitude](../../../introduction-1/climate/weather-wgn.cli/latitude.md) in `weather-wgn.cli` |

### Changes from SWAT 2009

- Equation 5:1.2.4 gives $-1.0$ below $20^{\circ}$ latitude instead of $0.0$, and the basin input `dorm_hr` can override the latitude rule.
- SWAT 2009 converted 10% of perennial biomass, or a tree-specific fraction, to residue at the start of dormancy. SWAT+ drops only the seed of perennials and trees.
- SWAT+ adds the herbaceous perennial response and limits dormancy to plants with the temperature trigger.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report 406. Section 5:1.2, equations 5:1.2.1–5:1.2.4. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=336)
