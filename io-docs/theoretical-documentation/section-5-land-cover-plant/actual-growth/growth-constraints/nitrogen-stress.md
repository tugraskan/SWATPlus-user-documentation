# Nitrogen Stress

Nitrogen stress is evaluated only for non-leguminous plants; crops capable of nitrogen fixation never experience nitrogen limitation in SWAT+. For non-legumes, nitrogen stress compares actual whole-plant nitrogen mass against optimal nitrogen mass at the current growth stage, ranging from $0.0$ when optimal nitrogen is met to $1.0$ when plant nitrogen falls to $50\%$ or less of the optimal target:

$$nstrs = 1 - \frac{\phi_n}{\phi_n + \exp\!\left(3.535 - 0.02597\,\phi_n\right)} \qquad \text{5:3.1.6}$$

$$\phi_n = 200\,\left(\frac{bio_N}{bio_{N,\text{opt}}} - 0.5\right) \qquad \text{5:3.1.7}$$

where $nstrs$ is daily nitrogen stress ($0\text{--}1$), $\phi_n$ is the nitrogen stress scaling factor, $bio_N$ is actual mass of nitrogen stored in plant biomass ($\text{kg N/ha}$), and $bio_{N,\text{opt}}$ is optimal plant nitrogen mass for the current growth stage ($\text{kg N/ha}$).

In SWAT+, nitrogen uptake on the current day can also relax the stress factor: the nitrogen growth satisfaction factor equals the maximum of the nitrogen-status logistic curve ($1 - nstrs$) and the ratio of actual daily nitrogen uptake to daily nitrogen demand.

### Source Code Implementation

**Classification: Modified implementation (`pl_nup` exempts N-fixers and floors `strsn` by daily uptake-to-demand ratio via shared helper `nuts`).**

The shared nutrient-stress helper [`nuts.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nuts.f90#L20-L34) computes satisfaction factor `uu = 1 - nstrs` (or `1 - pstrs` for phosphorus) from Equations 5:3.1.6–5:3.1.7, clamping `uu = 0.` when $\phi \le 0$ and `uu = 1.` when $\phi \ge 99$ or $u_2 \le 10^{-6}$ (with a `0.0001` denominator offset):

```fortran
      uu = 0.

      uu = 200. * (u1 / (u2 + .0001) - .5)

      if (uu <= 0.) then
        uu = 0.
      else
        if (uu < 99.) then
          uu = uu / (uu + Exp(3.535 - .02597 * uu))
        else
          uu = 1.
        endif
      end if

      if (u2 <= 1.e-6) uu = 1.
```

Non-legume dispatch, `nuts` call, and daily uptake-ratio floor (`Max(strsn, nplnt / uno3d)`) execute in [`pl_nup.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_nup.f90#L104-L115):

```fortran
      if (pldb(idp)%nfix_co > 1.e-6) then
        pcom(j)%plstr(ipl)%strsn = 1.
      else
        call nuts (pl_mass(j)%tot(ipl)%n, un2(ipl), pcom(j)%plstr(ipl)%strsn)
        if (uno3d(ipl) > 1.e-5) then
          xx = nplnt(j) / uno3d(ipl)
        else
          xx = 1.
        end if
        pcom(j)%plstr(ipl)%strsn = Max(pcom(j)%plstr(ipl)%strsn, xx)
        pcom(j)%plstr(ipl)%strsn = amin1(pcom(j)%plstr(ipl)%strsn, 1.)
      end if
```

Notice that `pl_nup` calls `nuts` using whole-plant nitrogen `tot(ipl)%n` and total demand `un2(ipl)` rather than above-ground biomass alone, whereas phosphorus stress compares above-ground pools.

Table: SWAT+ nitrogen stress variables in `pl_nup` and `nuts`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $bio_N$, $bio_{N,\text{opt}}$ ($\text{kg N/ha}$) | `pl_mass(j)%tot(ipl)%n`, `un2(ipl)` | Cumulative N mass and optimal target from `pl_nupd` |
| Fixation exemption coefficient | `pldb(idp)%nfix_co` | Zero N stress (`strsn = 1.`) when `> 1.e-6` in [plants.plt](../../../../introduction-1/databases/plants.plt/README.md) |
| $1 - nstrs$ | `pcom(j)%plstr(ipl)%strsn` | Maximum of `nuts` factor and daily `nplnt / uno3d` |

### Related literature

Nitrogen stress scaling and saturation curves (Equations 5:3.1.6–5:3.1.7) follow Neitsch et al. (2011).

### Changes from SWAT 2009

SWAT+ keys the legume exemption on `pldb(idp)%nfix_co > 1.e-6` rather than legume plant category alone and takes the maximum of the biomass-pool N factor and the daily uptake-to-demand ratio `nplnt / uno3d`.
