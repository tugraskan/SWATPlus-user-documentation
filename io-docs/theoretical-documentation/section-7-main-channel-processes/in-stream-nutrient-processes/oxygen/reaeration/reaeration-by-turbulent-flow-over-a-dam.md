# Reaeration By Turbulent Flow Over A Dam

Reaeration can occur when water falls over a dam, weir, or other structure in a stream. SWAT 2009 simulated this with a structure command placed wherever flow passes over a structure. SWAT+ does not simulate it; the description below is of the SWAT 2009 method. Its equations are given in the theory report cited below.

The amount of reaeration depends on the oxygen deficit above the structure, which is how far the water is below saturation, and on a reaeration coefficient. The larger the deficit and the coefficient, the more oxygen the water gains in passing over the structure.

Butts and Evans (1983) give a relationship for the reaeration coefficient. It uses the height through which the water falls, the water temperature, a water quality factor, and a dam aeration coefficient.

The water quality factor depends on the condition of the stream:

| Stream condition | Water quality factor |
| --- | --- |
| Clean | 1.80 |
| Slightly polluted | 1.60 |
| Moderately polluted | 1.00 |
| Grossly polluted | 0.65 |

The dam aeration coefficient depends on the type of structure:

| Structure | Dam aeration coefficient |
| --- | --- |
| Flat broad-crested weir | 0.70 to 0.90 |
| Sharp-crested weir with a straight slope face | 1.05 |
| Sharp-crested weir with a vertical face | 0.80 |
| Sluice gates with submerged discharge | 0.05 |

### Model Implementation

SWAT+ does not calculate reaeration at dams, weirs, or other structures, and it reads no input for this method. Weirs used to control reservoir and wetland outflow do not add oxygen.

### Changes from SWAT 2009

- SWAT+ has no structure command and no structure reaeration coefficient, so the SWAT 2009 structure method is not used.

### Related literature

- Butts, T. A., and R. L. Evans. (1983). Small stream channel dam aeration characteristics. *Journal of Environmental Engineering*, 109(3), 555–573.
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:3.5.2.2, equations 7:3.5.10–7:3.5.12, pp. 486–487. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=514)
