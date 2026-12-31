# Carbonaceous Biological Oxygen Demand

Carbonaceous biological oxygen demand (CBOD) defines the amount of oxygen required to decompose organic matter transported in surface runoff. Following Thomann and Mueller (1987), SWAT calculates surface runoff CBOD concentration from organic carbon loading as:

$$cbod_{\text{surq}} = \frac{2.7\,orgC_{\text{surq}}}{Q_{\text{surf}}\,area_{hru}} \qquad \text{4:5.2.1}$$

where:

* $cbod_{\text{surq}}$ is the CBOD concentration in surface runoff ($\text{mg CBOD/L}$),
* $orgC_{\text{surq}}$ is the organic carbon mass in surface runoff ($\text{kg orgC}$),
* $Q_{\text{surf}}$ is daily surface runoff ($\text{mm H}_{2}\text{O}$), and
* $area_{hru}$ is the HRU area (square kilometers).

Under static soil carbon mode, organic carbon exported in surface runoff is computed from layer-1 percent organic carbon, daily sediment yield, and the sediment enrichment ratio:

$$orgC_{\text{surq}} = 1000\,\frac{orgC_{\text{surf}}}{100}\,sed\,\varepsilon_{\text{C:sed}} \qquad \text{4:5.2.2}$$

where:

* $orgC_{\text{surq}}$ is the organic carbon mass in surface runoff ($\text{kg orgC}$),
* $orgC_{\text{surf}}$ is the percent organic carbon in the top 10 mm of soil (percent),
* $sed$ is daily sediment yield (metric tons), and
* $\varepsilon_{\text{C:sed}}$ is the carbon enrichment ratio (dimensionless; see [Enrichment Ratio](enrichment-ratio.md)).

Under coupled CENTURY/SWAT-C cycling, $orgC_{\text{surq}}$ is taken directly from the sediment-eroded organic carbon flux computed per hectare multiplied by HRU area ($\text{kg orgC}$).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Surface runoff CBOD concentration | 4:5.2.1 | Modified (`swr_subwq`, `hru_hyds`). Uses total water yield `qdr(j)` instead of `surfq(j)`, divides by an extra `10000.`, and scales by `cnv_ppm = 1 / (1000 * flo)` in `hru_hyds`. |
| Surface runoff organic carbon mass | 4:5.2.2 | Dual-mode (`swr_subwq`). Evaluates 4:5.2.2 from `soil1(j)%cbn(1)` when `cswat /= 2`, or uses `hsc_d(j)%sed_c * hru(j)%area_ha` when `cswat == 2`. |

Inside [`swr_subwq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_subwq.f90#L77-L91), which runs daily from [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L662) whenever `qdr(j) > 1.e-4` mm ([`swr_subwq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_subwq.f90#L72), zeroed otherwise at [`swr_subwq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_subwq.f90#L106-L108)), SWAT+ evaluates Equation 4:5.2.2 using static layer-1 percent carbon `soil1(j)%cbn(1)` (floored at `0.001`% in [`soil_nutcarb_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soil_nutcarb_init.f90#L47)) or `hsc_d(j)%sed_c * hru(j)%area_ha` when `bsn_cc%cswat == 2` (`hsc_d(j)%sed_c` in `kg C/ha`, [`carbon_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/carbon_module.f90#L245), written at [`nut_orgnc2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_orgnc2.f90#L153)), then computes `cbodu(j)` using total HRU water yield `qdr(j)`:

[`swr_subwq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_subwq.f90#L77-L91)

```fortran
          org_c = 0.
          org_c = (soil1(j)%cbn(1) / 100.) * enratio * sedyld(j) * 1000.

          !!add by zhang
          !!========================
          if (bsn_cc%cswat == 2 ) then
            org_c = hsc_d(j)%sed_c * hru(j)%area_ha
          end if
          !!add by zhang
          !!========================


          !! calculate carbonaceous biological oxygen demand (ppm or mg/L)
          !! other equations - BOD5 = 2.9 * TOC; CBOD5 = 23.7 + 1.68 * TOC; BOD = 1.813(TOC)**0.4244
          cbodu(j) = 2.7 * org_c / (qdr(j) * hru(j)%km) / 10000.  !JAEHAK 2016
```

By source reading, three code differences affect Equation 4:5.2.1:

* Line 91 divides `2.7 * org_c / (qdr(j) * hru(j)%km)` by an extra `10000.`, reducing `cbodu(j)` by $10^{4}\times$ (`1 kg / (1 mm * 1 km^2)` is already `1 mg/L`).
* Line 91 normalizes by total daily water yield `qdr(j)` instead of surface runoff `surfq(j)`.
* During hydrograph conversion in [`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L76-L81), `ob(icmd)%hd(3)%cbod` multiplies `cbodu(j)` by `cnv_ppm = 1. / (1000. * ob(icmd)%hd(3)%flo)` rather than `flo / 1000.`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $cbod_{\text{surq}}$ | `cbodu(j)` | Calculated daily in `swr_subwq` ($\text{mg/L}$; divided by extra `10000.`) and exported via `hru_hyds` |
| $orgC_{\text{surq}}$ | `org_c` (`hsc_d(j)%sed_c * hru(j)%area_ha` if `cswat == 2`) | Computed in `swr_subwq` ($\text{kg orgC}$; see [Organic N in Surface Runoff](../../nutrient-transport/organic-n-in-surface-runoff/README.md) for `cswat == 2`) |
| $Q_{\text{surf}}$ | `qdr(j)` | Total daily HRU water yield (`mm`; `swr_subwq` substitutes `qdr` for `surfq`) |
| $area_{hru}$ | `hru(j)%km` | HRU area in $\text{km}^{2}$ (`ob(iob)%area_ha / 100.`, [`hrudb_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hrudb_init.f90#L26)) |
| $orgC_{\text{surf}}$ | `soil1(j)%cbn(1)` | Input: [carbon](../../../../introduction-1/soils/soils.sol/carbon.md) in `soils.sol` (percent; floored at `0.001`%; used when `cswat /= 2`) |
| $sed$ | `sedyld(j)` | Daily HRU sediment yield (metric tons); see [Chapter 4:1](../../sediment/README.md) |
| $\varepsilon_{\text{C:sed}}$ | `enratio` | [Enrichment Ratio](enrichment-ratio.md) (used when `cswat /= 2`) |

### Changes from SWAT 2009

* SWAT+ adds a coupled CENTURY/SWAT-C carbon option (`hsc_d(j)%sed_c * hru(j)%area_ha` when `bsn_cc%cswat == 2`) alongside the SWAT 2009 static soil carbon calculation (Equation 4:5.2.2).
* In `swr_subwq`, SWAT+ computes `cbodu(j)` only when daily water yield `qdr(j)` exceeds $10^{-4}\,\text{mm}$ (setting `cbodu(j)` to zero otherwise), normalizes by total water yield `qdr(j)` rather than surface runoff `surfq(j)`, and applies an additional divisor; that divisor and the `hru_hyds` `cnv_ppm` conversion issues are detailed under Source Code Implementation above.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:5.2, Eqs. 4:5.2.1–4:5.2.2, pp. 299–300. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=324)
* Thomann, R. V., and J. A. Mueller. (1987). *Principles of surface water quality modeling and control*. Harper & Row Publishers, New York.
