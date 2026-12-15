# Degradation

Degradation is the conversion of a compound into less complex forms. A compound in the soil may degrade upon exposure to light (photo degradation), reaction with chemicals present in the soil (chemical degradation) or through use as a substrate for organisms (biodegradation).

The majority of pesticides in use today are organic compounds. Because organic compounds contain carbon, which is used by microbes in biological reactions to produce energy, organic pesticides may be susceptible to microbial degradation. In contrast, pesticides that are inorganic are not susceptible to microbial degradation. Examples of pesticides that will not degrade are lead arsenate, a metallic salt commonly applied in orchards before DDT was invented, and arsenic acid, a compound formerly used to defoliate cotton.

Pesticides vary in their susceptibility to degradation. Compounds with chain structures are easier to break apart than compounds containing aromatic rings or other complex structures. The susceptibility of a pesticide to degradation is quantified by the pesticide's half-life.

The half-life for a pesticide defines the number of days required for a given pesticide concentration to be reduced by one-half. The soil half-life entered for a pesticide is a lumped parameter that includes the net effect of volatilization, photolysis, hydrolysis, biological degradation and chemical reactions in the soil. Because pesticide on foliage degrades more rapidly than pesticide in the soil, SWAT+ allows a different half-life to be defined for foliar degradation.

Pesticide degradation or removal in every soil layer is governed by first-order kinetics:

$$pst_{s,ly,t}=pst_{s,ly,o}\exp\left[-k_{p,soil}\,t\right] \qquad \text{3:3.2.1}$$

where $pst_{s,ly,t}$ is the amount of pesticide in the soil layer at time $t$ (kg pst/ha), $pst_{s,ly,o}$ is the initial amount of pesticide in the soil layer (kg pst/ha), $k_{p,soil}$ is the rate constant for degradation or removal of the pesticide in soil (1/day), and $t$ is the time elapsed since the initial pesticide amount was determined (days). The rate constant is related to the soil half-life as follows:

$$t_{1/2,s}=\frac{0.693}{k_{p,soil}} \qquad \text{3:3.2.2}$$

where $t_{1/2,s}$ is the half-life of the pesticide in the soil (days).

The equation governing pesticide degradation on the foliage of each plant is:

$$pst_{f,t}=pst_{f,o}\exp\left[-k_{p,foliar}\,t\right] \qquad \text{3:3.2.3}$$

where $pst_{f,t}$ is the amount of pesticide on the foliage at time $t$ (kg pst/ha), $pst_{f,o}$ is the initial amount of pesticide on the foliage (kg pst/ha), $k_{p,foliar}$ is the rate constant for degradation or removal of the pesticide on foliage (1/day), and $t$ is the time elapsed since the initial pesticide amount was determined (days). The rate constant is related to the foliar half-life as follows:

$$t_{1/2,f}=\frac{0.693}{k_{p,foliar}} \qquad \text{3:3.2.4}$$

where $t_{1/2,f}$ is the half-life of the pesticide on foliage (days).

SWAT+ advances the pesticide pools in daily steps. For $t = 1$ day, the fraction of the pesticide that survives one day follows from equations 3:3.2.1 to 3:3.2.4:

$$f_{surv}=\exp\left[-\frac{0.693}{t_{1/2}}\right]$$

where $f_{surv}$ is the fraction of the pesticide that remains after one day (dimensionless) and $t_{1/2}$ is the soil or foliar half-life, as appropriate (days). The amount that degrades during the day is $pst_{o}\,(1 - f_{surv})$.

### Temperature adjustment of the half-life

Microbial and chemical degradation rates increase with temperature. When the temperature adjustment is switched on, the entered half-life is taken to be the half-life at 25 °C and is adjusted with a $Q_{10}$ relationship:

$$t_{1/2}(T) = t_{1/2,25}\,Q_{10}^{\,(25-T)/10}$$

