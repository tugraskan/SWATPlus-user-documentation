# Wash-off

A portion of the pesticide on plant foliage may be washed off during rain events. The fraction washed off is a function of plant morphology, pesticide solubility, and the timing and intensity of the rainfall event. Wash-off occurs on days when precipitation reaches 2.54 mm (0.1 in).

The amount of pesticide washing off plant foliage during a precipitation event on a given day is calculated:

$$pst_{f,wsh}=fr_{wsh}\times pst_f \qquad \text{3:3.1.1}$$

where $pst_{f,wsh}$ is the amount of pesticide on foliage that is washed off the plant and onto the soil surface on a given day ($\text{kg pst/ha}$), $fr_{wsh}$ is the wash-off fraction for the pesticide (dimensionless), and $pst_f$ is the amount of pesticide on the foliage ($\text{kg pst/ha}$). The wash-off fraction represents the portion of the pesticide on the foliage that is dislodgable. The washed-off pesticide is added to the surface soil layer and removed from the foliage.

### Source Code Implementation

**Classification: Direct implementation.** The equation is applied once per pesticide and per plant species in the HRU plant community, and the washed-off mass is transferred to the first soil layer. The dispatch condition and the transfer are not part of the equation above.

| Process / Equation | Relationship to current SWAT+ code |
| --- | --- |
| 3:3.1.1 | Implemented directly for each plant; the result is also capped at the foliar amount |
| Rain threshold | Wash-off is called only when daily precipitation is at least 2.54 mm |

The [daily HRU control routine](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L512) calls the wash-off routine only on days that reach the threshold:

```fortran
if (w%precip >= 2.54) call pest_washp
```

The [wash-off routine](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_washp.f90#L26-L40) loops over pesticides and then over plants:

```fortran
do k = 1, cs_db%num_pests
  ipest_db = cs_db%pest_num(k)
  !! adjust foliar pesticide for wash off
  do ipl = 1, pcom(j)%npl
    if (cs_pl(j)%pl_on(ipl)%pest(k) >= 0.) then
      if (ipest_db > 0) then
        pest_soil = pestdb(ipest_db)%washoff * cs_pl(j)%pl_on(ipl)%pest(k)
        if (pest_soil > cs_pl(j)%pl_on(ipl)%pest(k)) pest_soil = cs_pl(j)%pl_on(ipl)%pest(k)
        cs_soil(j)%ly(1)%pest(k) = cs_soil(j)%ly(1)%pest(k) + pest_soil
        cs_pl(j)%pl_on(ipl)%pest(k) = cs_pl(j)%pl_on(ipl)%pest(k) - pest_soil
        hpestb_d(j)%pest(k)%wash = pest_soil
      end if
    end if
  end do
end do
```

The cap on `pest_soil` has no effect when the wash-off fraction is between 0 and 1, and it limits the transfer to the foliar amount if a fraction above 1 is entered. The `>= 0.` test is true for any non-negative foliar amount. The routine returns early when no pesticides are simulated. The daily wash-off diagnostic is assigned (`=`) rather than accumulated, so on an HRU with several plants it holds only the value for the last plant processed (source reading, not confirmed by a model run).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Wash-off fraction $fr_{wsh}$ | `pestdb(ipest_db)%washoff` | Input: [frac_wash](../../../introduction-1/databases/pesticide.pes/frac_wash.md) in `pesticide.pes` |
| Foliar pesticide $pst_f$ | `cs_pl(j)%pl_on(ipl)%pest(k)` | Calculated state; updated by application, [degradation](degradation.md) and uptake |
| Washed-off amount $pst_{f,wsh}$ | `pest_soil` | Calculated result |
| Receiving soil pool | `cs_soil(j)%ly(1)%pest(k)` | Surface soil layer pesticide mass |
| Precipitation test | `w%precip >= 2.54` | Daily weather; threshold built into the code |

### Changes from SWAT 2009

Equation 3:3.1.1 and its variable are unchanged. SWAT+ applies it separately to each plant species in the HRU plant community and gives the threshold as a built-in constant (2.54 mm).

### Related literature

[Leonard and Wauchope (1980)](../../references.md) describe the pesticide submodel on which this foliar wash-off treatment is based. [Love et al. (2011)](https://doi.org/10.1016/j.scitotenv.2011.05.007) give the same equation, with $fr_{wsh}$ as the wash-off fraction.
