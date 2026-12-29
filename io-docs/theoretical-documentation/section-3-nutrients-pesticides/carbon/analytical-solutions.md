# Analytical Solutions

SWAT+ does not run the one-pool model described on this page. The solutions are kept from the SWAT 2009 documentation to explain how saturating soil carbon behaves.

Under the one-pool C-FARM soil organic carbon formulation of Kemanian and Stöckle (2010), if soil clay content, annual residue carbon input, environmental modifiers, and tillage factors are assumed constant, setting the exponents modulating humification and turnover to unity ($\alpha = \beta = 1$) reduces the single-layer organic carbon balance in [Sub-model Description](sub-model-description.md) to an ordinary differential equation with a closed-form solution. Assuming an annual time step in which all added residues decompose within the year ($k_{R} = k_{M} = 1$) and grouping all carbon inputs as residue carbon $R_{C}$, the simplified balance equation is:

$$\frac{dS_{C}}{dt} = h_{x} R_{C} - \frac{h_{x} R_{C}}{S_{x}} S_{C} - \frac{k}{S_{x}} S_{C}^{2} \qquad \text{3:5.3.1}$$

where:

* $S_{C}$ is the soil organic carbon mass ($\text{Mg C}\,\text{ha}^{-1}$),
* $t$ is time ($\text{yr}$),
* $h_{x}$ is the maximum residue humification efficiency ($\text{kg}\,\text{kg}^{-1}$),
* $R_{C}$ is the annual residue carbon input rate ($\text{Mg C}\,\text{ha}^{-1}\,\text{yr}^{-1}$),
* $S_{x}$ is the saturation soil organic carbon capacity of the layer ($\text{Mg C}\,\text{ha}^{-1}$, denoted $S_{\text{CC}}$ in Figure 3:5-1), and
* $k$ is the apparent SOM turnover rate constant incorporating environmental and tillage modifiers ($\text{yr}^{-1}$).

Integrating Equation 3:5.3.1 analytically yields the transient trajectory of $S_{C}(t)$:

$$S_{C}(t) = \frac{h_{x} R_{C}}{2k}\left[\left(\frac{\phi e^{\gamma t / S_{x}} - 1}{\phi e^{\gamma t / S_{x}} + 1}\right)\sqrt{1 + \frac{4k S_{x}}{h_{x} R_{C}}} - 1\right] \qquad \text{3:5.3.2}$$

where:

* $S_{C}(t)$ is the soil organic carbon mass at time $t$ ($\text{Mg C}\,\text{ha}^{-1}$),
* $\gamma$ is the characteristic exponential rate parameter ($\text{Mg C}\,\text{ha}^{-1}\,\text{yr}^{-1}$),
* $\phi$ is a dimensionless integration constant determined by initial carbon storage, and
* $h_{x}$, $R_{C}$, $k$, $S_{x}$, and $t$ are as defined above.

The auxiliary constants $\gamma$ and $\phi$ are defined as:

$$\gamma = h_{x} R_{C} \sqrt{1 + \frac{4k S_{x}}{h_{x} R_{C}}}$$

where:

* $\gamma$ is the characteristic exponential rate parameter ($\text{Mg C}\,\text{ha}^{-1}\,\text{yr}^{-1}$), and
* $h_{x}$, $R_{C}$, $k$, and $S_{x}$ are as defined above.

$$\phi = -\frac{2k S_{C}(0) + h_{x} R_{C} + \gamma}{2k S_{C}(0) + h_{x} R_{C} - \gamma}$$

where:

* $\phi$ is a dimensionless integration constant,
* $S_{C}(0)$ is the initial soil organic carbon at $t = 0$ ($\text{Mg C}\,\text{ha}^{-1}$), and
* $k$, $h_{x}$, $R_{C}$, and $\gamma$ are as defined above.

As $t \rightarrow \infty$, the quotient of exponential terms approaches unity, yielding the steady-state soil organic carbon storage:

$$S_{C} = \frac{h_{x} R_{C}}{2k}\left[\sqrt{1 + \frac{4k S_{x}}{h_{x} R_{C}}} - 1\right] \qquad \text{3:5.3.3}$$

where:

* $S_{C}$ is the steady-state soil organic carbon mass ($\text{Mg C}\,\text{ha}^{-1}$), and
* $h_{x} R_{C} / k$ represents the linear non-saturating equilibrium carbon mass that would result if neither humification nor turnover depended on $S_{C}$.

