# Nutrient Uptake by Plants

SWAT+ simulates daily plant demand and soil uptake for nitrogen and phosphorus across each actively growing species in an HRU plant community. Daily optimal nutrient demands are evaluated first based on accumulated biomass and current phenological stage, and actual root-zone uptake is then extracted from soil nitrate and labile phosphorus pools alongside atmospheric nitrogen fixation for legumes.

Subchapters detail [Nitrogen Uptake](nitrogen-uptake/README.md), [Nitrogen Fixation](nitrogen-uptake/nitrogen-fixation.md), and [Phosphorus Uptake](phosphorus-uptake.md).

### Source Code Implementation

**Classification: Direct two-stage dispatch (`pl_nut_demand` and `pl_biomass_gro`).**

During `pl_grow`, `pl_nut_demand` runs first to compute community optimal N and P demands (`uno3d_tot` and `uapd_tot`) via [`pl_nut_demand.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_nut_demand.f90#L73-L76):

```fortran
        call pl_nupd
        call pl_pupd
        uno3d_tot = uno3d_tot + uno3d(ipl)
        uapd_tot = uapd_tot + uapd(ipl)
```

Later in `pl_biomass_gro`, SWAT+ applies the daily growth-rate demand cap ($4 \times$ maturity concentration times potential daily biomass `bioday`, preventing post-harvest demand spikes) before calling `pl_nup` and `pl_pup` in [`pl_biomass_gro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_biomass_gro.f90#L83-L90):

```fortran
          uno3d(ipl) = Min(4. * pldb(idp)%pltnfr3 * bioday, uno3d(ipl))
          if (uapd(ipl) > 10.) then
            uapd(ipl) = Min(4. * pldb(idp)%pltpfr3 * bioday, uapd(ipl))
          end if
          ! uno3d(ipl) = uno3d(ipl) * rto_no3
          ! uapd(ipl) = uapd(ipl) * rto_solp
          call pl_nup
          call pl_pup
```

Notice in `pl_biomass_gro` that community supply ratios `rto_no3` and `rto_solp` remain commented out (`#L87-L88`), and `uapd(ipl)` receives its $4\,fr_{\text{P,3}}\,\Delta bio$ ceiling only when luxury demand exceeds `10. kg P/ha` (`#L84`).

Table: SWAT+ variables and routines coordinating HRU plant N and P uptake.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Plant N demand & uptake ($\text{kg N/ha}$) | `uno3d(ipl)`, `nplnt(j)` | Computed in `pl_nupd` / `pl_nup`; see [Nitrogen Uptake](nitrogen-uptake/README.md) |
| Plant P demand & uptake ($\text{kg P/ha}$) | `uapd(ipl)`, `pplnt(j)` | Computed in `pl_pupd` / `pl_pup`; see [Phosphorus Uptake](phosphorus-uptake.md) |
| Maturity N & P fractions | `pldb(idp)%pltnfr3`, `%pltpfr3` | [frac\_n\_mat](../../../../introduction-1/databases/plants.plt/frac_n_mat.md), [frac\_p\_mat](../../../../introduction-1/databases/plants.plt/frac_p_mat.md) in `plants.plt` |

### Related literature

Optimal nutrient demand and depth-weighted uptake follow Neitsch et al. (2011).

### Changes from SWAT 2009

SWAT+ evaluates optimal N and P demand (`pl_nupd`, `pl_pupd`) prior to individual plant growth loops in `pl_nut_demand`, gates the $4\,fr_{\text{P,3}}\,\Delta bio$ P cap on `uapd > 10.`, and comments out multi-plant proportional allocation (`rto_no3`, `rto_solp`) inside `pl_biomass_gro`.
