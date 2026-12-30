# Aeration Stress

Roots need air as well as water, so too much soil water also limits growth. When the water in the soil profile exceeds field capacity, the filled fraction of the pore space above field capacity is:

$$s = \frac{SW - FC}{SAT - FC} \qquad \text{5:3.1.2}$$

where:

- $s$ is the filled fraction of the pore space between field capacity and saturation.
- $SW$ is the water content of the soil profile (mm H<sub>2</sub>O).
- $FC$ is the profile water content at field capacity (mm H<sub>2</sub>O).
- $SAT$ is the profile water content at saturation (mm H<sub>2</sub>O).

Each plant has a threshold fraction that it tolerates. The excess above the threshold is scaled from zero to 100:

$$x = 100\,\frac{s - fr_{\text{air}}}{1 - fr_{\text{air}}} \qquad \text{5:3.1.3}$$

where:

- $x$ is the scaled excess water.
- $s$ is the filled fraction of the pore space between field capacity and saturation.
- $fr_{\text{air}}$ is the plant's aeration threshold fraction.

When $x$ is greater than zero, the aeration stress is:

$$astrs = \frac{x}{x + \exp\left(2.9014 - 0.03867\,x\right)} \qquad \text{5:3.1.4}$$

where:

- $astrs$ is the aeration stress for a given day.
- $x$ is the scaled excess water.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Aeration stress | 5:3.1.2–5:3.1.4 | New in SWAT+. |

SWAT+ stores the stress as one minus its value, so that 1 means no stress. It is calculated for each plant in `pl_waterup`.

Aeration stress uses the water in the whole profile before the day's uptake, in [`pl_waterup.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_waterup.f90#L82-L90). The denominator of the scaled excess is written as 1.0001 minus the threshold, which avoids division by zero:

```fortran
      if (soil(j)%sw > soil(j)%sumfc) then
        satco = (soil(j)%sw - soil(j)%sumfc) / (soil(j)%sumul - soil(j)%sumfc)
        scparm = 100. * (satco - pldb(idp)%aeration) / (1.0001 - pldb(idp)%aeration)
        if (scparm > 0.) then
          pcom(j)%plstr(ipl)%strsa = 1. - (scparm / (scparm + Exp(2.9014 - .03867 * scparm)))
        else
          pcom(j)%plstr(ipl)%strsa = 1.
        end if
      end if
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $s$ | `satco` | Calculated in `pl_waterup` |
| $SW$, $FC$, $SAT$ | `soil(j)%sw`, `%sumfc`, `%sumul` | Profile totals |
| $x$ | `scparm` | Calculated in `pl_waterup` |
| $fr_{\text{air}}$ | `pldb(idp)%aeration` | [aeration](../../../../introduction-1/databases/plants.plt/untitled-4.md) in `plants.plt` |
| $astrs$ | `1 - pcom(j)%plstr(ipl)%strsa` | Calculated in `pl_waterup` |

### Changes from SWAT 2009

- Aeration stress is new.

### Related literature

- Neitsch, S.L., Arnold, J.G., Kiniry, J.R., and Williams, J.R. 2011. Soil and Water Assessment Tool Theoretical Documentation, Version 2009. Texas Water Resources Institute Technical Report No. 406, Texas A&M University System. Water stress is in §5:3.1.1; the report has no aeration stress, p. 347. [PDF](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=373)
