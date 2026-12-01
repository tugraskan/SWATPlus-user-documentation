# SWAT+ Theoretical Documentation Gap Audit

- **Source:** SWAT+ `dev`, commit `43ce5456613df2a4e6910464865557d657c34ff5`, read from a `git archive` export and `git show`/`git grep`. No Tamandua server was used.
- **Docs:** branch `theory-docs/dev-gap-audit` (from `3d7ef47c`).
- **Companion files:** `THEORY_RECONCILIATION_MATRIX.csv` (412 rows across `T001`–`T434`, excluding 22 I/O-duplicated rows) and `THEORY_PROPOSED_TOC.md`.
- **Method:** static reading only. SWAT+ was not built or run.

## 1. Executive summary

| Disposition | Existing pages | New pages | Total rows |
| --- | ---: | ---: | ---: |
| Keep & Verify | 233 | - | 233 |
| Rewrite / Modernize | 110 | - | 110 |
| Retire / Fold into Legacy Note | 34 | - | 34 |
| Add New Page | - | 35 | 35 |
| **Total** | **377** | **35** | **412** |

The proposed tree stays within the existing **8 top-level sections** (`Section 1`–`Section 8`) and has **378 pages** (377 - 34 + 35).

### Intentionally omitted from Theoretical Documentation (already covered in Intro / I/O docs)

Topics that describe model mechanics, object wiring, rule logic, or calibration workflows without standalone physical/chemical equations are **not** duplicated as new theory sections; instead, theory pages cross-link to the existing documentation:

- **Model structure & spatial connectivity** (previously drafted as Section 0) → documented in `io-docs/introduction/basin/spatial-objects.md` and `io-docs/introduction-1/` (`connectivity/`, `routing-units/`, `landscape-units/`, `point-sources-and-inlets/`). Only the two equation-bearing pieces (`unit_hyd` and HRU-to-HRU run-on) are folded into Chapter 2:1.
- **Decision tables** (previously Section 9) → documented in `io-docs/introduction-1/decision-tables/`; actual management/reservoir release formulas stay on Section 6 / Section 8 pages.
- **Water allocation mechanics** (previously Section 10) → setup, priorities, and transfers live in `io-docs/introduction-1/water-allocation/`; only a single concise balance/conveyance-loss page is kept under Section 6 Water Management.
- **Calibration algorithms** (previously Section 14) → already documented (including the soft-calibration equations) in `io-docs/introduction/calibration.md` and `io-docs/introduction-1/calibration/`.

**How far to trust the dispositions.** This is a Step 1-2 triage. Pages were screened by title, equation numbers and opening text, and a smaller set was read further. Dispositions rest on the Fortran routine that runs the process. They are **not** equation-by-equation proofs:

- `Keep & Verify` means the process still runs in recognisably the same form. Every equation, constant and unit still has to be checked during authoring, and some of these pages will move to `Rewrite`.
- Climate, runoff, ET, soil water, aquifer, channel, reservoir, wetland, erosion, plant growth, soil N/P, pesticide and filter-strip code was read directly. gwflow, salinity, constituents, water allocation, calibration, carbon and parts of management and pathogens were assessed from the call graph, routine headers and partial reading.
- No literature was opened or checked. `source_readiness` records what still has to be done.

**The main findings**

1. The largest structural gap is that the theory docs describe a subbasin-reach model. `dev` runs spatial objects (HRU, routing unit, aquifer, channel, reservoir, recall, gwflow and others) connected through `command.f90`.
2. Channel sediment routing, potholes, ponds and several 2012 options are gone. Peak runoff rate, aquifers, channel routing and reservoir release work differently.
3. One pilot page drifted between `6f515368` and `43ce5456` (section 3).
4. Reading the code turned up suspected source defects (section 5). Settle these before the affected pages are written.

### Live versus uncalled code

| Measure | Count |
| --- | ---: |
| Files in `src/` | 656 |
| Program units parsed | 751 |
| Units reachable from `main` | 624 |
| Unreachable units | 127 |
| of which helpers inside `*_module.f90` | 95 |
| of which standalone routines and utilities | 32 |
| Live files after filtering out I/O, setup-read, header and module files by name | 303 |
| of which mapped to at least one matrix row | 302 |

