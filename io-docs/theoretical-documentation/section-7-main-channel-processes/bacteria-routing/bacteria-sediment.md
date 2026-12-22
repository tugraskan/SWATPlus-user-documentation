# Bacteria Sediment

Streambed sediment can hold large numbers of bacteria. A rising flow can return them to the water, and settling sediment can remove them from it (Bai and Lung, 2005; Pachepsky et al., 2006). SWAT 2009 tied this exchange to the transport capacity for sediment. SWAT+ does not calculate it, and the equations below document the historical method.

When flow resuspends bed sediment ($conc_{\text{sed,ch},i} < conc_{\text{sed,ch,mx}}$):

$$
sed_{\text{deg}} = \left(conc_{\text{sed,ch,mx}} - conc_{\text{sed,ch},i}\right)\,V_{\text{ch}}\,K_{\text{ch}}\,C_{\text{ch}} \qquad \text{7:5.2.1}
$$

where:

- $sed_{\text{deg}}$ is re-entrained sediment ($\text{metric tons}$).
- $conc_{\text{sed,ch,mx}}$ is the maximum sediment concentration that the flow can transport (metric tons per cubic meter).
- $conc_{\text{sed,ch},i}$ is the sediment concentration in the reach at the beginning of the period (metric tons per cubic meter).
- $V_{\text{ch}}$ is reach water volume ($\text{m}^3$).
- $K_{\text{ch}}$ and $C_{\text{ch}}$ are channel erodibility and cover factors.

$$
bact_{\text{deg}} = sed_{\text{deg}}\,conc_{\text{bact,sed}} \qquad \text{7:5.2.2}
$$

where:

