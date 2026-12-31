# Environmental and Tillage Factors

The daily decay rates of the five-pool carbon model (Zhang et al., 2013) are scaled by soil moisture, temperature, oxygen and tillage. The combined factor is used on [Sub-model Description](sub-model-description.md).

Within each active soil layer ($T > 0\,^\circ\text{C}$ and water held above the wilting point), daily organic matter decay is scaled by four environmental modifiers: soil moisture ($\gamma_{\text{sw}}$), soil temperature ($\gamma_{\text{tmp}}$), oxygen availability with depth ($\gamma_{\text{ox}}$), and tillage acceleration ($\gamma_{\text{till}}$).

Two soil moisture options are supported. Under the standard SWAT moisture function, $\gamma_{\text{sw}}$ increases nonlinearly with soil water content; under the CENTURY moisture/aeration option, $\gamma_{\text{sw}} = w_{1}\,w_{2}$ combines a saturation-normalized water stress factor $w_{1}$ and a pore-space aeration factor $w_{2}$:

$$w_{1} = \left(1 + 4\left(1 - x_{1}\right)\right)x_{1}^{4}, \qquad w_{2} = 0.5 + \frac{0.5\,x_{2}}{x_{2} + \exp(-20\,x_{2})} \qquad \text{3:5.1.11}$$

where:

* $w_{1}$ is the moisture control function (dimensionless),
* $w_{2}$ is the air-filled pore aeration factor (dimensionless),
* $x_{1}$ is the scaled soil water (dimensionless): it rises from $0$ to $0.4$ as water content goes from zero to the wilting point, from $0.4$ to $1$ between the wilting point and field capacity, and stays at $1$ above field capacity, and
* $x_{2}$ is the scaled air-filled porosity (dimensionless): $0.2\,v/0.1$ when the air-filled fraction $v$ is below $0.1$, and rising from $0.2$ toward $1$ as $v$ approaches the total porosity.

Three soil temperature modifier formulations are supported: the SWAT exponential function, the generalized cardinal beta temperature curve using minimum ($T_{n}$), optimum ($T_{\text{opt}}$), and maximum ($T_{x}$) temperatures, and the SWAT-N temperature equation:

$$\gamma_{\text{tmp}} = \begin{cases} \dfrac{T}{T + \exp(5.058 - 0.2504\,T)}, & \text{option 1, } T \le 35\,^\circ\text{C} \\[8pt] \dfrac{(T - T_{n})^{q}\,(T_{x} - T)}{(T_{\text{opt}} - T_{n})^{q}\,(T_{x} - T_{\text{opt}})}, & \text{option 2, } q = \dfrac{T_{n} - T_{\text{opt}}}{T_{\text{opt}} - T_{x}} \\[8pt] 0.9\,\dfrac{T}{T + \exp(9.93 - 0.312\,T)} + 0.1, & \text{option 3} \end{cases} \qquad \text{3:5.1.12}$$

where:

* $\gamma_{\text{tmp}}$ is the soil temperature factor (dimensionless),
* $T$ is the soil layer temperature ($^\circ\text{C}$),
* $T_{n}$, $T_{\text{opt}}$, and $T_{x}$ are the cardinal minimum, optimum, and maximum microbial temperatures ($^\circ\text{C}$), and
* $q$ is the cardinal beta shape exponent (dimensionless).

For option 1 above $35\,^\circ\text{C}$, $\gamma_{\text{tmp}}$ declines linearly to zero at $60\,^\circ\text{C}$. Option 2 is zero at or below $T_{n}$ and at or above $T_{x}$.

Oxygen attenuation decreases biological activity with soil depth $z_{\text{mid}}$ ($\text{mm}$), tillage enhancement $\gamma_{\text{till}}$ scales activity after cultivation, and all factors combine multiplicatively:

$$\gamma_{\text{ox}} = 1 - \frac{0.8\,z_{\text{mid}}}{z_{\text{mid}} + \exp(18.40961 - 0.023683632\,z_{\text{mid}})} \qquad \text{3:5.1.13}$$

where:

* $\gamma_{\text{ox}}$ is the depth oxygen availability factor (dimensionless), and
* $z_{\text{mid}}$ is the soil layer midpoint depth ($\text{mm}$).

$$c_{s} = 0.9\,\gamma_{\text{ox}}\,\gamma_{\text{till}}\,\sqrt{\gamma_{\text{tmp}}\,\gamma_{\text{sw}}} \qquad \text{3:5.1.14}$$

where:

* $c_{s}$ is the combined daily environmental decay scalar (dimensionless),
* $\gamma_{\text{ox}}$ is the depth oxygen availability factor (dimensionless),
* $\gamma_{\text{till}}$ is the tillage acceleration factor (dimensionless; $1.6$ within tilled depth under DSSAT timing or $1 + f_{\text{till}}$ under cumulative tillage intensity),
* $\gamma_{\text{tmp}}$ is the soil temperature factor (dimensionless), and
* $\gamma_{\text{sw}}$ is the soil moisture factor (dimensionless).

When soil water conditions satisfy the denitrification threshold, nitrate denitrification is evaluated next as described in [Denitrification](../chapter-3-1-nitrogen/3-1.4-denitrification.md).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Environmental & tillage controls | 3:5.1.11–3:5.1.14 | Active (`cswat == 2`). Evaluates [`watf`](../../../introduction-1/carbon/carbon.bsn/watf.md) (`1` or `2`), [`tmpf`](../../../introduction-1/carbon/carbon.bsn/tmpf.md) (`1`, `2` via `fcgd`, or `3`), depth `ox`, [`idc\_till`](../../../introduction-1/basin-1/codes.bsn/idc_till.md) (`1` or `3`; `2` and `4` are empty stubs), and caps combined `cs` at `15.`; see known implementation issues below. |