The one unmapped file is `flow_dur_curve.f90` (output statistics). The 303 count comes from a file-name filter, so it includes some bookkeeping routines and excludes physics held in module files.

**Call-graph limits.** Reachability is textual: `call` statements and known function names, with comments removed. It does not resolve operator or generic interfaces, so many of the 95 module helpers are probably used through overloaded `+`, `*` and `/`; do not treat them as dead. "Reachable" also does not mean "executed": many paths depend on input switches (section 2).

## 2. Live call graph

### Initialization (`main.f90.in`)

`proc_bsn` → `proc_date_time` → `proc_db` → `proc_read` → `hyd_connect` → `proc_hru` → `proc_cha` → `proc_aqu` → `proc_cond` → `hru_dtbl_actions_init` → `proc_res` → wetland and water-use setup → `proc_cal` → `soil_nutcarb_init` → `proc_open` → `unit_hyd_ru_hru` → `dr_ru` → `hyd_connect_out` → `time_control` (or `calsoft_control` when soft calibration is on) → `calhard_control`

Model parameters are computed during setup, for example in `cli_initwgn`, `cn2_init`/`curno`, `topohyd_init`, `hydro_init`, `time_conc_init`, `sd_hydsed_init`, `res_initial`, `aqu_initial`, `plantparm_init` and `soil_nutcarb_init`.

### Daily loop (`time_control.f90`)

`sim_initday` → `climate_control` → `cli_atmodep_time_control` → land-use and scenario `conditions`/`actions` → `mallo_control` → `wallo_start_day` → `command`. With `cswat = 0`, biological mixing is applied once a year by `mgt_newtillmix_cswat0`.

### Object loop (`command.f90`)

| Object | Routine | Main process modules |
| --- | --- | --- |
| `hru` | `hru_control` | see below |
| `hru_lte` | `hru_lte_control` | simplified HRU physics |
| `ru` | `ru_control` | routing-unit aggregation |
| `gwflow` | `gwflow_simulate` | `gwflow_*` |
| `aqu` | `aqu_1d_control` | salt and constituent reactions, `wallo_control` |
| `res` | `res_control` | `res_hydro`, `res_sediment`, `res_nutrient`, `res_pest`, `res_salt`, `res_cs` |
| `recall` | inline, `recall_nut`, `recall_salt`, `recall_cs` | imposed loads |
| `dr` | `constit_hyd_mult` | delivery ratios |
| `chandeg` | `sd_channel_control3` | `sd_channel_sediment3`, `ch_rtmusk`, `ch_watqual4`, `ch_rtpest`, `ch_rtpath`, `ch_temp` |

### HRU order (`hru_control.f90`)

Allocation and automation → albedo, salt and constituent chemistry, soil temperature → canopy (Green-Ampt only) and snow → run-on routing → cracks → `et_pot`, `et_act` → `mgt_operatn` → `surface` (runoff, peak rate, erosion) → wetland and paddy → `swr_percmain` (percolation, lateral, tile) → grazing → residue, mineralization or carbon, nitrification, P sorption → septic → plant community and growth → pesticides → enrichment and sediment-bound nutrients → deposition and leaching → salt and constituent leaching → pathogens → urban → lags → filter strips, waterways, BMPs → water quality → `hru_hyds`.

### Input switches that change which physics runs (`codes.bsn`)

| Code | Effect |
| --- | --- |
| `pet` | 0 Priestley-Taylor (default), 1 Penman-Monteith, 2 Hargreaves, 3 measured |
| `gampt` | curve number or Green-Ampt |
| `sed_det` | peak rate: NRCS peak-rate factor (default) or half-hour intensity |
| `rte` | channel: variable storage or Muskingum |
| `uhyd` | unit hydrograph shape |
| `crk` | crack flow |
| `cswat` | 0 static soil carbon, 2 CENTURY-type; 1 is reserved and not implemented |
| `sol_P_model` | original or Vadas-White soil P |
| `wtdn`, `tdrn` | water-table and tile-drain method |
| `lapse` | elevation lapse rates |
| `qual2e` | in-stream nutrient simplification |
| `gwflow` | 1-D aquifers or gridded groundwater |

### Uncalled legacy or orphaned routines in `src/`

