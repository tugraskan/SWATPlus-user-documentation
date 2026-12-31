# Soluble Phosphorus Movement

The primary mechanism of phosphorus movement in the soil is by diffusion. Diffusion is the migration of ions over small distances (1–2 mm) in the soil solution in response to a concentration gradient. Due to the low mobility of solution phosphorus, surface runoff will only partially interact with the solution phosphorus stored in the top 10 mm of soil. Smaller amounts also move down through the soil with percolating water and leave through tile drains.

### Soluble Phosphorus in Surface Runoff

The amount of solution phosphorus transported in surface runoff is:

$$P_{\text{surf}} = \frac{P_{\text{solution},1}\,Q_{\text{surf}}}{\rho_{b,1}\,depth_{1}\,k_{d,\text{surf}} + 1} \qquad \text{4:2.3.1}$$

where:

* $P_{\text{surf}}$ is the amount of soluble phosphorus lost in surface runoff (kg P/ha),
* $P_{\text{solution},1}$ is the amount of phosphorus in solution in the top 10 mm (kg P/ha),
* $Q_{\text{surf}}$ is the amount of surface runoff on a given day (mm H2O),
* $\rho_{b,1}$ is the bulk density of the top 10 mm ($\text{Mg/m}^{3}$),
* $depth_{1}$ is the depth of the surface layer (10 mm), and
* $k_{d,\text{surf}}$ is the phosphorus soil partitioning coefficient ($\text{m}^{3}\text{/Mg}$).

The phosphorus soil partitioning coefficient is the ratio of the soluble phosphorus concentration in the surface 10 mm of soil to the concentration of soluble phosphorus in surface runoff.

### Soluble Phosphorus in Percolation and Tile Flow

The amount of solution phosphorus that leaves a soil layer with percolating water is:

$$P_{\text{perc},ly} = 0.001\,P_{\text{solution},ly}\left[1 - \exp\!\left(\frac{-w_{\text{perc},ly}}{0.01\,SW_{ly} + 0.1\,\rho_{b,ly}\,k_{p,\text{perc}}}\right)\right] \qquad \text{4:2.3.2}$$

where:

* $P_{\text{perc},ly}$ is the soluble phosphorus moving out of layer $ly$ with percolation (kg P/ha),
* $P_{\text{solution},ly}$ is the amount of phosphorus in solution in layer $ly$ (kg P/ha),
* $w_{\text{perc},ly}$ is the percolation out of layer $ly$ (mm H2O),
* $SW_{ly}$ is the water stored in layer $ly$ above wilting point (mm H2O),
* $\rho_{b,ly}$ is the bulk density of layer $ly$ ($\text{Mg/m}^{3}$), and
* $k_{p,\text{perc}}$ is the phosphorus percolation coefficient ($10\text{ m}^{3}\text{/Mg}$).

At most 0.1 percent of the solution phosphorus in a layer can percolate in one day. It is added to the next layer, or leaves the soil profile from the bottom layer.

In the layer that contains the tile drain, the same equation is used a second time with tile flow in place of percolation. It is applied to the solution phosphorus that remains after percolation.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Soluble phosphorus in surface runoff | 4:2.3.1 | Modified from SWAT 2009. One is added to the denominator. |
| Soluble phosphorus in percolation and tile flow | 4:2.3.2 | New in SWAT+; see known implementation issues below. |

SWAT+ calculates these losses once a day. The loss in surface runoff comes first and cannot exceed the solution phosphorus in the top layer:

