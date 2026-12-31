# Degradation

Degradation is the conversion of a compound into less complex forms. A compound in the soil may degrade upon exposure to light (photodegradation), reaction with chemicals present in the soil (chemical degradation), or through use as a substrate for organisms (biodegradation).

The majority of pesticides in use today are organic compounds. Because organic compounds contain carbon, which is used by microbes in biological reactions to produce energy, organic pesticides may be susceptible to microbial degradation. In contrast, pesticides that are inorganic are not susceptible to microbial degradation. Examples of pesticides that will not degrade are lead arsenate, a metallic salt commonly applied in orchards before DDT was invented, and arsenic acid, a compound formerly used to defoliate cotton.

Pesticides vary in their susceptibility to degradation. Compounds with chain structures are easier to break apart than compounds containing aromatic rings or other complex structures. The susceptibility of a pesticide to degradation is quantified by the pesticide's half-life.

The half-life for a pesticide defines the number of days required for a given pesticide concentration to be reduced by one-half. The soil half-life entered for a pesticide is a lumped parameter that includes the net effect of volatilization, photolysis, hydrolysis, biological degradation and chemical reactions in the soil. Because pesticide on foliage degrades more rapidly than pesticide in the soil, SWAT+ allows a different half-life to be defined for foliar degradation.

Pesticide degradation or removal in every soil layer is governed by first-order kinetics:

$$pst_{s,ly,t}=pst_{s,ly,o}\exp\left[-k_{p,soil}\,t\right] \qquad \text{3:3.2.1}$$

where:

* $pst_{s,ly,t}$ is the amount of pesticide in the soil layer at time $t$ (kg pst/ha)
* $pst_{s,ly,o}$ is the initial amount of pesticide in the soil layer (kg pst/ha)
* $k_{p,soil}$ is the rate constant for degradation or removal of the pesticide in soil (1/day)
* $t$ is the time elapsed since the initial pesticide amount was determined (days)

The rate constant is related to the soil half-life as follows:

$$t_{1/2,s}=\frac{0.693}{k_{p,soil}} \qquad \text{3:3.2.2}$$

where:

* $t_{1/2,s}$ is the half-life of the pesticide in the soil (days)
* $k_{p,soil}$ is the rate constant for degradation or removal of the pesticide in soil (1/day)

The equation governing pesticide degradation on the foliage of each plant is:

$$pst_{f,t}=pst_{f,o}\exp\left[-k_{p,foliar}\,t\right] \qquad \text{3:3.2.3}$$

where:

* $pst_{f,t}$ is the amount of pesticide on the foliage at time $t$ (kg pst/ha)
* $pst_{f,o}$ is the initial amount of pesticide on the foliage (kg pst/ha)
* $k_{p,foliar}$ is the rate constant for degradation or removal of the pesticide on foliage (1/day)
* $t$ is the time elapsed since the initial pesticide amount was determined (days)

The rate constant is related to the foliar half-life as follows:

$$t_{1/2,f}=\frac{0.693}{k_{p,foliar}} \qquad \text{3:3.2.4}$$

where:

* $t_{1/2,f}$ is the half-life of the pesticide on foliage (days)
* $k_{p,foliar}$ is the rate constant for degradation or removal of the pesticide on foliage (1/day)

SWAT+ advances the pesticide pools in daily steps. For $t = 1$ day, the fraction of the pesticide that survives one day follows from equations 3:3.2.1 to 3:3.2.4:

$$f_{surv}=\exp\left[-\frac{0.693}{t_{1/2}}\right] \qquad \text{3:3.2.5}$$

where:

* $f_{surv}$ is the fraction of the pesticide that remains after one day (dimensionless)
* $t_{1/2}$ is the soil or foliar half-life, as appropriate (days)

The amount that degrades during the day is $pst_{o}\,(1 - f_{surv})$.

### Temperature adjustment of the half-life

Microbial and chemical degradation rates increase with temperature. When the temperature adjustment is switched on, the entered half-life is taken to be the half-life at 25 °C and is adjusted with a $Q_{10}$ relationship:

$$t_{1/2}(T) = t_{1/2,25}\,Q_{10}^{\,(25-T)/10} \qquad \text{3:3.2.6}$$

where:

* $t_{1/2}(T)$ is the half-life at temperature $T$ (days)
* $t_{1/2,25}$ is the entered half-life at 25 °C (days)
* $Q_{10}$ is the factor by which the half-life changes for a 10 °C temperature change (2.58, dimensionless)
* $T$ is the temperature of the soil layer (°C)