where $t_{1/2}(T)$ is the half-life at temperature $T$ (days), $t_{1/2,25}$ is the entered half-life at 25 °C (days), $Q_{10}$ is the factor by which the half-life changes for a 10 °C temperature change (dimensionless, 2.58), and $T$ is the temperature of the soil layer (°C). The survival fraction $f_{surv}$ above is then evaluated with $t_{1/2}(T)$. For foliage, the temperature of the top soil layer stands in for the temperature of the plant surface.

### Formation of daughter pesticides

A parent pesticide can degrade into one or more daughter pesticides (metabolites). The mass of daughter pesticide $d$ formed from the parent mass that degrades in a soil layer, or on the foliage of a plant, during a day is:

$$\Delta pst_{d} = \Delta pst_{p}\,\phi_{d}\,\frac{M_{d}}{M_{p}}$$

where $\Delta pst_{d}$ is the mass of daughter pesticide formed (kg pst/ha), $\Delta pst_{p}$ is the mass of parent pesticide that degraded, $pst_{o}\,(1 - f_{surv})$ (kg pst/ha), $\phi_{d}$ is the fraction of the degraded parent that becomes daughter $d$ in soil or on foliage (dimensionless), $M_{d}$ is the molecular weight of the daughter (g/mol), and $M_{p}$ is the molecular weight of the parent (g/mol). The molecular weight ratio converts the mass of parent to the equivalent mass of daughter. The remainder of the degraded parent mass is not tracked.

### Source Code Implementation

| Process / Equation | Relationship to current SWAT+ code |
| --- | --- |
| 3:3.2.1, 3:3.2.3 | Transformed. The code does not use the exponential with time. It multiplies the layer or plant mass by the daily survival fraction, which is the same equation with $t = 1$ day. |
| 3:3.2.2, 3:3.2.4 | Direct, with the clamps below. The survival fraction is computed once, when the pesticide database is read, from the soil and foliar half-lives. |
| Temperature adjustment | New in SWAT+. Active only when the [exp_sed](../../../introduction-1/basin-1/parameters.bsn/exp_sed.md) switch equals 1. The survival fraction is then recomputed every day for every layer and plant. |
| Daughter pesticide formation | New in SWAT+. The degraded parent mass is multiplied by the fraction and by the molecular weight ratio and added to the daughter's soil layer or plant mass. |

Table 3:3-2: SWAT+ input variables that pertain to pesticide degradation.

| Variable | Definition | Input File |
| --- | --- | --- |
| [hl_soil](../../../introduction-1/databases/pesticide.pes/hl_soil.md) | $t_{1/2,s}$: Half-life of the pesticide in the soil (days) | pesticide.pes |
| [hl_foliage](../../../introduction-1/databases/pesticide.pes/hl_foliage.md) | $t_{1/2,f}$: Half-life of the pesticide on foliage (days) | pesticide.pes |
| [mol_wt](../../../introduction-1/databases/pesticide.pes/mol_wt.md) | $M_{p}$, $M_{d}$: Molecular weight (g/mol) | pesticide.pes |
| [exp_sed](../../../introduction-1/basin-1/parameters.bsn/exp_sed.md) | Switch for the temperature adjustment of the half-life (1 = on) | parameters.bsn |
| [soil_fr](../../../introduction-1/databases/pest_metabolite.pes/soil_fr.md) | $\phi_{d}$: Fraction of degraded soil parent that forms daughter $d$ | pest_metabolite.pes |
| [foliar_fr](../../../introduction-1/databases/pest_metabolite.pes/foliar_fr.md) | $\phi_{d}$: Fraction of degraded foliar parent that forms daughter $d$ | pest_metabolite.pes |

