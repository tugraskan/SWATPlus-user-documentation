# Analytical Solutions

Under the one-pool C-FARM soil organic carbon formulation of Kemanian and Stockle (2010), if soil clay content, annual residue carbon input, environmental modifiers, and tillage factors are assumed constant, setting the exponents modulating humification and turnover to unity ($\alpha = \beta = 1$) reduces the single-layer organic carbon balance in [Sub-model Description](sub-model-description.md) to an ordinary differential equation with a closed-form solution. Assuming an annual time step in which all added residues decompose within the year ($k_R = k_M = 1$) and grouping all carbon inputs as residue carbon $R_C$, the simplified balance equation is:

$$\frac{dS_C}{dt} = h_x R_C - \frac{h_x R_C}{S_x} S_C - \frac{k}{S_x} S_C^2 \qquad \text{3:5.3.1}$$

where $S_C$ is the soil organic carbon mass (Mg C/ha), $t$ is time (yr), $h_x$ is the maximum residue humification efficiency (kg/kg), $R_C$ is the annual residue carbon input rate (Mg C/ha/yr), $S_x$ is the saturation soil organic carbon capacity of the layer (Mg C/ha, denoted $S_{CC}$ in Figure 3:5-1), and $k$ is the apparent SOM turnover rate constant incorporating environmental and tillage modifiers (1/yr).

Integrating Equation 3:5.3.1 analytically yields the transient trajectory of $S_C(t)$:

$$S_C(t) = \frac{h_x R_C}{2k}\left[\left(\frac{\phi e^{\gamma t / S_x} - 1}{\phi e^{\gamma t / S_x} + 1}\right)\sqrt{1 + \frac{4k S_x}{h_x R_C}} - 1\right] \qquad \text{3:5.3.2}$$

with auxiliary constants $\gamma$ and $\phi$ defined as:

$$\gamma = h_x R_C \sqrt{1 + \frac{4k S_x}{h_x R_C}}$$

$$\phi = -\frac{2k S_C(0) + h_x R_C + \gamma}{2k S_C(0) + h_x R_C - \gamma}$$

where $S_C(0)$ is the initial soil organic carbon at $t = 0$ (Mg C/ha), $\gamma$ is the characteristic exponential rate parameter (Mg C/ha/yr), and $\phi$ is a dimensionless integration constant determined by initial carbon storage.

As $t \rightarrow \infty$, the quotient of exponential terms approaches unity, yielding the steady-state soil organic carbon storage:

$$S_C = \frac{h_x R_C}{2k}\left[\sqrt{1 + \frac{4k S_x}{h_x R_C}} - 1\right] \qquad \text{3:5.3.3}$$

where $h_x R_C / k$ represents the linear non-saturating equilibrium carbon mass that would result if neither humification nor turnover depended on $S_C$. At high carbon input rates where $4k S_x / (h_x R_C) \ll 1$, a first-order binomial expansion of the square root gives:

$$S_C = \frac{h_x R_C}{2k}\left(1 + \frac{1}{2}\frac{4k S_x}{h_x R_C} - 1\right) = S_x \qquad \text{3:5.3.4}$$

where $S_C$ approaches the soil carbon saturation limit $S_x$ asymptotically. Taking a reference soil layer with $S_x = 25$ Mg C/ha, $h_x = 0.2$ kg/kg, and $k = 0.01$ 1/yr (Figure 3:5-1), doubling $h_x$ or halving $k$ increases equilibrium $S_C$ less than proportionally, whereas $S_x$ controls both the asymptotic upper bound and the rate of approach under moderate-to-high residue inputs.

The analytical conditions above ($\alpha = \beta = 1$ with constant annual inputs) are restrictive compared with numerical daily multi-pool SOM models (Stewart et al., 2008).

![](../../../.gitbook/assets/carbon.jpg)

Figure 3:5-1. Equilibrium soil organic carbon ($S_C$, Mg C/ha) for the steady-state condition (Equation 3:5.3.3) with varying maximum humification ($h_x$, kg/kg), apparent SOM turnover rate ($k$, 1/yr), and saturation soil organic carbon ($S_{CC}$, Mg C/ha). The linear curve in Panel A shows the non-saturating equilibrium $S_C = h_x R_C / k$.

### Source Code Implementation

**Classification: Not implemented in SWAT+.** Equations 3:5.3.1 to 3:5.3.4 belong to the one-pool C-FARM analytical formulation (`cswat = 1`), which is reserved and not implemented in SWAT+ (`src/` contains no simulation routines for `cswat = 1`). Active dynamic carbon modeling uses only `cswat = 2` (five-pool CENTURY/SWAT-C); see [Sub-model Description](sub-model-description.md).

The dynamic carbon parameter reader [`carbon_bsn_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/carbon_bsn_read.f90#L47) returns immediately unless `bsn_cc%cswat == 2`, confirming that neither one-pool C-FARM nor its analytical parameters are loaded or executed:

```fortran
      if (bsn_cc%cswat /= 2) return
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $S_C$, $S_x$ ($S_{CC}$) | Not implemented (`cswat = 1` reserved) | Historical C-FARM analytical theory; see [carbon](../../../introduction-1/basin-1/codes.bsn/carbon.md) (`cswat = 2` active) |
| $h_x$, $k$, $R_C$ | Not implemented (`cswat = 1` reserved) | Replaced in active runs (`cswat = 2`) by daily five-pool CENTURY/SWAT-C rates in [Sub-model Description](sub-model-description.md) |
| $\gamma$, $\phi$ | Not implemented (`cswat = 1` reserved) | Analytical integration constants for Equations 3:5.3.1 to 3:5.3.4 |

### Related literature

Kemanian and Stockle (2010) derived the one-pool saturating SOM differential equation and its closed-form steady-state analysis building on soil carbon saturation concepts from Hassink and Whitmore (1997) and Six et al. (2002), while Stewart et al. (2008) analyzed measurable pool saturation across long-term soils.

### Changes from SWAT 2009

SWAT 2009 documented these C-FARM analytical solutions under Equations 3:5.3.1 to 3:5.3.4. In current SWAT+, the single-pool C-FARM model (`cswat = 1`) is reserved and unimplemented, so these analytical expressions are not executed; active simulations use the numerical five-pool CENTURY/SWAT-C formulation (`cswat = 2`).
