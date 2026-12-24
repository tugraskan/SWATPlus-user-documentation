# USLE

For comparative purposes, SWAT+ computes daily soil loss using the Universal Soil Loss Equation (USLE) (Williams, 1995; Wischmeier and Smith, 1978). **These values are not routed or used by the model; they are calculated for comparison only.**

$$sed = 1.292\,EI_{USLE}\,K_{USLE}\,C_{USLE}\,P_{USLE}\,LS_{USLE}\,CFRG \qquad \text{4:1.2.1}$$

where:
* $sed$ is the USLE soil loss on a given day (metric tons/ha),
* $EI_{USLE}$ is the rainfall erosion index ($0.017\text{ m metric ton cm/(m}^{2}\text{ hr)}$),
* $K_{USLE}$ is the USLE soil erodibility factor ($0.013\text{ metric ton m}^{2}\text{ hr/(m}^{3}\text{ metric ton cm)}$),
* $C_{USLE}$ is the USLE cover and management factor (dimensionless),
* $P_{USLE}$ is the USLE support practice factor (dimensionless),
* $LS_{USLE}$ is the USLE topographic factor (dimensionless),
* $CFRG$ is the coarse fragment factor (dimensionless).

Factors other than $EI_{USLE}$ are documented under [MUSLE](../../sediment/musle/README.md); calculation of $EI_{USLE}$ is described in [Rainfall Erodibility Index](rainfall-erodibility-index.md).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Daily USLE diagnostic soil loss | 4:1.2.1 | Direct (diagnostic only). Evaluates `1.292 * usle_ei * cklsp(j) / 11.8` in `ero_ysed` whenever `surfq(j) > 1.e-6` and `qp_cms > 1.e-6`. |

SWAT+ evaluates Equation 4:1.2.1 at the end of daily sediment calculation whenever surface runoff and peak runoff occur (`surfq(j) > 1.e-6` and `qp_cms > 1.e-6`). Because `cklsp(j)` already embeds the factor `11.8` inside `hru(j)%lumv%usle_mult`, the code divides `cklsp(j)` by `11.8` before multiplying by `1.292 * usle_ei`.

[`ero_ysed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_ysed.f90#L80-L81)

```fortran
      !! compute erosion with usle (written to output for comparison)
      usle = 1.292 * usle_ei * cklsp(j) / 11.8
```

Notice that `ero_ysed` is called only when `surfq(j) > 1.e-6` and `qp_cms > 1.e-6` ([`surface.f90#L76-L79`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L76-L79)), so days with rainfall but zero runoff do not trigger Equation 4:1.2.1 (even though `usle_ei` is zero anyway when `qday <= 1.e-6` or `qp_cms <= 1.e-6`).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $sed$ (metric tons/ha) | `usle` | Diagnostic local variable in `ero_ysed` |
| $EI_{USLE}$ | `usle_ei` | Computed daily in `ero_eiusle`; see [Rainfall Erodibility Index](rainfall-erodibility-index.md) |
| $K_{USLE}$ | `soil(j)%ly(1)%usle_k` | Folded into `cklsp(j) / 11.8` via `usle_mult`; see [Soil Erodibility Factor](../musle/soil-erodibility-factor.md) |
| $C_{USLE}$ | `usle_cfac(j)` | Folded into `cklsp(j)`; see [Cover and Management Factor](../musle/cover-and-management-factor.md) |
| $P_{USLE}$ | `hru(j)%lumv%usle_p` | Folded into `cklsp(j) / 11.8` via `usle_mult`; see [Support Practice Factor](../musle/support-practice-factor.md) |
| $LS_{USLE}$ | `hru(j)%lumv%usle_ls` | Folded into `cklsp(j) / 11.8` via `usle_mult`; see [Topographic Factor](../musle/topographic-factor.md) |
| $CFRG$ | `Exp(-.053 * soil(j)%phys(1)%rock)` | Folded into `cklsp(j) / 11.8` via `usle_mult`; see [Coarse Fragment Factor](../musle/coarse-fragment-factor.md) |

### Changes from SWAT 2009

Equation 4:1.2.1 is unchanged; the code divides `cklsp(j)` by `11.8` to cancel the `11.8` factor folded into `hru(j)%lumv%usle_mult` in SWAT+.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:1.2, Eq. 4:1.2.1. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
* Williams, J. R. (1995). The EPIC model. In V. P. Singh (Ed.), *Computer Models of Watershed Hydrology* (pp. 909–1000). Water Resources Publications.
* Wischmeier, W. H., and D. D. Smith. (1978). *Predicting Rainfall Erosion Losses: A Guide to Conservation Planning*. Agriculture Handbook No. 537, USDA Science and Education Administration.