The survival fraction $f_{surv}$ above is then evaluated with $t_{1/2}(T)$. For foliage, the temperature of the top soil layer stands in for the temperature of the plant surface.

### Formation of daughter pesticides

A parent pesticide can degrade into one or more daughter pesticides (metabolites). The mass of daughter pesticide $d$ formed from the parent mass that degrades in a soil layer, or on the foliage of a plant, during a day is:

$$\Delta pst_{d} = \Delta pst_{p}\,\phi_{d}\,\frac{M_{d}}{M_{p}} \qquad \text{3:3.2.7}$$

where:

* $\Delta pst_{d}$ is the mass of daughter pesticide formed (kg pst/ha)
* $\Delta pst_{p}$ is the mass of parent pesticide that degraded, $pst_{o}\,(1 - f_{surv})$ (kg pst/ha)
* $\phi_{d}$ is the fraction of the degraded parent that becomes daughter $d$ in soil or on foliage (dimensionless)
* $M_{d}$ is the molecular weight of the daughter (g/mol)
* $M_{p}$ is the molecular weight of the parent (g/mol)

The molecular weight ratio converts the mass of parent to the equivalent mass of daughter. The remainder of the degraded parent mass is not tracked.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Soil and foliar pesticide degradation | `3:3.2.1`, `3:3.2.3`, `3:3.2.5` | Transformed. SWAT+ evaluates daily decay by multiplying layer or plant mass by the daily survival fraction $f_{surv}$ ($t = 1$ day). |
| Soil and foliar half-life rate constant | `3:3.2.2`, `3:3.2.4` | Direct with zero-half-life fallback. Constant survival fractions `decay_s` and `decay_f` are precomputed when reading `pesticide.pes`; nonpositive half-lives set $f_{surv} = 0$; see known implementation issues below. |
| Temperature adjustment of half-life | 3:3.2.6 | New in SWAT+. Active only when [`exp\_sed`](../../../introduction-1/basin-1/parameters.bsn/exp_sed.md) (`bsn_prm%temp_decay`) equals `1`, recomputing $f_{surv}$ daily per layer and plant using $Q_{10} = 2.58$. |
| Daughter pesticide formation | 3:3.2.7 | New in SWAT+. Multiplies degraded parent mass by the soil or foliar metabolite fraction and daughter-to-parent molecular weight ratio, adding it to the daughter's soil layer or plant pool. |

