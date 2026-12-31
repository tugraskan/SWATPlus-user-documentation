# Grazing Operation

The grazing operation simulates daily removal of live aboveground plant biomass and deposition of manure over a specified period, representing pasture or range grazed by livestock. A scheduled grazing period begins on a calendar date or at a heat-unit threshold, and grazing can also be triggered directly by a decision-table rule.

Because grazing specifies an absolute daily dry-matter intake rather than a fraction of standing biomass, heavy grazing can reduce cover enough to increase soil erosion. To guard against this, a minimum aboveground biomass threshold is checked before each grazing event. If standing community aboveground biomass falls below that threshold, no biomass is removed and no manure is deposited on that day. Because the check occurs before removal, intake on an eligible day can leave the pasture below the threshold.

For an eligible event with positive standing biomass, the requested daily intake divided by community aboveground biomass (capped at one) sets the fraction removed from each plant's aboveground pools:

$$
f_{\text{eat}} = \min\!\left(1,\,\frac{I}{B}\right)
$$

where:

* $f_{\text{eat}}$ is the daily intake fraction (dimensionless),
* $I$ is the requested dry-matter intake for the event (kg/ha), and
* $B$ is the total community aboveground biomass before the event (kg/ha).

Each plant's seed, leaf, and stem pools—and its corresponding organic carbon, nitrogen, and phosphorus—are reduced proportionally by the intake fraction, and the removed aboveground mass is subtracted from total plant biomass:

$$
X_{\text{after},i} = (1 - f_{\text{eat}})\,X_{\text{before},i}
$$

where:

* $X_{\text{after},i}$ is the mass per hectare of an aboveground constituent of plant $i$ after intake (kg dry matter, C, N, or P per ha),
* $X_{\text{before},i}$ is the corresponding mass before intake (kg dry matter, C, N, or P per ha), and
* $f_{\text{eat}}$ is the daily intake fraction (dimensionless).

Manure supplies nutrients independently of the amount of plant material consumed. For nitrogen and phosphorus, the gross nutrient load deposited per event equals the dry manure rate multiplied by the sum of its mineral and organic mass fractions:

$$
L_q = M\,(f_{\text{min},q} + f_{\text{org},q})
$$

where:

* $L_q$ is the gross deposited load of nutrient $q$ (kg N/ha or kg P/ha),
* $M$ is the dry manure mass deposited for the event (kg/ha),
* $f_{\text{min},q}$ is the mineral mass fraction of nutrient $q$ in manure (dimensionless), and
* $f_{\text{org},q}$ is the organic mass fraction of nutrient $q$ in manure (dimensionless).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Intake fraction | Unnumbered | Direct in [`pl_graze.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_graze.f90#L38-L56); loop exits early at first plant `< 1.e-6` kg/ha, and trampling is hardcoded to `0.`. |
| Aboveground pool removal | Unnumbered | Direct componentwise scaling on `seed`, `leaf`, `stem`, `ab_gr`, and `tot` in [`pl_graze.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_graze.f90#L52-L56). |
| Gross manure N and P | Unnumbered | Direct in [`pl_graze.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_graze.f90#L89-L96); passes `manure_db` row directly as `manure_om` index and double-counts into `fertn`/`fertp`. |

#### Scheduling, intake, and regrowth setback

Scheduled `graz` operations ([`mgt_operatn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operatn.f90#L46-L85), [`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L439-L444)) activate grazing for `Int(op3)` days using the record matched in [`read_mgtops.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/read_mgtops.f90#L159-L165). Daily dispatch in [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L374-L385) increments `ndeat(j)` before calling `pl_graze` and stops on `ndeat(j) == grz_days(j)`, so days skipped for low biomass still consume duration and `grz_days <= 0` never satisfies the stop test. Decision-table `graze` actions ([`dtbl_lum_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/dtbl_lum_read.f90#L257-L263), [`actions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L776-L789)) invoke `pl_graze` once per firing with no duration cap, but `pl_graze` uses `ihru` rather than the action's resolved target `j` (so a cross-HRU action can graze the current HRU instead).

[`pl_graze.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_graze.f90#L38-L56)

```fortran
      if (pl_mass(j)%ab_gr_com%m < graze%biomin) return

      do ipl = 1, pcom(j)%npl
        !! set initial biomass before eating and trampling
        dmi = pl_mass(j)%ab_gr(ipl)%m
        if (dmi < 1.e-6) exit

        !! remove biomass eaten - assume evenly divided by biomass of plant
        !! later we can add preferences - by animal type or simply by n and p content
        eat_plant =  graze%eat / pl_mass(j)%ab_gr_com%m
        eat_plant = amin1 (eat_plant, 1.)

        !! remove biomass and organics from plant pools
        !! update remaining plant organic pools
        pl_mass(j)%seed(ipl) = pl_mass(j)%seed(ipl) - eat_plant * pl_mass(j)%seed(ipl)
        pl_mass(j)%leaf(ipl) = pl_mass(j)%leaf(ipl) - eat_plant * pl_mass(j)%leaf(ipl)
        pl_mass(j)%stem(ipl) = pl_mass(j)%stem(ipl) - eat_plant * pl_mass(j)%stem(ipl)
        pl_mass(j)%tot(ipl) = pl_mass(j)%tot(ipl) - eat_plant * pl_mass(j)%ab_gr(ipl)
        pl_mass(j)%ab_gr(ipl) = pl_mass(j)%ab_gr(ipl) - eat_plant * pl_mass(j)%ab_gr(ipl)
```

Line 43 exits the entire plant loop at the first plant below `1.e-6` kg/ha, which can skip later plants with biomass in a multi-species community. At [`#L58-L68`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_graze.f90#L58-L68), `tramp_plant` is hardcoded to `0.`, disabling trampling transfers to surface residue. Lines 71–80 apply a biomass-dependent setback using raw requested `graze%eat` with no lower bound (so large intake can drive `lai` and `phuacc` negative when `1 < dmi < 2500` kg/ha), and leave both unchanged when `dmi >= 2500` kg/ha:

[`pl_graze.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_graze.f90#L71-L80)

```fortran
        if (dmi > 1.) then
          !! assume lai doesn't start decreasing until 2,500 kg/ha at 1.0 lai per 1000 kg/ha
          if (dmi < 2500.) then
            pcom(j)%plg(ipl)%lai = pcom(j)%plg(ipl)%lai - graze%eat / 1000.
            pcom(j)%plcur(ipl)%phuacc = pcom(j)%plcur(ipl)%phuacc * (1. - graze%eat / 1000.)
          end if
        else
          pcom(j)%plg(ipl)%lai = 0.05
          pcom(j)%plcur(ipl)%phuacc = 0.
        endif
```

#### Manure lookup and deposition

[`mgt_read_grazeops.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_read_grazeops.f90#L48-L61) stores the `manure_db` row index in `manure_id`, while [`manure_db_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/manure_db_read.f90#L46-L57) resolves each manure record's `iorg_min` pointer into `manure_om` (read in [`manure_orgmin_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/manure_orgmin_read.f90#L46-L52)). `pl_graze` passes `it = graze%manure_id` straight into `pl_manure` and indexes `manure_om(it)` directly, bypassing `iorg_min` (so mismatched row ordering applies the wrong composition). [`pl_manure.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_manure.f90#L67-L182) deposits water, mineral N and P, and organic pools into soil layer 1 at `surf_frac = 1.0`, skips bacteria, pathogen, and salt calls (unlike decision-table `manure` in [`actions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L409-L411)), and adds the manure N and P into `fertn`/`fertp` as well as `grazn`/`grazp` (double-counting in nutrient balance outputs). These defects are tracked in [Model issues](../../../../MODEL_ISSUES.md).

[`pl_graze.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_graze.f90#L89-L96)

```fortran
        it = graze%manure_id
        manure_kg = graze%manure
        if (manure_kg > 0. .and. it > 0) then
          call pl_manure (it, manure_kg, 1.0)
          !! grazing manure N and P for the grazn/grazp landscape output
          grazn = manure_kg * (manure_om(it)%forgn + manure_om(it)%fminn)
          grazp = manure_kg * (manure_om(it)%forgp + manure_om(it)%fminp)
        end if
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $f_{\text{eat}}$ | `eat_plant` | Computed in [`pl_graze.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_graze.f90#L47-L48) |
| $I$ | `graze%eat` | [bm_eat](../../../introduction-1/management-practices/graze.ops/eat.md) in `graze.ops` |
| $B$ | `pl_mass(j)%ab_gr_com%m` | Total community aboveground biomass (gated by [grz_bm_min](../../../introduction-1/management-practices/graze.ops/bio_min.md)) |
| $X_{\text{before},i}$, $X_{\text{after},i}$ | `pl_mass(j)%seed`, `%leaf`, `%stem`, `%ab_gr`, `%tot` | Plant community organic pools in [`pl_graze.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_graze.f90#L52-L56) |
| $L_q$ | `grazn`, `grazp` | Gross grazing manure N and P in [`pl_graze.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_graze.f90#L94-L95) |
| $M$ | `graze%manure` | [man_amt](../../../introduction-1/management-practices/graze.ops/manure.md) in `graze.ops` |
| $f_{\text{min},q}$, $f_{\text{org},q}$ | `manure_om(it)%fminn`/`%forgn`, `%fminp`/`%forgp` | [manure_om.frt](../../../introduction-1/databases/manure_om.frt/README.md) composition fractions |

### Changes from SWAT 2009

* Adds decision-table grazing actions alongside scheduled multi-day grazing periods.
* Replaces the fertilizer-database manure lookup with the dedicated manure database and applies grazing manure to soil layer 1 at full surface fraction without bacteria or pathogen deposition.
* Uses a biomass-dependent regrowth setback based on requested intake rather than a setback proportional to the removed fraction, and leaves trampling inactive.

Table 6:1-3: SWAT 2009 grazing variables mapped to SWAT+ equivalents (replaces legacy Table 6:1-3 image).

| SWAT 2009 variable (`.mgt`) | SWAT+ field | Origin |
| --- | --- | --- |
| `MONTH/DAY` or `HUSC` | `mon`/`day` or `hu_sch` | `management.sch` (`mgt_operatn`) |
| `MGT_OP = 9` | `op_typ = graz` (or `graze` action) | `management.sch` or `lum.dtl` |
| `GRZ_DAYS` | `Int(op_data3)` | [op_data3](../../../introduction-1/landuse-and-management/management.sch/op_data3.md) in `management.sch` |
| `BIO_EAT` | `grazeop_db%eat` | [bm_eat](../../../introduction-1/management-practices/graze.ops/eat.md) in `graze.ops` |
| `MANURE_ID` | `grazeop_db%fertnm` | `manure_db` lookup in `graze.ops` |
| `MANURE_KG` | `grazeop_db%manure` | [man_amt](../../../introduction-1/management-practices/graze.ops/manure.md) in `graze.ops` |
| `BIO_TRMP` | `grazeop_db%tramp` (forced to `0.`) | `graze.ops` |
| `BIO_MIN` | `grazeop_db%biomin` | [grz_bm_min](../../../introduction-1/management-practices/graze.ops/bio_min.md) in `graze.ops` |

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:1.3, Table 6:1-3, pp. 358–359. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=385)
