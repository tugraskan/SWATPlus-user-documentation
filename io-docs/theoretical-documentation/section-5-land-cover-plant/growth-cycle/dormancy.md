# Dormancy

SWAT+ assumes perennials, herbaceous perennials, and temperature-driven cold-season annuals enter dormancy when daylength approaches the minimum annual daylength at the HRU's latitude. While dormant, plants cease biomass growth, nutrient uptake, leaf expansion, and root growth.

The threshold daylength governing entry into and exit from dormancy is:

$$
T_{DL,\text{thr}} = T_{DL,\text{mn}} + t_{\text{dorm}} \qquad \text{5:1.2.1}
$$

where:

- $T_{DL,\text{thr}}$ is the threshold daylength ($\text{hr}$).
- $T_{DL,\text{mn}}$ is the minimum annual daylength at the HRU latitude ($\text{hr}$).
- $t_{\text{dorm}}$ is the dormancy daylength threshold ($\text{hr}$).

When daily daylength drops below $T_{DL,\text{thr}}$ in autumn, eligible plants enter dormancy; they resume active growth once daylength equals or exceeds $T_{DL,\text{thr}}$.

By default, SWAT+ computes $t_{\text{dorm}}$ from positive watershed latitude $\phi$ (degrees):

$$
t_{\text{dorm}} = 1.0 \qquad \text{if } \phi > 40^{\circ}\text{ N or S} \qquad \text{5:1.2.2}
$$

where:

- $t_{\text{dorm}}$ is the dormancy daylength threshold ($\text{hr}$).
- $\phi$ is the latitude of the watershed, taken as a positive value (degrees).

$$
t_{\text{dorm}} = \frac{\phi - 20}{20} \qquad \text{if } 20^{\circ}\text{ N or S} \le \phi \le 40^{\circ}\text{ N or S} \qquad \text{5:1.2.3}
$$

where:

- $t_{\text{dorm}}$ is the dormancy daylength threshold ($\text{hr}$).
- $\phi$ is the latitude of the watershed, taken as a positive value (degrees).

$$
t_{\text{dorm}} = -1.0 \qquad \text{if } \phi < 20^{\circ}\text{ N or S} \qquad \text{5:1.2.4}
$$

where:

- $t_{\text{dorm}}$ is the dormancy daylength threshold ($\text{hr}$).
- $\phi$ is the latitude of the watershed, taken as a positive value (degrees).

Setting $t_{\text{dorm}} = -1.0$ below $20^{\circ}$ ensures that daylength never drops below $T_{DL,\text{mn}} + t_{\text{dorm}}$, disabling photoperiod dormancy in tropical latitudes. Users may also supply a positive basin-wide dormancy hour override.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 5:1.2.1 Dormancy threshold daylength | $T_{DL,\text{thr}} = T_{DL,\text{mn}} + t_{\text{dorm}}$ | **Rearranged in `pl_dormant`**: compares `daylength - dormhr(j)` with `daylmn` |
| 5:1.2.2 High-latitude dormancy threshold | $t_{\text{dorm}} = 1.0 \qquad \text{if } \phi > 40^{\circ}\text{ N or S}$ | **Exact match in `cli_initwgn`** (skipped when basin `dorm_hr >= 1.e-6`) |
| 5:1.2.3 Mid-latitude dormancy threshold | $t_{\text{dorm}} = \frac{\phi - 20}{20} \qquad \text{if } 20^{\circ}\text{ N or S} \le \phi \le 40^{\circ}\text{ N or S}$ | **Exact match in `cli_initwgn`** |
| 5:1.2.4 Tropical dormancy threshold | $t_{\text{dorm}} = -1.0 \qquad \text{if } \phi < 20^{\circ}\text{ N or S}$ | **Modified in `cli_initwgn`**: SWAT+ uses `-1.` where SWAT 2009 used `0.` |

Default latitude dormancy threshold `wgn_pms(iwgn)%daylth` (or basin override `bsn_prm%dorm_hr >= 1.e-6`) is computed in [`cli_initwgn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_initwgn.f90#L136-L148):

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

Dormancy transitions for temperature-driven plants (`pldb(idp)%trig == "temp_gro"` in `pl_grow`) are evaluated daily in [`pl_dormant.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_dormant.f90#L29-L105):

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

By source reading, four runtime behaviors differ from SWAT 2009:

- `perennial` dormancy transfers only `seed` biomass (`seed_drop`) to residue ([`pl_dormant.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_dormant.f90#L36-L43)) and caps winter LAI at `min(lai, alai_min)` ([`pl_dormant.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_dormant.f90#L49)) rather than applying a fixed 10% biomass drop or tree `bm_dieoff` fraction.
- `herb_perennial` transfers 100% of `ab_gr` mass/C and 40% of N/P to surface residue and 60% of N/P to roots ([`pl_dormant.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_dormant.f90#L58-L71)), but never zeros `pl_mass(j)%ab_gr(ipl)` or subtracts it from `tot(ipl)` / `leaf` / `stem` / `seed`, duplicating biomass and nutrients on dormancy entry.
- `cold_annual` enters dormancy only if `phuacc < 0.75` ([`pl_dormant.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_dormant.f90#L81)), while `cold_annual_tuber` has no dormancy check in `pl_dormant`.
- Moisture-driven plants (`trig == "moisture_gro"`) bypass `pl_dormant` completely in `pl_grow`.

Other inputs and state used here: minimum dormant LAI, held in `pldb(idp)%alai_min` ([lai\_min](../../../introduction-1/databases/plants.plt/lai_min.md) in `plants.plt`); biomass die-off fraction, held in `pldb(idp)%bm_dieoff` ([bm\_dieoff](../../../introduction-1/databases/plants.plt/bm_dieoff.md) in `plants.plt` (used in `pl_mortality`, not `pl_dormant`)).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $t_{\text{dorm}}$ (hr) | `dormhr(j)` (`wgn_pms%daylth` or `bsn_prm%dorm_hr`) | [dorm\_hr](../../../introduction-1/basin-1/parameters.bsn/dorm_hr.md) in `parameters.bsn` or latitude curve in `cli_initwgn` |
| $T_{DL,\text{mn}}$ (hr) | `wgn_pms(iwgn)%daylmn` | Minimum annual daylength in `cli_initwgn`; see [Section 1](../../section-1-climate/chapter-1-1-energy/sun-earth-relationships/solar-noon-sunrise-sunset-and-daylength.md) |
| $T_{DL,\text{thr}}$ (hr) | `wgn_pms(iwgn)%daylmn + dormhr(j)` (implicit) | Never stored; the comparison in `pl_dormant` is rearranged |
| $\phi$ (degrees) | `Abs(wgn(iwgn)%lat)` | Weather-generator station latitude |

### Changes from SWAT 2009

- Equation 5:1.2.4 sets `dl = -1.0` below $20^{\circ}$ latitude in `cli_initwgn` instead of `0.0`, and accepts basin override `bsn_prm%dorm_hr >= 1.e-6`.
- `pl_dormant` executes only for `trig == "temp_gro"`, drops only `seed` for `perennial` (`min(lai, alai_min)`), splits `herb_perennial` above-ground N/P `60%/40%` without clearing `ab_gr`, and checks `phuacc < 0.75` for `cold_annual`.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §5:1.2, Eqs. 5:1.2.1–5:1.2.4 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