[`nut_solp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_solp.f90#L66-L72)

```fortran
      xx = soil(j)%phys(1)%bd * soil(j)%phys(1)%d * hru(j)%nut%phoskd
      surqsolp(j) = soil1(j)%mp(1)%lab  * surfq(j) / (xx + 1.)   !dont merge
      !!units ==> surqsolp = [kg/ha * mm] / [t/m^3 * mm * m^3/t] = kg/ha
      surqsolp(j) = Min(surqsolp(j), soil1(j)%mp(1)%lab)
      surqsolp(j) = Max(surqsolp(j), 0.)
      hls_d(j)%surqsolp = surqsolp(j)
      soil1(j)%mp(1)%lab = soil1(j)%mp(1)%lab - surqsolp(j)
```

Percolation is then calculated for each layer, from the top down:

[`nut_solp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_solp.f90#L78-L91)

```fortran
         vap = -soil(j)%ly(ly)%prk / (.01 * soil(j)%phys(ly)%st + .1 * hru(j)%nut%pperco *  soil(j)%phys(ly)%bd)
         if (soil1(j)%mp(ly)%lab < 1.e-10) then
           soil1(j)%mp(ly)%lab = 0.0  ! to prevent gfortran runtime error.
         endif
         plch = .001 * soil1(j)%mp(ly)%lab * (1. - exp_w(vap))
         plch = Min(plch, soil1(j)%mp(ly)%lab)
         soil1(j)%mp(ly)%lab = soil1(j)%mp(ly)%lab - plch
         if (ly == soil(j)%nly) then
           !! leach p from bottom layer
           hls_d(j)%lchlabp = plch
         else
           !! perc p to next layer
           soil1(j)%mp(ly+1)%lab = soil1(j)%mp(ly+1)%lab + plch
         endif
```

Tile flow follows in the layer that contains the drain:

[`nut_solp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_solp.f90#L93-L98)

```fortran
         if (ly == hru(j)%lumv%ldrain) then
           vap = -qtile / (.01 * soil(j)%phys(ly)%st + .1 * hru(j)%nut%pperco *  soil(j)%phys(ly)%bd)
           plch = .001 * soil1(j)%mp(ly)%lab * (1. - exp_w(vap))
           plch = Min(plch, soil1(j)%mp(ly)%lab)
           soil1(j)%mp(ly)%lab = soil1(j)%mp(ly)%lab - plch
           hls_d(j)%tilelabp = plch
```

Phosphorus leaving the bottom layer is reported as [lchlabp](../../../swat+-output-files/losses/lchlabp.md). It reaches groundwater only when the gridded groundwater model is used with solutes. The standard aquifer uses the fixed concentration [sol\_p](../../../introduction-1/aquifers/aquifer.aqu/sol_p.md) in `aquifer.aqu` instead. SWAT+ does not calculate soluble phosphorus in lateral flow.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $P_{\text{surf}}$ | `surqsolp(j)` | Calculated from the equation above |
| $P_{\text{solution},1}$, $P_{\text{solution},ly}$ | `soil1(j)%mp(ly)%lab` | Tracked daily; see [Phosphorus](../../section-3-nutrients-pesticides/phosphorus/README.md) |
| $Q_{\text{surf}}$ | `surfq(j)` | Calculated daily; see [Surface Runoff](../../section-2-hydrology/chapter-2-1-surface-runoff/README.md) |
| $\rho_{b,1}$, $\rho_{b,ly}$ | `soil(j)%phys(ly)%bd` | Input: [bd](../../../introduction-1/soils/soils.sol/bd.md) in `soils.sol` |
| $depth_{1}$ | `soil(j)%phys(1)%d` | [10 mm](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soils_init.f90#L81) |
| $k_{d,\text{surf}}$ | `hru(j)%nut%phoskd` | Input: [p\_soil](../../../introduction-1/basin-1/parameters.bsn/p_soil.md) in `parameters.bsn`; a value of zero is [replaced with 175](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/basin_prm_default.f90#L21) |
| $P_{\text{perc},ly}$ | `plch` | Calculated from the equation above |
| $w_{\text{perc},ly}$ | `soil(j)%ly(ly)%prk`, or `qtile` for tile flow | Calculated daily; see [Soil Water](../../section-2-hydrology/chapter-2-3-soil-water/README.md) and [Tile Drainage](../../section-2-hydrology/chapter-2-3-soil-water/2-3.6-tile-drainage.md) |
| $SW_{ly}$ | `soil(j)%phys(ly)%st` | Tracked daily; see [Soil Water](../../section-2-hydrology/chapter-2-3-soil-water/README.md) |
| $k_{p,\text{perc}}$ | `hru(j)%nut%pperco` | Input: [p\_perc](../../../introduction-1/basin-1/parameters.bsn/p_perc.md) in `parameters.bsn`; a value of zero is [replaced with 10](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/basin_prm_default.f90#L19) |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (6)</summary>

* **Phosphorus in run-on from upslope land is lost:** the code [adds run-on phosphorus](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_solp.f90#L63) to the top layer, but the value is always zero in an HRU without surface storage, because [run-on routing](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/rls_routesurf.f90#L55-L67) passes on only water and sediment. In an HRU with a wetland, pond, or paddy, the same run-on is added to both the [water body](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L277-L278) and the soil (from source reading).
* **Soluble phosphorus released from a wetland, pond, or paddy leaves as sediment phosphorus:** the release is [split equally](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L267-L268) between the two mineral forms attached to sediment, so channels receive it as sediment phosphorus (from source reading).
* **Tile phosphorus is routed with surface runoff:** it is [added to the surface runoff load](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L72), and the tile flow load carries none. The total is correct, but the phosphorus goes to the wrong place when surface runoff and tile flow are routed separately (from source reading).
* **Calibrating the basin-wide coefficients has no effect:** each HRU [copies](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hrudb_init.f90#L30-L31) `phoskd` and `pperco` at startup, before calibration changes the [basin values](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L412-L418). The HRU versions, [`pperco_h` and `phoskd_h`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L356-L361), do work (from source reading).
* **A tile drain in the septic biozone layer carries no phosphorus:** the [biozone layer is skipped](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_solp.f90#L77). For a working septic system, percolation from this layer is calculated [separately](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L291-L293), but tile flow is not. For a failing system, neither is calculated (from source reading).
* **Phosphorus never moves from groundwater into the soil:** the gridded groundwater model has a step that [adds it](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_solp.f90#L51-L56), but the [amount transferred](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_soil.f90#L110-L115) is always zero (from source reading).

</details>

### Changes from SWAT 2009

* Phosphorus can percolate through every soil layer and leave in tile flow. In SWAT 2009, it moves only from the top 10 mm into the first soil layer.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:2.3, Eq. 4:2.3.1, pp. 272–273. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=297)
