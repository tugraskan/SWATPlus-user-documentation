# Section 5: Land Cover/Plant

The plant growth component of SWAT+ is derived from the EPIC crop growth model. Phenological development is driven by accumulated heat units or temperature/moisture triggers, potential daily biomass accumulation follows Monteith's radiation-use efficiency approach, and daily growth can be constrained by temperature, water, aeration, nitrogen, phosphorus, or optional salinity stress. Unlike simplified single-crop formulations, SWAT+ simulates a multi-species plant community within each HRU with dedicated leaf, stem, seed/fruit, and root mass pools, while omitting detailed root-architecture mechanics and micronutrient toxicity responses.

Section 5 is organized into three chapters matching the daily HRU plant execution sequence:

- [Chapter 5:1: Growth Cycle](growth-cycle/README.md) — dormancy, heat-unit accumulation, and phenological leaf/canopy stages.
- [Chapter 5:2: Potential Growth](optimal-growth/README.md) — radiation interception, potential biomass, root/leaf/seed growth, soil water uptake, nutrient uptake, nitrogen fixation, and crop yield.
- [Chapter 5:3: Actual Growth](actual-growth/README.md) — daily environmental growth stresses, growth scaling, and harvested grain/tuber/residue adjustments.

### Source Code Implementation

**Classification: Structural evolution (multi-species community `pl_grow` dispatch and HRU stress-average reporting in `hru_control`).**

Daily HRU plant community growth (`pl_grow`), annual yield resets, and community-averaged stress indicators (`1. - strsx`) for active pre-maturity crops execute in [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L445-L478):

```fortran
        !! compute plant biomass, leaf, root and seed growth
        call pl_grow

        !! reset harvested biomass and number of harvests for yearly yield output
        if (time%end_yr == 1) then
          do ipl = 1, pcom(j)%npl
            pl_mass(j)%yield_yr(ipl) = plt_mass_z
            pcom(j)%plcur(ipl)%harv_num_yr = 0
          end do
        end if

        !! compute total parms for all plants in the community
        strsw_av = 0.; strsa_av = 0.; strsn_av = 0.; strsp_av = 0.; strstmp_av = 0.
        strss_av = 0.
        npl_gro = 0
        do ipl = 1, pcom(j)%npl
          if (pcom(j)%plcur(ipl)%gro == 'y' .and. pcom(j)%plcur(ipl)%idorm == 'n'       &
                                            .and. pcom(j)%plcur(ipl)%phuacc <= 1.) then
            npl_gro = npl_gro + 1
            strsw_av = strsw_av + (1. - pcom(j)%plstr(ipl)%strsw)
            strsa_av = strsa_av + (1. - pcom(j)%plstr(ipl)%strsa)
            strsn_av = strsn_av + (1. - pcom(j)%plstr(ipl)%strsn)
            strsp_av = strsp_av + (1. - pcom(j)%plstr(ipl)%strsp)
            strss_av = strss_av + (1. - pcom(j)%plstr(ipl)%strss)
            strstmp_av = strstmp_av + (1. - pcom(j)%plstr(ipl)%strst)
          end if
        end do
        if (npl_gro > 0) then
          strsw_av = strsw_av / npl_gro
          strsa_av = strsa_av / npl_gro
          strsn_av = strsn_av / npl_gro
          strsp_av = strsp_av / npl_gro
          strstmp_av = strstmp_av / npl_gro
        end if
```

Notice `strss_av` is summed across active community plants at line 468 but omitted when dividing the other community averages by `npl_gro` at lines 473–477. Within `pl_grow`, active non-dormant plants run `pl_biomass_gro`, `pl_root_gro`, `pl_leaf_gro`, `pl_leaf_senes`, `pl_seed_gro`, and `pl_partition` in sequence (and `pl_mortality` at `time%end_yr == 1`).

Table: SWAT+ source modules governing Section 5 plant growth processes.

| Process | Routine | Origin |
| --- | --- | --- |
| HRU daily plant call | `hru_control`, `pl_grow` | Daily landscape loop dispatching each community plant `ipl` |
| Potential growth and uptake | `pl_community`, `pl_waterup`, `pl_nup`, `pl_pup`, `pl_nfix` | [Chapter 5:2](optimal-growth/README.md) |
| Growth stresses and harvest | `pl_tstr`, `nuts`, `pl_biomass_gro`, `pl_seed_gro`, `mgt_harv*` | [Chapter 5:3](actual-growth/README.md) |

### Related literature

The underlying EPIC-based crop growth, radiation-use efficiency, stress-response, and harvest index framework follows Neitsch et al. (2011) and Williams et al. (1984).

### Changes from SWAT 2009

SWAT+ replaces single-crop HRU plant state with multi-species communities (`pcom(j)%plcur(ipl)`), organ-resolved mass pools (`pl_mass`), aeration (`strsa`) and optional salinity (`strss`) growth constraints, and continuous daily seed/tuber partitioning.