| Routine | Note |
| --- | --- |
| `ch_rtday`, `ch_rthr` | legacy daily and hourly channel sediment routing |
| `ch_rchinit`, `channel_surf_link` | legacy channel setup |
| `nut_denit` | call commented out; denitrification is inline in `nut_nminrl` and `cbn_zhang2` |
| `cs_irrig`, `salt_irrig` | call to `salt_irrig` commented out in `wallo_pou_deliv` |
| `wallo_transfer` | superseded within water allocation |
| `gwflow_pump_allo` | not called |
| `hru_erfc` (`erfc.f90`) | not called |
| `pathogen_db_read`, `recall_read_cs`, `recall_read_salt`, `reg_read_elements`, `water_orcv_read`, `lsreg_output`, `hcsin_output`, `hcsout_output`, `header_cs`, `header_snutc`, `icl`, `utils` helpers | readers, output and utilities |

## 3. Pilot drift report (`6f515368` → `43ce5456`)

Every pinned `#L` range in the 11 pilot files was compared line for line. 35 of 36 links point to identical text at the same line numbers. One changed.

| Pilot page | Links | Result | Matrix status |
| --- | ---: | --- | --- |
| `1-1.2.1-extraterrestrial-radiation.md` | 3 | identical | `unchanged_in_dev` |
| `1-1.2.2-solar-radiation-under-cloudless-skies.md` | 1 | identical | `unchanged_in_dev` |
| `1-1.2.3-daily-solar-radiation.md` | 3 | identical | `unchanged_in_dev` |
| `1-1.2.4-hourly-solar-radiation.md` | 2 | identical | `unchanged_in_dev` |
| `1-1.2.5-daily-net-radiation.md` | 5 | **4 identical, 1 changed** | `drifted_in_dev` |
| `solar-radiation/README.md` | 0 | no code links | `unchanged_in_dev` |
| `sun-earth-relationships/README.md` | 0 | no code links | `unchanged_in_dev` |
| `distance-between-earth-and-sun.md` | 3 | identical | `unchanged_in_dev` |
| `solar-declination.md` | 2 | identical | `unchanged_in_dev` |
| `solar-noon-sunrise-sunset-and-daylength.md` | 8 | identical | `unchanged_in_dev` |
| `2-1.1.1.3-retention-parameter.md` | 9 | identical | `unchanged_in_dev` |

**Required fix on 1:1.2.5.** `albedo.f90` line 22 changed from `pl_mass(j)%rsd_tot%m` to `pl_mass(j)%abg_rsd_tot%m`. The soil cover index now uses **above-ground** residue only. Update the Fortran excerpt, the "plant mass plus residue mass" wording for eq. 1:1.2.16, and the link SHA.

**Nearby changes that do not move a cited line**

- `stmp_solt.f90` makes the same residue substitution for surface cover. The pilot cites line 104 only, but this affects the future 1:1.3.3 page.
- `pl_dormant.f90` adds `herb_perennial` dormancy and caps perennial LAI at `alai_min`. The cited line 29 is unchanged; this affects the 5 dormancy page.
- `basin_module.f90` changed elsewhere; the cited line is unchanged.

## 4. Missing topics and outdated SWAT 2012 assumptions

All files are under `src/` at `43ce5456`.

### Missing from the theory docs

| Capability | Evidence |
| --- | --- |
| Object connectivity, routing units, landscape units | `hyd_connect.f90`, `command.f90`, `ru_control.f90`, `lsu_read_elements.f90` |
| HRU-to-HRU run-on | `rls_routesurf.f90`, `rls_routesoil.f90`, `rls_routetile.f90`, `rls_routeaqu.f90` |
| Recall, export coefficients, delivery ratios | `recall_*.f90`, `exco_*.f90`, `dr_*.f90`, `constit_hyd_mult.f90` |
| Simplified (LTE) HRU | `hru_lte_control.f90` |
| Decision tables | `conditions.f90`, `actions.f90`; land-use change in `hru_fr_change.f90` |
| Water and manure allocation | `wallo_*.f90`, `mallo_control.f90` |
| Gridded groundwater, including solute and heat | `gwflow_*.f90` |
| Salinity and road salt | `salt_*.f90` |
| Selenium, boron and other constituents | `cs_*.f90`, `se_reactions_*.f90` |
| Floodplain exchange, channel erosion, stream temperature | `sd_channel_sediment3.f90`, `ch_rtmusk.f90`, `ch_temp.f90` |
| Carbon mixing and residue transfer | `cbn_surfrsd_decomp.f90`, `cbn_rsd_transfer.f90`, `mgt_biomix.f90` |
| Plant communities, partitioning, aeration and salinity stress | `pl_community.f90`, `pl_partition.f90`, `pl_waterup.f90` |
| Sub-daily erosion | `ero_ovrsed.f90` |
| Fixed-efficiency BMPs, structural practice actions | `smp_bmpfixed.f90`, `hru_urb_bmp.f90`, `actions.f90` |
| Burn, paddy puddling and irrigation | `pl_burnop.f90`, `mgt_newtillmix_wet.f90`, `wet_irrp.f90` |
| Calibration and soft calibration | `cal_*.f90`, `calsoft_*.f90`, `chg_par.f90` |

