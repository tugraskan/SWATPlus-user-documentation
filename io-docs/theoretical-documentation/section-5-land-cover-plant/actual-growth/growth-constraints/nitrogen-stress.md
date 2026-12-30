# Nitrogen Stress

Nitrogen stress is calculated only for plants that do not fix nitrogen. SWAT+ never allows legumes that fix nitrogen to experience nitrogen stress.

### Plant Nitrogen Status

Nitrogen stress is quantified by comparing actual and optimal plant nitrogen levels. It varies nonlinearly between 0.0 at optimal nitrogen content and 1.0 when the nitrogen content of the plant is 50% or less of the optimal value:

$$nstrs = 1 - \frac{\phi_n}{\phi_n + \exp\!\left(3.535 - 0.02597\,\phi_n\right)} \qquad \text{5:3.1.8}$$

where:

- $nstrs$ is the nitrogen stress for a given day.
- $\phi_n$ is the scaling factor for nitrogen stress.

The scaling factor is:

$$\phi_n = 200\,\left(\frac{bio_N}{bio_{N,\text{opt}}} - 0.5\right) \qquad \text{5:3.1.9}$$

where:

- $\phi_n$ is the scaling factor for nitrogen stress.
- $bio_N$ is the actual mass of nitrogen stored in plant material (kg N/ha).
- $bio_{N,\text{opt}}$ is the optimal mass of nitrogen stored in plant material for the current growth stage (kg N/ha).

### Effect of the Day's Uptake

A plant that is short of nitrogen but is meeting its demand today is stressed less. SWAT+ compares the stress from plant nitrogen status with the shortfall in the day's supply and uses the smaller of the two:

$$nstrs_{\text{day}} = \min\!\left(nstrs,\; 1 - \frac{N_{\text{up}}}{N_{\text{dem}}}\right) \qquad \text{5:3.1.10}$$

where:

- $nstrs_{\text{day}}$ is the nitrogen stress applied to the day's growth.
- $nstrs$ is the stress from plant nitrogen status.
- $N_{\text{up}}$ is the nitrogen the plant receives on the day (kg N/ha).
- $N_{\text{dem}}$ is the plant's nitrogen demand for the day (kg N/ha).

A plant that receives all of its demand therefore has no nitrogen stress, even if its total nitrogen content is still below optimal. Demand and uptake are described under [Nitrogen Uptake](../../optimal-growth/nutrient-uptake-by-plants/nitrogen-uptake/README.md).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Stress from nitrogen status | 5:3.1.8, 5:3.1.9 | Same curve, with limits at both ends. |
| Effect of the day's uptake | 5:3.1.10 | New in SWAT+. |

SWAT+ stores one minus the stress, so that 1 means no stress. The curve is evaluated in [`nuts.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nuts.f90#L20-L34). The stress is set to 0 when the scaling factor reaches 99, or when there is no optimal nitrogen mass. A small constant avoids division by zero:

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

The exemption for nitrogen-fixing plants and the effect of the day's uptake are in [`pl_nup.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_nup.f90#L104-L115). The plant nitrogen used in the curve is that of the whole plant, after the day's uptake has been added:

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

A plant with [no demand on the day](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_nup.f90#L63-L65) has no nitrogen stress.

By source reading, the uptake in the ratio is a running total over the plants in a community. In a mixed community, a plant processed later can therefore appear better supplied than it is.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $nstrs$ | One minus the result of `nuts` | Calculated in `nuts` |
| $\phi_n$ | `uu` (first assignment) | Calculated in `nuts` |
| $bio_N$ | `pl_mass(j)%tot(ipl)%n` | Nitrogen in the whole plant |
| $bio_{N,\text{opt}}$ | `un2(ipl)` | Calculated in `pl_nupd` |
| $nstrs_{\text{day}}$ | `1 - pcom(j)%plstr(ipl)%strsn` | Calculated in `pl_nup` |
| $N_{\text{up}}$ | `nplnt(j)` | Uptake and fixation on the day |
| $N_{\text{dem}}$ | `uno3d(ipl)` | Calculated in `pl_nupd`, limited in `pl_biomass_gro` |

Plants are treated as nitrogen fixers when [nfix\_co](../../../../introduction-1/databases/plants.plt/nfix_co.md) in `plants.plt` is greater than zero.

### Changes from SWAT 2009

- The stress is reduced when the day's uptake meets most or all of the day's demand.
- The exemption follows the plant's nitrogen fixation coefficient, not its plant category.

### Related literature

- Neitsch, S.L., Arnold, J.G., Kiniry, J.R., and Williams, J.R. 2011. Soil and Water Assessment Tool Theoretical Documentation, Version 2009. Texas Water Resources Institute Technical Report No. 406, Texas A&M University System. §5:3.1.3, equations 5:3.1.6–5:3.1.7, pp. 348–349. [PDF](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=374)