Soil water, tillage, temperature, oxygen, and combined environmental modifiers are computed per active soil layer in [`cbn_zhang2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cbn_zhang2.f90#L341-L429):

[`cbn_zhang2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cbn_zhang2.f90#L341-L429)

```fortran
          if (org_con%watf == 1) then
            if (wc - soil(j)%phys(k)%wpmm < 0.) then
              org_con%sut = .1 * (soil(j)%phys(k)%st /soil(j)%phys(k)%wpmm) ** 2
            else
              org_con%sut = .1 + .9 * sqrt(soil(j)%phys(k)%st / soil(j)%phys(k)%fc)
            end if
            org_con%sut = min(1., org_con%sut)
            org_con%sut = max(.05, org_con%sut)
          endif

          if (org_con%watf == 2) then
            svoid = soil(j)%phys(k)%por * (1.0 - (wc / (soil(j)%phys(k)%ul + soil(j)%phys(k)%wpmm)))
            if (wc <= soil(j)%phys(k)%wpmm) then
              xx1 = 0.4 * (wc / soil(j)%phys(k)%wpmm)
            elseif (wc <= fc) then
              xx1 = 0.4 + 0.6 * ((wc - soil(j)%phys(k)%wpmm)/(fc - soil(j)%phys(k)%wpmm))
            else
              xx1 = 1.0
            endif
            if (svoid >= 0.1) then
              xx2 = 0.2 + 0.8 * ((svoid - 0.1)/(soil(j)%phys(k)%por - .1))
            else
              xx2 = 0.2 * (svoid/0.1)
            endif
            w1 = (1.0 + 4.0 * (1.0 - xx1)) * xx1**4
            w2 = 0.5 + 0.5 * (xx2/(xx2 + exp(-20 * xx2)))
            org_con%sut = w1 * w2
          endif


          !compute tillage factor (till_eff) from armen
          org_con%till_eff = 1.0

          select case (bsn_cc%idc_till)

            case(1)
              !calculate tillage factor using dssat
              if (tillage_switch(j) .eq. 1 .and. tillage_days(j) .le. till_eff_days) then
                if (k == 1) then
                  org_con%till_eff = 1.6
                else
                  if (soil(j)%phys(k)%d .le. tillage_depth(j)) then
                    org_con%till_eff = 1.6
                  else if (soil(j)%phys(k-1)%d .lt. tillage_depth(j)) then
                    org_con%till_eff = 1.0 + 0.6 * (tillage_depth(j) - soil(j)%phys(k-1)%d) / (soil(j)%phys(k)%d - soil(j)%phys(k-1)%d)
                  end if
                end if
              else
                org_con%till_eff = 1.0
              end if

            case(2)
              ! place holder for epic method to compute till_eff

            case(3)
              ! This case uses the tillagf factor developed by Armen 16 January 2008 and is determined
              ! in the subroutine mgt_tillagef subroutine prior to running this subroutine.
              org_con%till_eff = 1. + soil(j)%ly(k)%tillagef

            case(4)
              ! place holder for dndc method

          end select

          !!compute soil temperature factor - when sol_tep is larger than 35, cdg is negative?
          if (org_con%tmpf == 1) then
            if(stemp <= 35.) then
              org_con%cdg = stemp /(stemp + exp(5.058 - .2504*stemp))
            elseif (soil(j)%phys(k)%tmp <= 60.) then
              org_con%cdg = 1.0 - 0.04*(stemp - 35.)
            else
              org_con%cdg = 0.0
            endif
          endif

          if (org_con%tmpf == 2) then
            org_con%cdg = fcgd(stemp)
          endif

          if (org_con%tmpf == 3) then
            org_con%cdg = 0.9 * (stemp/(stemp + exp(9.93 - 0.312 * stemp))) + 0.1
          endif

          mid_depth = (soil(j)%phys(kk)%d + soil(j)%phys(kk-1)%d)  / 2.0

          org_con%ox = 1. - 0.8 * mid_depth / (mid_depth + exp(18.40961 - 0.023683632 * mid_depth))

          !! compute combined factor
          org_con%cs = min(15., sqrt(org_con%cdg * org_con%sut) * 0.9* org_con%ox * org_con%till_eff)
```

Temperature option 2 evaluates the cardinal beta function in [`fcgd.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/fcgd.f90#L21-L27):

[`fcgd.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/fcgd.f90#L21-L27)

```fortran
      if (xx <= tn .or. xx >= tx) then
        fcgd = 0.
        return
      end if
      qq = (tn - top)/(top - tx)
      fcgd = ((xx-tn)**qq)*(tx-xx)/(((top-tn)**qq)*(tx-top))
      if (fcgd < 0.) fcgd = 0.
```

The daily tillage-persistence timer when `bsn_cc%cswat == 2` is updated in [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L146-L159):

[`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L146-L159)

```fortran
      if (bsn_cc%cswat == 2) then
        if (tillage_switch(ihru) .eq. 1) then
          if (tillage_days(ihru) .ge. till_eff_days) then
            ! no more tillage effect from last tillage.
            tillage_switch(ihru) = 0
            tillage_days(ihru) = 0
            do ly = 1,soil(j)%nly
              soil(j)%ly(ly)%tillagef_tillmix = 0.0
            enddo
          else
            tillage_days(ihru) = tillage_days(ihru) + 1
          end if
        end if
      end if
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\gamma_{\text{sw}}$, $w_{1}$, $w_{2}$, $x_{1}$, $x_{2}$ | `org_con%sut`, `w1`, `w2`, `xx1`, `xx2` | Soil moisture factor (`watf = 1` or `2`) in `cbn_zhang2` |
| $\gamma_{\text{tmp}}$, $T$, $T_{n}$, $T_{\text{opt}}$, $T_{x}$, $q$ | `org_con%cdg`, `stemp`, `org_con%tn`, `%top`, `%tx`, `qq` | Soil temperature factor (`tmpf = 1`, `2` via `fcgd`, or `3`) using [`tn`](../../../introduction-1/carbon/carbon.bsn/tn.md), [`top`](../../../introduction-1/carbon/carbon.bsn/top.md), and [`tx`](../../../introduction-1/carbon/carbon.bsn/tx.md) |
| $\gamma_{\text{ox}}$, $z_{\text{mid}}$, $\gamma_{\text{till}}$, $c_{s}$ | `org_con%ox`, `mid_depth`, `org_con%till_eff`, `org_con%cs` | Depth oxygen, tillage, and combined environmental scalar (capped at `15.`) |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (2)</summary>

* **Two tillage options do nothing:** `idc_till` values `2` and `4` are empty placeholders in [`cbn_zhang2.f90#L374-L403`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cbn_zhang2.f90#L374-L403), which leave `org_con%till_eff = 1.0` without a warning (from source reading).
* **Surface layer uses the second layer's depth:** For `k == 1`, [`cbn_zhang2.f90#L318-L320`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cbn_zhang2.f90#L318-L320) sets `kk = 2`, so `mid_depth` ([`cbn_zhang2.f90#L424`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cbn_zhang2.f90#L424)) and the oxygen factor use layer 2 rather than layer 1 (from source reading).

</details>

### Changes from SWAT 2009

* SWAT 2009 combined temperature, moisture and aeration as a product raised to the power $0.67$ (SWAT 2009 Eq. 3:5.1.1c). The five-pool model multiplies the square root of the temperature and moisture factors by oxygen and tillage factors.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §3:5.1, Eqs. 3:5.1.1a–3:5.1.1c, pp. 239–240. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=263)
* Zhang, X., R. C. Izaurralde, J. G. Arnold, J. R. Williams, and R. Srinivasan. (2013). Modifying the Soil and Water Assessment Tool to simulate cropland carbon flux: Model development and initial evaluation. *Science of the Total Environment*, 463–464, 810–822. [DOI](https://doi.org/10.1016/j.scitotenv.2013.06.056)