[`pest_parm_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_parm_read.f90#L58-L67) converts each half-life to the daily survival fraction when the pesticide database is read. A half-life of zero or less sets the survival fraction to 0, so the whole pool leaves in one day. This is a fallback, not an error, and no warning is written. The exponential function used here returns 0 for exponents below -80.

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

[`pest_tempdecay_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_tempdecay_module.f90#L24-L37) holds the temperature-adjusted survival fraction. The routine is called without the optional $Q_{10}$ argument by the land-phase degradation, so $Q_{10} = 2.58$. A half-life of zero or less again gives a survival fraction of 0.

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

The soil layers are degraded in [`pest_decay.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_decay.f90#L47-L69). A layer with 10^-12 kg/ha or less is skipped, so it neither degrades nor forms daughters. The daughter mass is added to the daughter's own layer pool in the same call:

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

The foliage of each plant is degraded in [`pest_decay.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_decay.f90#L74-L100), using the temperature of soil layer 1 when the adjustment is on. The daughter mass for each plant is formed from that plant's own degraded mass:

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

Three further points follow from the code. The printed degradation columns `decay_s` and `decay_f` are the gross parent loss, including the part that reappears as daughter mass. A daughter that comes later in the pesticide list than its parent is degraded on the same day it is formed, and one that comes earlier is not degraded until the next day. The daughter name in the metabolite file must match a simulated pesticide; the loop above has no guard for an unmatched name.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $pst_{s,ly}$ (kg/ha) | `cs_soil(j)%ly(l)%pest(k)` | Initialized from the initial soil concentration; see the [overview](README.md) |
| $pst_{f}$ (kg/ha) | `cs_pl(j)%pl_on(ipl)%pest(k)` | Initialized and updated as described in the [overview](README.md) and [wash-off](wash-off.md) |
| $t_{1/2,s}$ (days) | `pestdb(ipest_db)%soil_hlife` | [hl_soil](../../../introduction-1/databases/pesticide.pes/hl_soil.md) |
| $t_{1/2,f}$ (days) | `pestdb(ipest_db)%foliar_hlife` | [hl_foliage](../../../introduction-1/databases/pesticide.pes/hl_foliage.md) |
| $f_{surv}$, soil and foliage | `pestcp(ipest_db)%decay_s`, `pestcp(ipest_db)%decay_f` | Calculated when the pesticide database is read, from the two half-lives |
| $f_{surv}$ with temperature adjustment | `decay_t` | `decay_temp_adjust` function |
| Temperature adjustment switch | `bsn_prm%temp_decay` | [exp_sed](../../../introduction-1/basin-1/parameters.bsn/exp_sed.md); 1 = on, any other value = off |
| $T$ (°C), soil layer | `soil(j)%phys(l)%tmp` | Soil layer temperature, calculated daily; see [soil temperature](../../section-1-climate/chapter-1-1-energy/1-1.3-temperature/1-1.3.3-soil-temperature.md) |
| $T$ (°C), foliage | `soil(j)%phys(1)%tmp` | Temperature of soil layer 1, used as a proxy |
| $Q_{10}$ | `q10_local` | Built-in constant, 2.58 |
| $\Delta pst_{p}$ (kg/ha) | `pst_decay` (soil), `pest_init - pest_end` (foliage) | Calculated |
| $\phi_{d}$, soil | `pestcp(ipest_db)%daughter(imeta)%soil_fr` | [soil_fr](../../../introduction-1/databases/pest_metabolite.pes/soil_fr.md) |
| $\phi_{d}$, foliage | `pestcp(ipest_db)%daughter(imeta)%foliar_fr` | [foliar_fr](../../../introduction-1/databases/pest_metabolite.pes/foliar_fr.md) |
| $M_{d}/M_{p}$ | `mol_wt_rto` | Ratio of the two [mol_wt](../../../introduction-1/databases/pesticide.pes/mol_wt.md) values |
| $\Delta pst_{d}$ (kg/ha) | `metab_decay` (soil), `metab_fol` (foliage) | Calculated |

### Related literature

The first-order foliar and soil degradation equations are those of Leonard et al. (1987), who write them with a half-life and the constant 0.693 (their equations 20 and 21). SWAT+ applies them to each simulated pesticide.

### Changes from SWAT 2009

Equations 3:3.2.1 to 3:3.2.4 are unchanged. The temperature adjustment of the half-life and the formation of daughter pesticides are new in SWAT+. Foliar degradation is applied to each plant separately.
