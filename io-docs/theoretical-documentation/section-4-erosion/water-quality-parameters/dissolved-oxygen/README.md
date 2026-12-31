# Dissolved Oxygen

Rainfall is assumed to be saturated with dissolved oxygen. In the legacy SWAT 2009 formulation (Neitsch et al., 2011), dissolved oxygen concentration in surface runoff is computed by subtracting linear CBOD oxygen demand over overland travel time from saturation dissolved oxygen:

$$Ox_{\text{surf}} = Ox_{\text{sat}} - \kappa_1\,cbod_{\text{surq}}\,\frac{t_{\text{ov}}}{24} \qquad \text{4:5.3.1}$$

where:

* $Ox_{\text{surf}}$ is the dissolved oxygen concentration in surface runoff ($\text{mg O}_{2}\text{/L}$),
* $Ox_{\text{sat}}$ is the saturation oxygen concentration ($\text{mg O}_{2}\text{/L}$; see [Oxygen Saturation Concentration](oxygen-saturation-concentration.md)),
* $\kappa_1$ is the CBOD deoxygenation rate ($\text{day}^{-1}$, $1.047\,\text{day}^{-1}$ assumed for HRUs in SWAT 2009),
* $cbod_{\text{surq}}$ is the CBOD concentration in surface runoff ($\text{mg CBOD/L}$), and
* $t_{\text{ov}}$ is the overland flow time of concentration (hours).

In SWAT+, Equation 4:5.3.1 is replaced by an exponential oxygen depletion function dependent solely on CBOD concentration and bounded between $0$ and $Ox_{\text{sat}}$:

$$Ox_{\text{surf}} = Ox_{\text{sat}}\,\exp\!\left(-0.1\,cbod_{\text{surq}}\right)$$

where:

* $Ox_{\text{surf}}$ is the dissolved oxygen concentration in surface runoff ($\text{mg O}_{2}\text{/L}$),
* $Ox_{\text{sat}}$ is the saturation oxygen concentration ($\text{mg O}_{2}\text{/L}$; see [Oxygen Saturation Concentration](oxygen-saturation-concentration.md)), and
* $cbod_{\text{surq}}$ is the HRU CBOD concentration ($\text{mg/L}$).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Legacy linear DO depletion | 4:5.3.1 | Replaced (`swr_subwq`). Overland travel-time subtraction (`t_ov`) is absent in SWAT+. |
| Exponential DO depletion | $Ox_{\text{surf}}$ (unnumbered) | Active (`swr_subwq`, `hru_hyds`). Evaluates `soxy * exp(-0.1 * cbodu(j))`, clamped to `[0.0, soxy]`, and scales by `cnv_ppm` in `hru_hyds`. |

After evaluating `cbodu(j)` and saturation concentration `soxy` (owned in [Oxygen Saturation Concentration](oxygen-saturation-concentration.md)), [`swr_subwq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_subwq.f90#L102-L105) (called daily from [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L662) whenever `qdr(j) > 1.e-4` mm at [`swr_subwq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_subwq.f90#L72), and setting `doxq(j) = 0.` otherwise at [`swr_subwq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_subwq.f90#L106-L109)) computes surface dissolved oxygen `doxq(j)` and bounds it between `0.0` and `soxy`:

[`swr_subwq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_subwq.f90#L102-L105)

```fortran
          !! calculate actual dissolved oxygen concentration
          doxq(j) = soxy * exp(-0.1 * cbodu(j))
          if (doxq(j) < 0.0) doxq(j) = 0.0
          if (doxq(j) > soxy) doxq(j) = soxy
```

By source reading, two upstream scaling issues affect `doxq(j)` and its routed hydrograph load:

* Because [`swr_subwq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_subwq.f90#L91) divides `cbodu(j)` by an extra `10000.` (see [Carbonaceous Biological Oxygen Demand](../carbonaceous-biological-oxygen-demand/README.md)), `exp(-0.1 * cbodu(j))` stays close to `1.0`, leaving `doxq(j)` nearly equal to `soxy`.
* During hydrograph transfer in [`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L76-L82), `ob(icmd)%hd(3)%dox` multiplies `doxq(j)` by `cnv_ppm = 1. / (1000. * ob(icmd)%hd(3)%flo)` rather than `flo / 1000.` (identical to `cbod`).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $Ox_{\text{surf}}$ | `doxq(j)` | Computed daily in `swr_subwq` ($\text{mg O}_{2}\text{/L}$) and transferred in `hru_hyds` |
| $Ox_{\text{sat}}$ | `soxy` | Computed in `swr_subwq`; see [Oxygen Saturation Concentration](oxygen-saturation-concentration.md) |
| $cbod_{\text{surq}}$ | `cbodu(j)` | Computed in `swr_subwq`; see [Carbonaceous Biological Oxygen Demand](../carbonaceous-biological-oxygen-demand/README.md) |
| $\kappa_1$, $t_{\text{ov}}$ | Not simulated | Omitted in SWAT+ `swr_subwq` exponential depletion expression |

### Changes from SWAT 2009

* In `swr_subwq`, SWAT+ replaces Equation 4:5.3.1's overland travel-time subtraction ($Ox_{\text{sat}} - \kappa_1\,cbod_{\text{surq}}\,t_{\text{ov}}/24$) with exponential attenuation $Ox_{\text{sat}}\exp(-0.1\,cbod_{\text{surq}})$, evaluated when daily water yield exceeds $10^{-4}\,\text{mm}$ (and zeroed otherwise) without using `t_ov`.
* In `hru_hyds`, SWAT+ writes the HRU dissolved oxygen hydrograph load via `cnv_ppm`; the upstream `cbodu(j)` divisor and `cnv_ppm` conversion issues are detailed under Source Code Implementation above.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:5.3, Eq. 4:5.3.1, p. 301. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=326)
