# Maturity

Plant physiological maturity is defined by an accumulated heat unit fraction reaching $1.00$ ($fr_{\text{PHU}} \ge 1.00$). Once maturity is reached, potential biomass assimilation stops until the plant is harvested, grazed, killed, or enters dormancy.

In SWAT 2009 documentation, mature crops were described as ceasing all transpiration and nutrient uptake; in SWAT+ source execution, reaching $fr_{\text{PHU}} > 1.0$ halts daily biomass assimilation, annual leaf senescence, and nutrient uptake triggered during biomass growth, whereas root water uptake, root partitioning updates, leaf area updates (prior to senescence initiation), seed growth, and organ partitioning continue as long as the plant remains active and non-dormant.

### Source Code Implementation

**Classification: Modified implementation (`pl_biomass_gro` `phuacc <= 1.` gate only halts biomass/nutrient uptake).**

Inside [`pl_biomass_gro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_biomass_gro.f90#L39), SWAT+ checks the physiological maturity gate `phuacc <= 1.` before calculating radiation-use efficiency, potential daily biomass, nitrogen and phosphorus uptake (`pl_nup`/`pl_pup`), and growth stresses:

```fortran
        if (pcom(j)%plcur(ipl)%phuacc <= 1.) then
```

Because `pl_community` calls `pl_waterup` whenever `gro == "y"` and `pl_grow` calls `pl_root_gro`, `pl_leaf_gro`, `pl_leaf_senes`, `pl_seed_gro`, and `pl_partition` outside `pl_biomass_gro`, transpiration continues after `phuacc > 1.` whenever green leaf area index remains positive (`lai > 0`).

Table 5:2-1: SWAT+ input variables that pertain to optimal plant growth.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $k_l$ | `pldb(idp)%ext_coef` | [ext\_co](../../../../introduction-1/databases/plants.plt/ext_co.md) in `plants.plt` |
| $RUE_{\text{amb}}$ | `pldb(idp)%bio_e` | Baseline RUE in [plants.plt](../../../../introduction-1/databases/plants.plt/README.md) |
| $CO_{2,\text{hi}}$ (ppmv), $RUE_{\text{hi}}$ | `pldb(idp)%co2hi`, `pldb(idp)%bioehi` | [co2\_hi](../../../../introduction-1/databases/plants.plt/co2_hi.md), [bm\_e\_hi](../../../../introduction-1/databases/plants.plt/bm_e_hi.md) in `plants.plt` |
| $yr_{\text{fulldev}}$ (yr), $bio_{\text{fulldev}}$ (t/ha) | `pldb(idp)%mat_yrs`, `pldb(idp)%bmx_peren` | [yrs\_mat](../../../../introduction-1/databases/plants.plt/yrs_mat.md), [bm\_tree\_max](../../../../introduction-1/databases/plants.plt/bm_tree_max.md) in `plants.plt` |
| $\Delta rue_{\text{dcl}}$ | `pldb(idp)%wavp` | [ru\_vpd](../../../../introduction-1/databases/plants.plt/ru_vpd.md) in `plants.plt` |
| $fr_{\text{PHU},1}$, $fr_{\text{LAI},1}$, $fr_{\text{PHU},2}$, $fr_{\text{LAI},2}$ | `frgrw1`, `laimx1`, `frgrw2`, `laimx2` | [frac\_la1](../../../../introduction-1/databases/plants.plt/frac_la1.md), [frac\_lai2](../../../../introduction-1/databases/plants.plt/frac_lai2.md), [plants.plt](../../../../introduction-1/databases/plants.plt/README.md) |
| $h_{c,\text{mx}}$ (m), $LAI_{\text{mx}}$, $fr_{\text{PHU,sen}}$ | `pldb(idp)%chtmx`, `%blai`, `%dlai` | Canopy geometry and senescence threshold in [plants.plt](../../../../introduction-1/databases/plants.plt/README.md) |
| $z_{\text{root,mx}}$ (mm) | `soil(j)%zmx`, `pldb(idp)%rdmx` | [dp\_tot](../../../../introduction-1/soils/soils.sol/dp_tot.md) in `soils.sol` and [plants.plt](../../../../introduction-1/databases/plants.plt/README.md) |

### Related literature

Maturity threshold rules follow Neitsch et al. (2011).

### Changes from SWAT 2009

SWAT+ checks `phuacc <= 1.` inside `pl_biomass_gro` (stopping daily biomass assimilation and `pl_nup`/`pl_pup` nutrient uptake), whereas `pl_waterup` in `pl_community` continues root water uptake until `lai` drops to zero or the crop is harvested/killed.