- $bact_{\text{deg}}$ is resuspended bacteria ($\text{\# cfu}$).
- $sed_{\text{deg}}$ is re-entrained sediment ($\text{metric tons}$).
- $conc_{\text{bact,sed}}$ is streambed bacteria concentration ($\text{\# cfu/ton}$).

$$
\log\!\left(conc_{\text{bact,sed}}\right) = bsc_1\,\sin\!\left(bsc_2\,\frac{day - bsc_3}{366}\,\pi\right) + bsc_4 \qquad \text{7:5.2.3}
$$

where:

- $conc_{\text{bact,sed}}$ is streambed bacteria concentration ($\text{\# cfu/ton}$).
- $bsc_1$, $bsc_2$, $bsc_3$, and $bsc_4$ are empirical sine coefficients.
- $day$ is day of year.

When sediment deposits ($conc_{\text{sed,ch},i} > conc_{\text{sed,ch,mx}}$):

$$
sed_{\text{dep}} = \left(conc_{\text{sed,ch},i} - conc_{\text{sed,ch,mx}}\right)\,V_{\text{ch}} \qquad \text{7:5.2.4}
$$

where:

- $sed_{\text{dep}}$ is deposited sediment ($\text{metric tons}$).
- $conc_{\text{sed,ch},i}$ is the sediment concentration in the reach at the beginning of the period (metric tons per cubic meter).
- $conc_{\text{sed,ch,mx}}$ is the maximum sediment concentration that the flow can transport (metric tons per cubic meter).
- $V_{\text{ch}}$ is reach water volume ($\text{m}^3$).

$$
bact_{\text{dep}} = bact_{\text{ch},i}\,\frac{K_p\,sed_{\text{dep}}}{V_{\text{ch}} + K_p\,\left(conc_{\text{sed,ch},i}\,V_{\text{ch}}\right)} \qquad \text{7:5.2.5}
$$

where:

- $bact_{\text{dep}}$ is settled bacteria ($\text{\# cfu}$).
- $bact_{\text{ch},i}$ is the amount of bacteria in the reach at the beginning of the period (cfu).
- $K_p$ is the bacteria sediment-water partition coefficient ($\text{m}^3/\text{ton}$).
- $sed_{\text{dep}}$ is deposited sediment ($\text{metric tons}$).
- $V_{\text{ch}}$ is reach water volume ($\text{m}^3$).
- $conc_{\text{sed,ch},i}$ is the sediment concentration in the reach at the beginning of the period (metric tons per cubic meter).

$$
K_p = 10^{-1.6}\,clay^{1.98} \qquad \text{7:5.2.6}
$$

where:

- $K_p$ is the bacteria sediment-water partition coefficient ($\text{m}^3/\text{ton}$).
- $clay$ is suspended clay percentage ($\%$).

$$
bact_{\text{ch}} = bact_{\text{ch},i} + bact_{\text{deg}} - bact_{\text{dep}} \qquad \text{7:5.2.7}
$$

where:

- $bact_{\text{ch}}$ is the amount of bacteria in the reach at the end of the period (cfu).
- $bact_{\text{ch},i}$ is the amount of bacteria in the reach at the beginning of the period (cfu).
- $bact_{\text{deg}}$ is resuspended bacteria ($\text{\# cfu}$).
- $bact_{\text{dep}}$ is settled bacteria ($\text{\# cfu}$).

$$
conc_{\text{bact,ch}} = \frac{bact_{\text{ch}}}{V_{\text{ch}}}\,10^{-4} \qquad \text{7:5.2.8}
$$

where:

- $conc_{\text{bact,ch}}$ is stream bacteria concentration ($\text{\# cfu/100 mL}$).
- $bact_{\text{ch}}$ is the amount of bacteria in the reach at the end of the period (cfu).
- $V_{\text{ch}}$ is reach water volume ($\text{m}^3$).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 7:5.2.1 Re-entrained sediment | $sed_{\text{deg}} = \left(conc_{\text{sed,ch,mx}} - conc_{\text{sed,ch},i}\right)\,V_{\text{ch}}\,K_{\text{ch}}\,C_{\text{ch}}$ | **Not implemented**. Not calculated for bacteria. Channel erosion is described in [Sediment Routing](../sediment-routing/README.md). |
| 7:5.2.2 Resuspended bacteria | $bact_{\text{deg}} = sed_{\text{deg}}\,conc_{\text{bact,sed}}$ | **Not implemented**. No bacteria are released from the bed. |
| 7:5.2.3 Bacteria concentration in the bed | $\log\!\left(conc_{\text{bact,sed}}\right) = bsc_1\,\sin\!\left(bsc_2\,\frac{day - bsc_3}{366}\,\pi\right) + bsc_4$ | **Not implemented**. The sine coefficients are not read. |
| 7:5.2.4 Deposited sediment | $sed_{\text{dep}} = \left(conc_{\text{sed,ch},i} - conc_{\text{sed,ch,mx}}\right)\,V_{\text{ch}}$ | **Not implemented**. Not calculated for bacteria. |
| 7:5.2.5 Settled bacteria | $bact_{\text{dep}} = bact_{\text{ch},i}\,\frac{K_p\,sed_{\text{dep}}}{V_{\text{ch}} + K_p\,\left(conc_{\text{sed,ch},i}\,V_{\text{ch}}\right)}$ | **Not implemented**. No bacteria move to the bed. |
| 7:5.2.6 Partition coefficient | $K_p = 10^{-1.6}\,clay^{1.98}$ | **Not implemented**. No sorption to sediment is calculated. |
| 7:5.2.7 Bacteria balance | $bact_{\text{ch}} = bact_{\text{ch},i} + bact_{\text{deg}} - bact_{\text{dep}}$ | **Not implemented**. The routine contains only die-off. |
| 7:5.2.8 Bacteria concentration | $conc_{\text{bact,ch}} = \frac{bact_{\text{ch}}}{V_{\text{ch}}}\,10^{-4}$ | **Not implemented**. The code divides the remaining amount by the water volume without this unit conversion. |

The routine calculates a total mass, applies die-off, and forms a concentration. No term refers to sediment:

[`ch_rtpath.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpath.f90#L84-L102)

```fortran
          !! total pathogen mass in reach
          path_tot = obcs(iob)%hd(1)%path(ipath) * ob(icmd)%hin%flo + ch(jrch)%bactp * rchwtr

          !! compute pathogen die-off
          tday = rttime / 24.0            !! calculate flow duration
          if (tday > 1.0) tday = 1.0
          path_tot = path_tot * Exp(-Theta(path_db(ipath)%do_stream, path_db(ipath)%t_adj,wtmp) * tday)
          path_tot = Max(0., path_tot)

          !! new concentration
          netwtr = ob(icmd)%hin%flo  + rchwtr

          !! change made by CS while running region 4; date 2 jan 2006
          if (path_tot < 1.e-6) path_tot = 0.0
          if (netwtr >= 1.) then
            ch_water(jrch)%path(ipath) = path_tot / netwtr
          else
            ch_water(jrch)%path(ipath) = 0.
          end if
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Bacteria $bact_{\text{ch}}$, $bact_{\text{ch},i}$ (cfu) | `path_tot` | Changed by die-off only, in a block that does not run |
| Concentration $conc_{\text{bact,ch}}$ | `ch_water(jrch)%path(ipath)` | Amount divided by water volume |
| Water volume $V_{\text{ch}}$ ($\text{m}^3$) | `netwtr` | Inflow plus storage |
| Sediment terms $sed_{\text{deg}}$, $sed_{\text{dep}}$, $bact_{\text{deg}}$, $bact_{\text{dep}}$, $K_p$ | None | Not implemented |
| Bed and capacity inputs $conc_{\text{bact,sed}}$, $conc_{\text{sed,ch,mx}}$, $conc_{\text{sed,ch},i}$, $K_{\text{ch}}$, $C_{\text{ch}}$, $clay$ | None | Not used for bacteria |
| Sine terms $bsc_1$, $bsc_2$, $bsc_3$, $bsc_4$, $day$ | None | Not used for bacteria |

### Changes from SWAT 2009

SWAT 2009 released bacteria from the bed when sediment was re-entrained and removed them when it settled. SWAT+ has no exchange between the bed and the water for bacteria.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §7:5.2, Eq. 7:5.2.1–7:5.2.8 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Pachepsky, Y.A., A.M. Sadeghi, S.A. Bradford, D.R. Shelton, A.K. Guber, and T. Dao. 2006. Transport and fate of manure-borne pathogens: Modeling perspective. _Agricultural Water Management_ 86(1-2):81-92.
- Bai, S. and W.-S. Lung. 2005. Modeling sediment impact on the transport of fecal bacteria. Water Research 39(20):5232-5240.