When reading `pesticide.pes`, [`pest_parm_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_parm_read.f90#L58-L67) precomputes the constant daily survival fractions using `exp_w` (which returns `0.` for arguments below `-80.`). A half-life of zero or less sets the survival fraction to `0.`:

[`pest_parm_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_parm_read.f90#L58-L67)

```fortran
          if (pestdb(ip)%foliar_hlife > 0.) then
            pestcp(ip)%decay_f = exp_w(-.693 / pestdb(ip)%foliar_hlife)
          else
            pestcp(ip)%decay_f = 0.
          endif
          if (pestdb(ip)%soil_hlife > 0.) then
            pestcp(ip)%decay_s = exp_w(-.693 / pestdb(ip)%soil_hlife)
          else
            pestcp(ip)%decay_s = 0.
          endif
```

When temperature adjustment is enabled (`bsn_prm%temp_decay == 1` via [`exp\_sed`](../../../introduction-1/basin-1/parameters.bsn/exp_sed.md)), `pest_decay` calls `decay_temp_adjust` without the optional `q10` argument, so `q10_local = 2.58`; again `hl_25 <= 0.` sets survival to `0.`:

[`pest_tempdecay_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_tempdecay_module.f90#L24-L37)

```fortran
      q10_local = 2.58
      if (present(q10)) q10_local = q10

      if (hl_25 <= 0.) then
        decay_temp_adjust = 0.
        return
      end if

      hl_t = hl_25 * q10_local ** ((25.0 - temp) / 10.0)
      if (hl_t <= 0.) then
        decay_temp_adjust = 0.
      else
        decay_temp_adjust = exp(-0.693 / hl_t)
      end if
```

For each pesticide in the simulation list (`k = 1, cs_db%num_pests`), soil layers with mass above `1.e-12` kg/ha degrade and transfer daughter mass into `cs_soil(j)%ly(l)%pest(ipseq)`:

[`pest_decay.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_decay.f90#L47-L69)

```fortran
          do l = 1, soil(j)%nly
            pest_init = cs_soil(j)%ly(l)%pest(k)
            if (pest_init > 1.e-12) then
              if (bsn_prm%temp_decay == 1) then
                decay_t = decay_temp_adjust(pestdb(ipest_db)%soil_hlife, soil(j)%phys(l)%tmp)
              else
                decay_t = pestcp(ipest_db)%decay_s
              end if
              pest_end = pest_init * decay_t
              cs_soil(j)%ly(l)%pest(k) = pest_end
              pst_decay = (pest_init - pest_end)
              pst_decay_s = pst_decay_s + pst_decay
              !! add decay to daughter pesticides
              do imeta = 1, pestcp(ipest_db)%num_metab
                ipseq = pestcp(ipest_db)%daughter(imeta)%num
                ipdb = cs_db%pest_num(ipseq)
                mol_wt_rto = pestdb(ipdb)%mol_wt / pestdb(ipest_db)%mol_wt
                metab_decay = pst_decay * pestcp(ipest_db)%daughter(imeta)%soil_fr * mol_wt_rto
                hpestb_d(j)%pest(ipseq)%metab_s = hpestb_d(j)%pest(ipseq)%metab_s + metab_decay
                cs_soil(j)%ly(l)%pest(ipseq) = cs_soil(j)%ly(l)%pest(ipseq) + metab_decay
              end do
            end if
          end do
```

Foliar pesticide on each plant degrades using `soil(j)%phys(1)%tmp` when `bsn_prm%temp_decay == 1`, and transfers daughter mass for that plant into `cs_pl(j)%pl_on(ipl)%pest(ipseq)`:

[`pest_decay.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_decay.f90#L74-L100)

```fortran
          do ipl = 1, pcom(j)%npl
            pest_init = cs_pl(j)%pl_on(ipl)%pest(k)
            if (pest_init > 1.e-12) then
              if (bsn_prm%temp_decay == 1) then
                ! Use top-layer soil temperature as surface/foliar proxy in this branch.
                decay_t = decay_temp_adjust(pestdb(ipest_db)%foliar_hlife, soil(j)%phys(1)%tmp)
              else
                decay_t = pestcp(ipest_db)%decay_f
              end if
              pest_end = pest_init * decay_t
              cs_pl(j)%pl_on(ipl)%pest(k) = pest_end
              !! BUG FIX: use += to accumulate foliar decay across plants
              hpestb_d(j)%pest(k)%decay_f = hpestb_d(j)%pest(k)%decay_f + (pest_init - pest_end)
              !! add decay to daughter pesticides
              do imeta = 1, pestcp(ipest_db)%num_metab
                ipseq = pestcp(ipest_db)%daughter(imeta)%num
                ipdb = cs_db%pest_num(ipseq)
                mol_wt_rto = pestdb(ipdb)%mol_wt / pestdb(ipest_db)%mol_wt
                !! BUG FIX: use local metab_fol instead of accumulated hpestb_d%metab_f
                !! Previously, cs_pl was updated with the TOTAL accumulated metab_f,
                !! causing mass duplication for multi-plant HRUs
                metab_fol = (pest_init - pest_end) * pestcp(ipest_db)%daughter(imeta)%foliar_fr * mol_wt_rto
                hpestb_d(j)%pest(ipseq)%metab_f = hpestb_d(j)%pest(ipseq)%metab_f + metab_fol
                cs_pl(j)%pl_on(ipl)%pest(ipseq) = cs_pl(j)%pl_on(ipl)%pest(ipseq) + metab_fol
              end do
            end if
          end do
```

`hpestb_d(j)%pest(k)%decay_s` and `%decay_f` record gross parent loss, including the fraction transferred to daughters.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $pst_{s,ly,o}$, $pst_{s,ly,t}$ | `pest_init`, `pest_end` (`cs_soil(j)%ly(l)%pest(k)`) | Soil layer pesticide mass (`kg/ha`); initialized per [overview](README.md) |
| $pst_{f,o}$, $pst_{f,t}$ | `pest_init`, `pest_end` (`cs_pl(j)%pl_on(ipl)%pest(k)`) | Foliar pesticide mass (`kg/ha`); updated per [overview](README.md) and [wash-off](wash-off.md) |
| $t_{1/2,s}$ | `pestdb(ipest_db)%soil_hlife` | Input: [`hl\_soil`](../../../introduction-1/databases/pesticide.pes/hl_soil.md) in `pesticide.pes` (days) |
| $t_{1/2,f}$ | `pestdb(ipest_db)%foliar_hlife` | Input: [`hl\_foliage`](../../../introduction-1/databases/pesticide.pes/hl_foliage.md) in `pesticide.pes` (days) |
| $k_{p,soil}$, $k_{p,foliar}$, $t$ | `0.693 / hlife`, `t = 1` day | Implicit in daily exponential factor `exp_w(-.693 / hlife)` |
| $f_{surv}$ (static) | `pestcp(ipest_db)%decay_s`, `pestcp(ipest_db)%decay_f` | Precomputed in `pest_parm_read` from `soil_hlife` and `foliar_hlife` |
| $f_{surv}$ (temperature-adjusted), $t_{1/2}(T)$, $t_{1/2,25}$ | `decay_t`, `hl_t`, `hl_25` | Computed daily in `decay_temp_adjust` when `bsn_prm%temp_decay == 1` ([`exp\_sed`](../../../introduction-1/basin-1/parameters.bsn/exp_sed.md)) |
| $Q_{10}$ | `q10_local` | Built-in constant (`2.58`, dimensionless) in `decay_temp_adjust` |
| $T$ (soil, foliage) | `soil(j)%phys(l)%tmp`, `soil(j)%phys(1)%tmp` | Daily soil layer temperature (`deg C`); see [Soil Temperature](../../section-1-climate/chapter-1-1-energy/1-1.3-temperature/1-1.3.3-soil-temperature.md) |
| $\Delta pst_{p}$ | `pst_decay` (soil), `pest_init - pest_end` (foliage) | Degraded parent mass (`kg/ha`) |
| $\phi_{d}$ (soil, foliage) | `pestcp(ipest_db)%daughter(imeta)%soil_fr`, `%foliar_fr` | Input: [`soil\_fr`](../../../introduction-1/databases/pest_metabolite.pes/soil_fr.md) and [`foliar\_fr`](../../../introduction-1/databases/pest_metabolite.pes/foliar_fr.md) in `pest_metabolite.pes` |
| $M_{d}$, $M_{p}$ | `pestdb(ipdb)%mol_wt`, `pestdb(ipest_db)%mol_wt` | Input: [`mol\_wt`](../../../introduction-1/databases/pesticide.pes/mol_wt.md) in `pesticide.pes` (g/mol) |
| $\Delta pst_{d}$ | `metab_decay` (soil), `metab_fol` (foliage) | Daughter mass formed (`kg/ha`) |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (4)</summary>

* **Zero half-life removes the pool:** [`pest_parm_read.f90#L58-L67`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_parm_read.f90#L58-L67) and `decay_temp_adjust` set survival to `0.` without warning for a half-life of zero or less, removing the entire pool in one day rather than disabling decay (from source reading).
* **Half-life calibration has no effect with the default setting:** `proc_db` ([`main.f90.in#L42`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/main.f90.in#L42)) precomputes the survival fractions before `proc_cal` ([`main.f90.in#L121`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/main.f90.in#L121)), and [`cal_parm_select.f90#L642-L648`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L642-L648) changes `foliar_hlife` and `soil_hlife` without recomputing `decay_f` or `decay_s`. Calibrating `pst_foliar_hlife` or `pst_soil_hlife` therefore does not change HRU degradation when `bsn_prm%temp_decay /= 1` (from source reading).
* **Daughter decay depends on list order:** [`pest_decay.f90#L60-L66`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_decay.f90#L60-L66) adds daughter mass in place inside the pesticide loop, so a daughter listed after its parent decays on the day it forms, while an earlier-listed daughter waits until the next day (from source reading).
* **Unmatched daughter name is not checked:** [`pest_metabolite_read.f90#L66-L71`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_metabolite_read.f90#L66-L71) leaves `daughter(imeta)%num = 0` for an unmatched name, and `pest_decay` indexes with `ipseq` without checking `ipseq > 0` or `mol_wt > 0.` (from source reading).

</details>

### Changes from SWAT 2009

* Equations 3:3.2.1 to 3:3.2.4 are unchanged.
* Half-lives can optionally be adjusted for temperature.
* Degraded pesticide can form metabolites.
* Foliar degradation is calculated for each plant in the community.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §3:3.2, Eqs. 3:3.2.1–3:3.2.4, pp. 223–224. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=247)
