# Oxygen Saturation Concentration

The saturation concentration is the most dissolved oxygen that water can hold in equilibrium with the air. It sets how much oxygen a stream can gain by reaeration, because the gain depends on how far the water is below saturation. In general it depends on temperature, dissolved solids, and atmospheric pressure, and colder water holds more oxygen.

The American Public Health Association (1985) relationship gives the saturation concentration from water temperature at 1.00 atm. It has no term for dissolved solids. The equation is shown under [Oxygen Saturation Concentration](../../../section-4-erosion/water-quality-parameters/dissolved-oxygen/oxygen-saturation-concentration.md) in Section 4 as equation 4:5.3.2, and it is the same as equation 7:3.5.3 of SWAT 2009.

### Model Implementation

SWAT+ applies this relationship to each channel with flow, using a [water temperature](../../../section-1-climate/chapter-1-1-energy/1-1.3-temperature/1-1.3.4-water-temperature.md) estimated from the day's average air temperature. A result below 0.000001 mg/L is set to zero.

The saturation value is used only in the reaeration part of the channel [oxygen](README.md) balance. In the current calculations, that balance does not change the dissolved oxygen concentration, so the saturation value has no effect on it.

### Changes from SWAT 2009

- The equation is unchanged.

### Related literature

- American Public Health Association. (1985). *Standard Methods for the Examination of Water and Wastewater* (16th ed.). American Public Health Association.
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:3.5.1, equation 7:3.5.3, pp. 484–485. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=512)