### Outdated assumptions on existing pages

| Topic | What `dev` does | Evidence |
| --- | --- | --- |
| Peak runoff rate | NRCS peak-rate factor by default; rational-type form only with `sed_det = 1` | `ero_pkq.f90:43-53` |
| Rainfall generation | skewed distribution only; no mixed exponential | `cli_pgen.f90:58-64` |
| Elevation bands | replaced by lapse rates per object | `cli_lapse.f90` |
| Aquifers | object balance; recharge delay commented out; deep loss is a fraction sent downstream | `aqu_1d_control.f90:93` |
| Channel routing | rating curve plus variable storage or Muskingum | `sd_rating_curve.f90`, `ch_rtmusk.f90` |
| Channel sediment | bank and bed erosion plus floodplain deposition; no Bagnold or physics-based methods; no geometry update | `sd_channel_sediment3.f90` |
| Transmission losses | channel only; bed-width line overrides the wetted-perimeter line | `ch_rtmusk.f90:196-197` |
| Reservoir release | decision tables replace `IRESCO` methods | `res_control.f90`, `res_hydro.f90` |
| Ponds and potholes | no such objects; HRU wetlands and paddies | `wetland_control.f90` |
| Reservoir sediment | relaxation toward equilibrium concentration | `res_sediment.f90` |
| USLE C factor | residue and biomass exponential factors | `ero_cfactor.f90` |
| Water uptake | `epco` compensation; no low-water reduction function | `pl_waterup.f90` |
| Runoff water quality | different algae and dissolved-oxygen expressions | `swr_subwq.f90` |
| Wet-surface evaporation | `evrsv` replaces the fixed 0.6 | `et_act.f90:139-145` |
| Auto irrigation and fertilization | decision tables | `actions.f90` |
| Street sweeping | reached only from the sub-daily urban routine | `hru_urbanhr.f90:130` |
| Not implemented at all | biomass override, continuous fertilizer, bank storage, dam reaeration, pesticide and pathogen surface lag, in-stream metals, sediment-bound pathogen routing, water-body pathogens | no routine found by call graph and search |

"Not implemented" is a negative finding. Re-search for each before deleting its page.

## 5. Suspected source defects

Found by reading code; **none was confirmed by running the model**. All 8 are logged in `MODEL_ISSUES.md` (items 1, 3, 4, 6 added at `43ce5456`; items 2, 5, 7, 8 already logged in `MODEL_ISSUES.md` and confirmed still present in `43ce5456`). On affected theory `.md` pages, describe what the code does with an explicit note that it is a **suspected bug in `43ce5456`, not intended model behavior**.

| # | Location | What the code does | Effect on docs |
| --- | --- | --- | --- |
| 1 | `ero_ysed.f90:65-70` | The first branch (`sno_mm > 0`) takes every snow-covered case, so `sno_mm > 100` is unreachable and `exp(-3 SNO/25.4)` runs only without snow, where it equals 1 | Snow-cover effect on sediment (4:1.3) never applies |
| 2 | `path_ls_runoff.f90:29` | `surq = Max(top-layer pool, 0.)` replaces the value computed on lines 26-28 with the whole pool | Pathogen runoff equation is overridden |
| 3 | `pl_tstr.f90:69-74` | A sine expression overwrites the exponential temperature stress and the cold-day zeroing; the test `rto > 0 .or. rto < 2` is always true | 5 temperature stress equations not in effect |
| 4 | `rsd_decomp.f90:114` | `decr = bsn_prm%decr_min` discards the C:N, C:P, temperature and water calculation | Surface residue decays at a constant rate with `cswat = 0` |
| 5 | `res_nutrient.f90:101-107` | Chlorophyll correlation is commented out; `chla` is water volume × 1e-6 | 8 phosphorus/chlorophyll page |
| 6 | `climate_control.f90:260-274` | `rfinc`, `tmpinc`, `radinc`, `huminc` are applied but never read or assigned elsewhere in `src/` | Monthly climate-change adjustments are inert |
| 7 | `smp_filter.f90:226` | Second-segment soluble P is assigned to `remove21`; `remove2` keeps the previous value | Filter-strip soluble P |
| 8 | `nut_psed.f90:56-60` | Manure P is counted twice; "active" fraction uses the stable pool and the reverse | Sediment-bound P partitioning |

