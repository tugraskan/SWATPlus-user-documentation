# Water-Body Sediment Settling

Settling occurs only when the suspended sediment concentration exceeds the user-specified equilibrium concentration. SWAT+ reduces the excess concentration over a daily time step by an exponential factor based on the median particle diameter; a larger diameter leaves a smaller fraction of the excess concentration in suspension.

$$
C_i = \frac{10^6 M}{V} \qquad \text{8:2.2.1}
$$

where:

- $C_i$ is the initial suspended sediment concentration in the water body ($\text{mg/L}$).
- $M$ is the pre-settling suspended sediment mass in the water body (metric tons).
- $V$ is the water volume supplied to the settling routine ($\text{m}^3$).
- $10^6$ converts metric tons per cubic meter to milligrams per liter.

Assuming 99% of 1 μm particles settle out of suspension within 25 days gives a daily decay constant of 0.184 per μm per day. The post-settling suspended sediment concentration is:

$$
C_f =
\begin{cases}
C_{\text{eq}} + (C_i - C_{\text{eq}})\exp(-0.184\,d_{50}), & C_i > C_{\text{eq}},\\
C_i, & C_i \le C_{\text{eq}}.
\end{cases} \qquad \text{8:2.2.2}
$$

where:

- $C_f$ is the final suspended sediment concentration after settling ($\text{mg/L}$).
- $C_{\text{eq}}$ is the equilibrium suspended sediment concentration ($\text{mg/L}$).
- $C_i$ is the initial suspended sediment concentration ($\text{mg/L}$).
- $d_{50}$ is the median particle diameter of sediment ($\mu\text{m}$).

The sediment mass removed from suspension over the day follows from the concentration drop and the volume on which concentration was based:

$$
M_{\text{settled}} = \frac{(C_i - C_f)V}{10^6} \qquad \text{8:2.2.3}
$$

where:

- $M_{\text{settled}}$ is the sediment mass removed by settling during the day (metric tons).
- $C_i$ is the initial suspended sediment concentration ($\text{mg/L}$).
- $C_f$ is the final suspended sediment concentration after settling ($\text{mg/L}$).
- $V$ is the water volume supplied to the settling routine ($\text{m}^3$).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 8:2.2.1 Suspended sediment concentration | $C_i = 10^6 M / V$ | **Guarded in `res_sediment`** (`abs(wbody%sed) >= 1.e-30` denormal guard and `1.e-6` mg/L floor) |
| 8:2.2.2 Post-settling concentration | $C_f = C_{\text{eq}} + (C_i - C_{\text{eq}})\exp(-0.184\,d_{50})$ ($C_i > C_{\text{eq}}$) or $C_i$ | **Exact match in `res_sediment`** using `sed_stlr_co` computed from `d50` at init; zeroes stored size fractions when `sed_ppm > nsed` |
| 8:2.2.3 Settled sediment mass | $M_{\text{settled}} = (C_i - C_f)V / 10^6$ | **Implicit difference** (`wbody%sed` updated directly from new `sed_ppm * wbody%flo / 1000000.`) |

Reservoir and wetland sediment records are selected via [`sed` in `reservoir.res`](../../../introduction-1/reservoirs/reservoir.res/sed.md) (`res_dat%sed`) and [`sed` in `wetland.wet`](../../../introduction-1/wetlands/wetland.wet/sed.md) (`wet_dat%sed`), pointing to [`sediment.res`](../../../introduction-1/reservoirs/sediment.res/README.md). [`res_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_read.f90#L139-L149) and [`wet_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L95-L106) compute `sed_stlr_co = exp(-0.184 * d50)` at initialization, and [`cal_parm_select.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L833-L836) recomputes `sed_stlr_co` if reservoir `d50` is calibrated. Two additional `sediment.res` inputs—[`sed_stl`](../../../introduction-1/reservoirs/sediment.res/sed_stl.md) (`sed_stlr`) and [`stl_vel`](../../../introduction-1/reservoirs/sediment.res/stl_vel.md) (`velsetlr`)—are stored in [`reservoir_data_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/reservoir_data_module.f90#L104-L105) and accepted by calibration in [`cal_parm_select.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L844-L849), but neither is read by `res_sediment` or any other simulation routine.

When `wbody%flo >= 1.e-6` m³, [`res_sediment.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_sediment.f90#L29-L31) evaluates total concentration and floors it at `1.e-6` mg/L (lines [`res_sediment.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_sediment.f90#L32-L37) compute `sil_ppm` and `cla_ppm` the same way, though neither enters settling or outflow):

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

Because [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L161) calls `res_sediment` before release and atmospheric/seepage losses are subtracted from `res(jres)%flo`, whereas [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L100-L193) deducts seepage and release before calling `res_sediment` at [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L208), $V$ equals pre-release storage in reservoirs and post-release storage in wetlands. Reservoirs using a `ctbl_*` release table ([`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L162-L166)) skip `res_sediment`. The resulting `sed_ppm` drives [sediment outflow](sediment-outflow.md).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Initial suspended concentration $C_i$ | `sed_ppm` (floored at `1.e-6`) | `1000000. * wbody%sed / wbody%flo` in `res_sediment` (mg/L) |
| Pre-settling sediment mass $M$ | `wbody%sed` at entry | Stored mass before settling update (metric tons) |
| Water volume $V$ | `wbody%flo` | Pre-loss reservoir volume or post-release wetland volume ($\text{m}^3$) |
| Post-settling concentration $C_f$ | Updated `sed_ppm` | Settled toward `nsed` when `sed_ppm > nsed` (mg/L) |
| Equilibrium concentration $C_{\text{eq}}$ | `wbody_prm%sed%nsed` | [`nsed`](../../../introduction-1/reservoirs/sediment.res/nsed.md) in [`sediment.res`](../../../introduction-1/reservoirs/sediment.res/README.md) (mg/L) |
| Median particle diameter $d_{50}$ | `res_prm%sed%d50` / `wet_prm%sed%d50` | [`d50`](../../../introduction-1/reservoirs/sediment.res/d50.md) in `sediment.res` (µm) |
| Exponential decay factor $\exp(-0.184\,d_{50})$ | `wbody_prm%sed_stlr_co` | `exp(-0.184 * d50)` computed in `res_read`, `wet_initial`, and `cal_parm_select` (dimensionless) |
| Settled sediment mass $M_{\text{settled}}$ | Implicit difference in `wbody%sed` | Reduced mass remaining after updating `wbody%sed` (metric tons) |

### Changes from SWAT 2009

SWAT+ retains the SWAT 2009 concentration-decay settling formulation (formerly equations 8:2.2.4–8:2.2.6 and 8:2.2.8) using user-supplied equilibrium concentration (`nsed`) and median particle diameter (`d50`) for both reservoirs and wetlands. The older detention-time and overflow-velocity equations (formerly equations 8:2.2.1–8:2.2.3) do not enter `res_sediment`, and wetland particle diameter is no longer computed from surface soil clay, silt, and sand fractions (formerly equation 8:2.2.7).

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §8:2.2, Eqs. 8:2.2.4–8:2.2.6 and 8:2.2.8. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=563)
