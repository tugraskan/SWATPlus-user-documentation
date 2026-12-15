# Carbonaceous Biological Oxygen Demand

Carbonaceous biological oxygen demand (CBOD) defines the amount of oxygen required to decompose organic matter transported in surface runoff. Following Thomann and Mueller (1987), SWAT calculates surface runoff CBOD concentration from organic carbon loading as:

$$cbod_{\text{surq}} = \frac{2.7\,orgC_{\text{surq}}}{Q_{\text{surf}}\,area_{hru}} \qquad \text{4:5.2.1}$$

where $cbod_{\text{surq}}$ is the CBOD concentration in surface runoff ($\text{mg CBOD/L}$), $orgC_{\text{surq}}$ is the organic carbon mass in surface runoff ($\text{kg orgC}$), $Q_{\text{surf}}$ is daily surface runoff ($\text{mm H}_{2}\text{O}$), and $area_{hru}$ is the HRU area ($\text{km}^{2}$).

Under static soil carbon mode, organic carbon exported in surface runoff is computed from layer-1 percent organic carbon, daily sediment yield, and the sediment enrichment ratio:

$$orgC_{\text{surq}} = 1000\,\frac{orgC_{\text{surf}}}{100}\,sed\,\varepsilon_{\text{C:sed}} \qquad \text{4:5.2.2}$$

where $orgC_{\text{surf}}$ is the percent organic carbon in layer 1 ($\text{\%}$), $sed$ is daily sediment yield (metric tons), and $\varepsilon_{\text{C:sed}}$ is the carbon enrichment ratio (dimensionless; see [Enrichment Ratio](enrichment-ratio.md)). Under coupled CENTURY/SWAT-C cycling, $orgC_{\text{surq}}$ is taken directly from the sediment-eroded organic carbon flux computed per hectare multiplied by HRU area ($\text{kg orgC}$).

### Source Code Implementation

**Classification: Modified implementation (coupled `cswat == 2` organic C option; `qdr` flow basis and `/ 10000.` scaling discrepancy in `cbodu`).**

Inside [`swr_subwq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_subwq.f90#L77-L91), SWAT+ evaluates Equation 4:5.2.2 using static layer-1 percent carbon `soil1(j)%cbn(1)` (or `hsc_d(j)%sed_c * hru(j)%area_ha` when `bsn_cc%cswat == 2`), then computes `cbodu(j)` using total HRU water yield `qdr(j)`:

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

- Line 91 divides `2.7 * org_c / (qdr(j) * hru(j)%km)` by an extra `10000.`, reducing `cbodu(j)` by $10^{4}\times$ (`1 kg / (1 mm * 1 km^2)` is already `1 mg/L`).
- Line 91 normalizes by total daily water yield `qdr(j)` instead of surface runoff `surfq(j)`.
- During hydrograph conversion (`hru_hyds`), `ob(icmd)%hd(3)%cbod` multiplies `cbodu(j)` by `cnv_ppm = 1. / (1000. * flo)` rather than `flo / 1000.`.

Table: SWAT+ input variables that pertain to CBOD in surface runoff.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $orgC_{\text{surf}}$ (%) | `soil1(j)%cbn(1)` | [carbon](../../../../introduction-1/soils/soils.sol/carbon.md) in `soils.sol` (`cswat /= 2`) |
| Sediment organic C (`kg C/ha`) | `hsc_d(j)%sed_c` | Coupled CENTURY/SWAT-C export (`cswat == 2`); see [Organic N in Surface Runoff](../../nutrient-transport/organic-n-in-surface-runoff/README.md) |
| $\varepsilon_{\text{C:sed}}$ | `enratio` | [Enrichment Ratio](enrichment-ratio.md) |
| $area_{hru}$ ($\text{km}^{2}$), $Q$ (mm) | `hru(j)%km`, `qdr(j)` | HRU area in $\text{km}^{2}$ and total daily water yield |
| $cbod_{\text{surq}}$ ($\text{mg/L}$) | `cbodu(j)` | Calculated daily in `swr_subwq` |

### Related literature

Thomann and Mueller (1987) provide the organic-carbon-to-CBOD stoichiometry in Equation 4:5.2.1, and Neitsch et al. (2011) document Equations 4:5.2.1 and 4:5.2.2 in SWAT 2009.

### Changes from SWAT 2009

SWAT+ adds a coupled carbon branch (`hsc_d(j)%sed_c * hru(j)%area_ha` when `bsn_cc%cswat == 2`), uses total water yield `qdr(j)` rather than `surfq(j)` in `cbodu(j)`, divides `cbodu(j)` by an additional `10000.`, and scales `hd(3)%cbod` by `cnv_ppm` in `hru_hyds`.