At high carbon input rates where $4k S_{x} / (h_{x} R_{C}) \ll 1$, a first-order binomial expansion of the square root gives:

$$S_{C} = \frac{h_{x} R_{C}}{2k}\left(1 + \frac{1}{2}\frac{4k S_{x}}{h_{x} R_{C}} - 1\right) = S_{x} \qquad \text{3:5.3.4}$$

where:

* $S_{C}$ approaches the soil carbon saturation limit $S_{x}$ asymptotically ($\text{Mg C}\,\text{ha}^{-1}$).

Taking a reference soil layer with $S_{x} = 25\ \text{Mg C}\,\text{ha}^{-1}$, $h_{x} = 0.2\ \text{kg}\,\text{kg}^{-1}$, and $k = 0.01\ \text{yr}^{-1}$ (Figure 3:5-1), doubling $h_{x}$ or halving $k$ increases equilibrium $S_{C}$ less than proportionally, whereas $S_{x}$ controls both the asymptotic upper bound and the rate of approach under moderate-to-high residue inputs.

The analytical conditions above ($\alpha = \beta = 1$ with constant annual inputs) are restrictive compared with numerical daily multi-pool SOM models (Stewart et al., 2008).

![Equilibrium soil organic carbon against residue carbon input](../../../.gitbook/assets/carbon.jpg)

Figure 3:5-1. Equilibrium soil organic carbon ($S_{C}$, $\text{Mg C}\,\text{ha}^{-1}$) for the steady-state condition (Equation 3:5.3.3) with varying maximum humification ($h_{x}$, $\text{kg}\,\text{kg}^{-1}$), apparent SOM turnover rate ($k$, $\text{yr}^{-1}$), and saturation soil organic carbon ($S_{\text{CC}}$, $\text{Mg C}\,\text{ha}^{-1}$). The linear curve in Panel A shows the non-saturating equilibrium $S_{C} = h_{x} R_{C} / k$.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| One-pool C-FARM analytical solutions | 3:5.3.1–3:5.3.4 | Not implemented in SWAT+. The one-pool C-FARM formulation (`cswat = 1`) is reserved and has no simulation routines in `src/`; active dynamic carbon modeling uses only `cswat = 2` (five-pool CENTURY/SWAT-C, see [Sub-model Description](sub-model-description.md)). |

The dynamic carbon parameter reader [`carbon_bsn_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/carbon_bsn_read.f90#L47) returns immediately unless `bsn_cc%cswat == 2`, confirming that neither one-pool C-FARM nor its analytical parameters are loaded or executed:

[`carbon_bsn_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/carbon_bsn_read.f90#L47-L47)

```fortran
      if (bsn_cc%cswat /= 2) return
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $S_{C}$, $S_{C}(t)$, $S_{C}(0)$, $S_{x}$ | Not implemented (`cswat = 1` reserved) | Historical C-FARM analytical theory; active runs use [`carbon`](../../../introduction-1/basin-1/codes.bsn/carbon.md) (`cswat = 2`) |
| $h_{x}$, $k$, $R_{C}$, $t$ | Not implemented (`cswat = 1` reserved) | Replaced in active runs (`cswat = 2`) by daily five-pool CENTURY/SWAT-C rates in [Sub-model Description](sub-model-description.md) |
| $\gamma$, $\phi$ | Not implemented (`cswat = 1` reserved) | Analytical integration constants for Equations 3:5.3.1 to 3:5.3.4 |

### Changes from SWAT 2009

* These solutions belong to the one-pool model, which SWAT+ does not implement. Dynamic soil carbon uses the five-pool model instead.

### Related literature

* Hassink, J., and A. P. Whitmore. (1997). A model of the physical protection of organic matter in soils. *Soil Science Society of America Journal*, 61, 131–139.
* Kemanian, A. R., and C. O. Stöckle. (2010). C-Farm: A simple model to estimate the carbon balance of soil profiles. *European Journal of Agronomy*, 32, 22–29.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §3:5.3, Eqs. 3:5.3.1–3:5.3.5, pp. 244–246. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=268)
* Six, J., R. T. Conant, E. A. Paul, and K. Paustian. (2002). Stabilization mechanisms of soil organic matter: Implications for C-saturation of soils. *Plant and Soil*, 241, 155–176.
* Stewart, C. E., A. F. Plante, K. Paustian, R. T. Conant, and J. Six. (2008). Soil carbon saturation: Linking concept and measurable carbon pools. *Soil Science Society of America Journal*, 72(2), 379–392.
