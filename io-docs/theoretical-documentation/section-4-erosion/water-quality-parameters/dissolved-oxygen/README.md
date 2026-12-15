# Dissolved Oxygen

Rainfall is assumed to be saturated with dissolved oxygen. In the legacy SWAT 2009 formulation (Neitsch et al., 2011), dissolved oxygen concentration in surface runoff is computed by subtracting linear CBOD oxygen demand over overland travel time from saturation dissolved oxygen:

$$Ox_{\text{surf}} = Ox_{\text{sat}} - \kappa_1\,cbod_{\text{surq}}\,\frac{t_{\text{ov}}}{24} \qquad \text{4:5.3.1}$$

where $Ox_{\text{surf}}$ is the dissolved oxygen concentration in surface runoff ($\text{mg O}_{2}\text{/L}$), $Ox_{\text{sat}}$ is the saturation oxygen concentration ($\text{mg O}_{2}\text{/L}$; see [Oxygen Saturation Concentration](oxygen-saturation-concentration.md)), $\kappa_1$ is the CBOD deoxygenation rate ($\text{day}^{-1}$, $1.047\,\text{day}^{-1}$ assumed for HRUs in SWAT 2009), $cbod_{\text{surq}}$ is the CBOD concentration in surface runoff ($\text{mg CBOD/L}$), and $t_{\text{ov}}$ is the overland flow time of concentration ($\text{hr}$).

In SWAT+, Equation 4:5.3.1 is replaced by an exponential oxygen depletion function dependent solely on CBOD concentration and bounded between $0$ and $Ox_{\text{sat}}$:

$$Ox_{\text{surf}} = Ox_{\text{sat}}\,\exp\!\left(-0.1\,cbod_{\text{surq}}\right)$$

where $Ox_{\text{surf}}$ and $Ox_{\text{sat}}$ are in $\text{mg O}_{2}\text{/L}$ and $cbod_{\text{surq}}$ is the HRU CBOD concentration ($\text{mg/L}$).

### Source Code Implementation

**Classification: Modified implementation (exponential CBOD attenuation replacing `4:5.3.1`).**

After evaluating `cbodu(j)` and saturation concentration `soxy` (owned in [Oxygen Saturation Concentration](oxygen-saturation-concentration.md)), [`swr_subwq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_subwq.f90#L102-L105) computes surface dissolved oxygen `doxq(j)` and bounds it between `0.0` and `soxy`:

```fortran
          !! calculate actual dissolved oxygen concentration
          doxq(j) = soxy * exp(-0.1 * cbodu(j))
          if (doxq(j) < 0.0) doxq(j) = 0.0
          if (doxq(j) > soxy) doxq(j) = soxy
```

During hydrograph transfer (`hru_hyds`), `ob(icmd)%hd(3)%dox` multiplies `doxq(j)` by `cnv_ppm = 1. / (1000. * flo)` rather than `flo / 1000.` (identical to `cbod`).

Table: SWAT+ variables that pertain to HRU dissolved oxygen loading.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $Ox_{\text{sat}}$ ($\text{mg O}_{2}\text{/L}$) | `soxy` | Computed in `swr_subwq`; see [Oxygen Saturation Concentration](oxygen-saturation-concentration.md) |
| $cbod_{\text{surq}}$ ($\text{mg/L}$) | `cbodu(j)` | Computed in `swr_subwq`; see [CBOD](../carbonaceous-biological-oxygen-demand/README.md) |
| $Ox_{\text{surf}}$ ($\text{mg O}_{2}\text{/L}$) | `doxq(j)` | Computed daily in `swr_subwq` and transferred in `hru_hyds` |

### Related literature

Equation 4:5.3.1 is documented in SWAT 2009 (Neitsch et al., 2011).

### Changes from SWAT 2009

SWAT+ replaces Equation 4:5.3.1's overland travel-time subtraction ($Ox_{\text{sat}} - \kappa_1\,cbod_{\text{surq}}\,t_{\text{ov}}/24$) with exponential attenuation $Ox_{\text{sat}}\exp(-0.1\,cbod_{\text{surq}})$ inside `swr_subwq`, without using `tov`.
