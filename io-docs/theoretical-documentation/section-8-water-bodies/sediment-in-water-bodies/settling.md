# Water-Body Sediment Settling

When the suspended sediment concentration exceeds the equilibrium concentration, SWAT+ reduces the excess by a factor based on the median particle diameter. A larger diameter gives a smaller remaining fraction of the excess concentration.

$$
C_i=\frac{10^6 M}{V} \qquad \text{8:2.2.1}
$$

where $C_i$ is the initial suspended sediment concentration in mg/L, $M$ is the suspended sediment mass in metric tonnes, and $V$ is the water volume in m$^3$ supplied to the sediment routine.

$$
C_f =
\begin{cases}
C_{\text{eq}}+(C_i-C_{\text{eq}})\exp(-0.184\,d_{50}), & C_i>C_{\text{eq}},\\
C_i, & C_i\le C_{\text{eq}}.
\end{cases} \qquad \text{8:2.2.2}
$$

where $C_f$ and $C_{\text{eq}}$ are the final and equilibrium concentrations in mg/L, and $d_{50}$ is the median particle diameter entered in µm. The mass removed from suspension uses the volume on which the concentration was based.

$$
M_{\text{settled}}=\frac{(C_i-C_f)V}{10^6} \qquad \text{8:2.2.3}
$$

where $M_{\text{settled}}$ is the settled mass in metric tonnes and the concentration and volume terms have the units defined above.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 8:2.2.1 Suspended sediment concentration | $C_i = 10^6 M / V$ | **Guarded in `res_sediment`** (`abs(wbody%sed) >= 1.e-30` denormal guard and `1.e-6` mg/L floor) |
| 8:2.2.2 Post-settling concentration | $C_f = C_{\text{eq}} + (C_i - C_{\text{eq}})\exp(-0.184\,d_{50})$ ($C_i > C_{\text{eq}}$) or $C_i$ | **Exact match in `res_sediment`** using `sed_stlr_co` computed from `d50` at init; zeroes stored size fractions when `sed_ppm > nsed` |
| 8:2.2.3 Settled sediment mass | $M_{\text{settled}} = (C_i - C_f)V / 10^6$ | **Implicit difference** (`wbody%sed` updated directly from new `sed_ppm * wbody%flo / 1000000.`) |

[`res_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_read.f90#L139-L148) and [`wet_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L95-L106) compute `sed_stlr_co = exp(-0.184 * d50)` at initialization from the selected `sediment.res` record. When `wbody%flo >= 1.e-6` m³, [`res_sediment.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_sediment.f90#L29-L31) evaluates total concentration and floors it at `1.e-6` mg/L:

```fortran
        sed_ppm = 0.
        if (abs(wbody%sed) >= 1.e-30) sed_ppm = 1000000. * wbody%sed / wbody%flo
        sed_ppm = Max(1.e-6, sed_ppm)
```

When `sed_ppm > wbody_prm%sed%nsed`, [`res_sediment.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_sediment.f90#L40-L53) relaxes the concentration toward `nsed`, updates `wbody%sed`, and clears the particle-size pools (`sil`, `cla`, `san`, `sag`, `lag`, `grv`):

```fortran
        if (sed_ppm > wbody_prm%sed%nsed) then
          sed_ppm = (sed_ppm - wbody_prm%sed%nsed) * wbody_prm%sed_stlr_co + wbody_prm%sed%nsed
          sed_ppm = Max (sed_ppm, wbody_prm%sed%nsed)
          !! update wetland sediment after settling
          wbody%sed = sed_ppm * wbody%flo / 1000000.
          
          !! assume all sand aggregates and gravel settles
          wbody%sil = 0.
          wbody%cla = 0.
          wbody%san = 0.
          wbody%sag = 0.
          wbody%lag = 0.
          wbody%grv = 0.
        end if
```

Because [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L161) calls `res_sediment` before release and atmospheric/seepage losses are subtracted from `res(jres)%flo`, whereas [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L180-L208) deducts seepage and release before calling `res_sediment`, $V$ equals pre-release storage in reservoirs and post-release storage in wetlands. Reservoirs using a `ctbl_*` release table ([`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L162-L165)) skip `res_sediment`. The resulting `sed_ppm` drives [sediment outflow](sediment-outflow.md).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Initial suspended concentration $C_i$ | `sed_ppm` (floored at `1.e-6`) | `1000000. * wbody%sed / wbody%flo` in `res_sediment` (mg/L) |
| Pre-settling sediment mass $M$ | `wbody%sed` at entry | Stored mass before settling update (t) |
| Water volume $V$ | `wbody%flo` | Pre-loss reservoir volume or post-release wetland volume ($\text{m}^3$) |
| Post-settling concentration $C_f$ | Updated `sed_ppm` | Settled toward `nsed` when `sed_ppm > nsed` (mg/L) |
| Equilibrium concentration $C_{\text{eq}}$ | `wbody_prm%sed%nsed` | [`nsed`](../../../introduction-1/reservoirs/sediment.res/nsed.md) in [`sediment.res`](../../../introduction-1/reservoirs/sediment.res/README.md) (mg/L) |
| Median particle diameter $d_{50}$ | `res_prm%sed%d50` / `wet_prm%sed%d50` | [`d50`](../../../introduction-1/reservoirs/sediment.res/d50.md) in `sediment.res` (µm) |
| Exponential decay factor | `wbody_prm%sed_stlr_co` | `exp(-0.184 * d50)` computed in `res_read` / `wet_initial` |
| Settled sediment mass $M_{\text{settled}}$ | Implicit difference in `wbody%sed` | Reduced mass remaining after updating `wbody%sed` (t) |
| Sediment record selector | `res_dat%sed`, `wet_dat%sed` | [`sed` in `reservoir.res`](../../../introduction-1/reservoirs/reservoir.res/sed.md) or [`sed` in `wetland.wet`](../../../introduction-1/wetlands/wetland.wet/sed.md) |
| Unused settling parameters | `sed_stl`, `stl_vel` | [`sed_stl`](../../../introduction-1/reservoirs/sediment.res/sed_stl.md) and [`stl_vel`](../../../introduction-1/reservoirs/sediment.res/stl_vel.md) read into memory, unused by `res_sediment` |

### Changes from SWAT 2009

The active calculation derives the settling factor from the selected median particle diameter. The older detention-time and overflow-velocity equations do not enter this routine, and it does not derive wetland particle diameter from the HRU's soil texture.