Related behaviour already described by the pilot: `cli_slrgen.f90` overwrites the generated radiation with the monthly mean, which also affects 1:3.4.3.2.

## 6. Source-linking standards

### Code links

- Pin to the full SHA: `https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/<file>#L<a>-L<b>`.
- Link the narrowest range that shows the claim. Use inline links on the routine name.
- On a new source target, recheck each statement and range. Never search-and-replace SHAs.
- Follow the pilot page shape: current equation, code form where it differs, variable-origin table with input-page links, per-equation status table (`Direct` / `Modified` / `Not implemented`), then literature.
- Input links should target `io-docs/introduction-1/` pages. This branch's input docs may lag `origin/codex/docs-dev-review`; check link targets against whichever branch will receive the merge.

### Literature tiers

| Tier | Meaning | Requirement |
| --- | --- | --- |
| A. Primary checked | Original paper or report opened and the equation located | Cite with equation or page number |
| B. Secondary checked | A later source reproduces the equation | Say so |
| C. Inherited | Cited in SWAT 2009 theory but not opened | Do not present as verified |
| D. SWAT+ module paper | Describes a new module | Match equations to code; papers can describe another version |
| E. Code-only safeguard | Bounds, fallbacks, hard-coded constants | Tag as `Code-only safeguard`; attach no citation |

Candidate module papers to obtain (**from memory, not verified here**): Bieger et al. (2017) on SWAT+ structure; Arnold et al. (2018) on decision tables; Bailey et al. (2020) on gwflow. Confirm title, authors and DOI before citing any of them.

### Validation checklist (`tools/check_theory_docs.py`)

`tools/check_docs.py` is not on this branch. It is on `origin/codex/docs-dev-review`; extend or import it. Every count should be zero.

1. Each `blob/<sha>/src/` link uses the target SHA, the file exists and the range is within the file.
2. A symbol or excerpt recorded for each link still occurs inside the range (catches silent line shifts).
3. Each fenced Fortran excerpt matches the source at the cited range, ignoring whitespace and comments.
4. Every linked routine is reachable from `main`; links to uncalled routines are allowed only inside legacy notes.
5. Relative links, anchors and images resolve; input-page links point to existing pages.
6. `SUMMARY.md` and the files agree both ways, with no duplicates and no `untitled` slugs.
7. Equation numbers are unique where defined; retired numbers are not reused; every reference resolves.
8. Each equation has a status entry in the page's code-relationship table.
9. Each citation appears in `references.md` and has a literature tier; DOIs are well formed.
10. No removed SWAT 2012 file extensions or option names (for example `.mgt`, `.bsn` fields such as `IRESCO`) outside legacy notes.
11. Balanced `$$`, no raw HTML tables, no zero-width characters; frontmatter follows the `AGENTS.md` rules.
12. Matrix consistency: every non-retired `proposed_path` exists once the wave is complete and every retired page has a redirect.

The script cannot confirm that a linked line means what the page says, or how GitBook renders math. Both need human review.

## 7. Open items before authoring

1. Developer review of section 5.
2. Equation-level pass over the 233 `Keep & Verify` pages.
3. Literature checks; 96 rows have no in-text citation detected (pattern match, so some may be missed).
4. Decide whether `1-1.2.4-hourly-solar-radiation.md` stays standalone (the pilot kept it although eq. 1:1.2.9 is not implemented).
5. Reconcile with the Phase 0/Phase 2 equation-matching reports if they are recovered; they were not available for this audit.
