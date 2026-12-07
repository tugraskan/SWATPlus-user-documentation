# Water-Body Sediment Settling

When the suspended sediment concentration exceeds the equilibrium concentration, SWAT+ reduces the excess by a factor based on the median particle diameter. A larger diameter gives a smaller remaining fraction of the excess concentration.

$$
C_i=\frac{10^6 M}{V}
$$

where $C_i$ is the initial suspended sediment concentration in mg/L, $M$ is the suspended sediment mass in metric tonnes, and $V$ is the water volume in m$^3$ supplied to the sediment routine.

$$
C_f =
\begin{cases}
C_{\text{eq}}+(C_i-C_{\text{eq}})\exp(-0.184\,d_{50}), & C_i>C_{\text{eq}},\\
C_i, & C_i\le C_{\text{eq}}.
\end{cases}
$$

where $C_f$ and $C_{\text{eq}}$ are the final and equilibrium concentrations in mg/L, and $d_{50}$ is the median particle diameter entered in µm. The mass removed from suspension uses the volume on which the concentration was based.

$$
M_{\text{settled}}=\frac{(C_i-C_f)V}{10^6}
$$

where $M_{\text{settled}}$ is the settled mass in metric tonnes and the concentration and volume terms have the units defined above.

### Source Code Implementation

| Input | How SWAT+ uses it |
| --- | --- |
| [sed in reservoir.res](../../../introduction-1/reservoirs/reservoir.res/sed.md) or [sed in wetland.wet](../../../introduction-1/wetlands/wetland.wet/sed.md) | Selects a named record in [sediment.res](../../../introduction-1/reservoirs/sediment.res/README.md). |
| [nsed](../../../introduction-1/reservoirs/sediment.res/nsed.md) | Equilibrium concentration in mg/L. The excess-concentration calculation runs only when the computed concentration exceeds this value. |
| [d50](../../../introduction-1/reservoirs/sediment.res/d50.md) | Median particle diameter in µm. Reservoirs and wetlands both use the value in their selected sediment record to calculate the exponential factor. |
| [sed\_stl](../../../introduction-1/reservoirs/sediment.res/sed_stl.md) and [stl\_vel](../../../introduction-1/reservoirs/sediment.res/stl_vel.md) | Loaded by the reader, but not used in sediment settling (`res_sediment` uses the factor derived from `d50`). |

[res_read](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_read.f90#L139-L148) and [wet_initial](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L95-L106) derive `sed_stlr_co = exp(-0.184 * d50)` from the selected sediment record. [res_sediment](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_sediment.f90#L29-L53) guards near-zero masses (`abs(wbody%sed) >= 1.e-30`), floors the evaluated concentration at $10^{-6}$ mg/L, applies the excess-concentration rule, updates `wbody%sed`, and zeroes the stored particle-size masses (`sil`, `cla`, `san`, `sag`, `lag`, `grv`) when the settling branch runs.

```fortran
        if (sed_ppm > wbody_prm%sed%nsed) then
          sed_ppm = (sed_ppm - wbody_prm%sed%nsed) * wbody_prm%sed_stlr_co + wbody_prm%sed%nsed
          sed_ppm = Max (sed_ppm, wbody_prm%sed%nsed)
          !! update wetland sediment after settling
          wbody%sed = sed_ppm * wbody%flo / 1000000.
```

Because [res_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L161) calls `res_sediment` before release and atmospheric/seepage losses are subtracted from `res(jres)%flo`, whereas [wetland_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L180-L208) deducts seepage and release before calling `res_sediment`, $V$ equals pre-release volume in reservoirs and post-release volume in wetlands. In reservoirs using a `ctbl_*` release table ([res_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L162-L165)), `res_sediment` is not called. The routine bases [sediment outflow](sediment-outflow.md) on the resulting `sed_ppm`.

### Changes from SWAT 2009

The active calculation derives the settling factor from the selected median particle diameter. The older detention-time and overflow-velocity equations do not enter this routine, and it does not derive wetland particle diameter from the HRU's soil texture.
