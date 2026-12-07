# Muskingum Routing Method

The Muskingum routing method models storage within a reach as a linear combination of prism storage (steady-flow volume proportional to outflow) and wedge storage (transient flood-wave storage proportional to the difference between inflow and outflow) (Chow et al., 1988; Overton, 1966; Cunge, 1969).

![Figure 7:1-3: Prism and wedge storages in a reach segment (After Chow et al., 1988)](../../../.gitbook/assets/a1.jpg)

Total stored volume $V_{\text{stored}}$ is parameterized by a storage time constant $K$ and a dimensionless weighting factor $X$ ($0 \le X \le 0.5$):

$$V_{\text{stored}} = 3600 \, K \left[ X \, q_{\text{in}} + (1 - X) \, q_{\text{out}} \right]$$

where $V_{\text{stored}}$ is reach water storage ($\text{m}^3$), $K$ is the storage time constant ($\text{hr}$), $X$ is the inflow-outflow weighting factor ($0$ for reservoir-like storage attenuation, $0.5$ for pure translation), $q_{\text{in}}$ is inflow rate ($\text{m}^3/\text{s}$), and $q_{\text{out}}$ is outflow rate ($\text{m}^3/\text{s}$).

Combining this storage relationship with the discrete continuity equation over routing step $\Delta t$ yields the Muskingum outflow equation:

$$V_{\text{out},2} = C_1 \, V_{\text{in},2} + C_2 \, V_{\text{in},1} + C_3 \, V_{\text{out},1}$$

where $V_{\text{out},2}$ is outflow volume in the current step ($\text{m}^3$), $V_{\text{in},2}$ is inflow volume in the current step ($\text{m}^3$), $V_{\text{in},1}$ is previous-step inflow volume ($\text{m}^3$), and $V_{\text{out},1}$ is previous-step outflow volume ($\text{m}^3$).

The routing coefficients $C_1$, $C_2$, and $C_3$ are:

$$C_1 = \frac{\Delta t - 2 K X}{2 K (1 - X) + \Delta t}$$

$$C_2 = \frac{\Delta t + 2 K X}{2 K (1 - X) + \Delta t}$$

$$C_3 = \frac{2 K (1 - X) - \Delta t}{2 K (1 - X) + \Delta t}$$

where $\Delta t$ is the substep duration ($\text{hr}$), $K$ is the storage time constant ($\text{hr}$), and $X$ is the weighting factor, subject to $C_1 + C_2 + C_3 = 1$.

To estimate $K$ across both high-flow and low-flow regimes, SWAT+ computes a weighted average of reach travel times at bankfull depth and $0.1$ bankfull depth:

$$K = m_1 \, TT_{\text{bf}} + m_2 \, TT_{0.1\text{bf}}$$

where $K$ is the storage time constant ($\text{hr}$), $m_1$ and $m_2$ are normalized calibration weights summing to $1$, $TT_{\text{bf}}$ is travel time at bankfull depth ($\text{hr}$), and $TT_{0.1\text{bf}}$ is travel time at $0.1$ bankfull depth ($\text{hr}$).

To prevent negative coefficients and numerical oscillation, the routing interval must not exceed $\Delta t_{\max} = 2 K (1 - X)$; whenever the model time step exceeds $\Delta t_{\max}$, the day is subdivided into substeps.

### Source Code Implementation

All Muskingum parameters ($K$, substep count `substeps`, and normalized `c1`, `c2`, `c3`) are precomputed once per channel during initialization in [`sd_hydsed_init.f90#L156-L205`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L156-L205). Weighting coefficients normalize `bsn_prm%msk_co1` and `bsn_prm%msk_co2` (defaults `0.75` and `0.25`, with `msk_x = 0.20`, in [`basin_prm_default.f90#L25-L28`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/basin_prm_default.f90#L25-L28)); `c1` is clamped non-negative (`max(0., ...)`), and all three coefficients are divided by `sumc = c1 + c2 + c3`.

```fortran
        rh = a / p
        vel = Qman(1., rh, sd_ch(i)%chn, sd_ch(i)%chs)
        celerity = vel * 5. / 3.
        if (i_dep == 1) then
          !! 0.1*bankfull storage discharge coef
          sd_ch(i)%stor_dis_01bf = sd_ch(i)%chl / (3.6 * celerity)
        else
          !! bankfull storage discharge coef
          sd_ch(i)%stor_dis_bf = sd_ch(i)%chl / (3.6 * celerity)
        end if
      end do
        
      !! Compute storage time constant for reach (msk_co1 + msk_co2 = 1.)
      msk1 = bsn_prm%msk_co1 / (bsn_prm%msk_co1 + bsn_prm%msk_co2)
      msk2 = bsn_prm%msk_co2 / (bsn_prm%msk_co1 + bsn_prm%msk_co2)
      xkm = sd_ch(i)%stor_dis_bf * msk1 + sd_ch(i)%stor_dis_01bf * msk2
      
      !! Muskingum numerical stability -Jaehak Jeong, 2011
      detmax = 2.* xkm * (1.- bsn_prm%msk_x)
      det = time%dtm / 60.      !hours
      sd_ch(i)%msk%substeps = 1
      
      !! Discretize time interval to meet the stability criterion 
      if (det > detmax) then
        sd_ch(i)%msk%substeps = Int(det / detmax) + 1
      end if
      if (bsn_cc%rte == 0 .and. time%step <= 1) then
        sd_ch(i)%msk%substeps = 1
      end if
      sd_ch(i)%msk%nsteps = time%step * sd_ch(i)%msk%substeps
              
        !! initial inflow-outflow
        if (sd_ch(i)%msk%nsteps > 0) then
          sd_ch(i)%in1_vol = rcurv%flo_rate / (86400. / sd_ch(i)%msk%nsteps)
          sd_ch(i)%out1_vol = rcurv%flo_rate / (86400. / sd_ch(i)%msk%nsteps)
        end if
        
        !! compute coefficients
        det = det / sd_ch(i)%msk%substeps
        denom = 2. * xkm * (1. - bsn_prm%msk_x) + det
        sd_ch(i)%msk%c1 = (det - 2. * xkm * bsn_prm%msk_x) / denom
        sd_ch(i)%msk%c1 = Max(0., sd_ch(i)%msk%c1)
        sd_ch(i)%msk%c2 = (det + 2. * xkm * bsn_prm%msk_x) / denom
        sd_ch(i)%msk%c3 = (2. * xkm * (1. - bsn_prm%msk_x) - det) / denom
        !! c1+c2+c3 must equal 1
        sumc = sd_ch(i)%msk%c1 + sd_ch(i)%msk%c2 + sd_ch(i)%msk%c3
        sd_ch(i)%msk%c1 = sd_ch(i)%msk%c1 / sumc
        sd_ch(i)%msk%c2 = sd_ch(i)%msk%c2 / sumc
        sd_ch(i)%msk%c3 = sd_ch(i)%msk%c3 / sumc

```

At runtime inside [`ch_rtmusk.f90#L101-L162`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L101-L162), SWAT+ loops `irtstep = 1, substeps`. Note that line 119 overwrites the multi-substep inflow calculation from lines 111–116 with `inflo = ob(icmd)%tsin(irtstep) / substeps`. If `tot_stor%flo < 1.e-6`, memory states `in1_vol` and `out1_vol` are zeroed ([`ch_rtmusk.f90#L133-L137`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L133-L137)); otherwise `outflo` is bounded between `0.` and `tot_stor%flo` ([`ch_rtmusk.f90#L143-L144`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L143-L144)).

```fortran
          tot_stor(jrch) = tot_stor(jrch) + rto * ht1
        end if    ! ht1%flo > 1.e-6
        
        !! interpolate rating curve using inflow rates
        icha = jrch
        inflo_rate = inflo / 86400.
        call rcurv_interp_flo (icha, inflo_rate)
        ch_rcurv(jrch)%in2 = rcurv
        
        !! if no water in channel - skip routing and set rating curves to zero
        if (tot_stor(jrch)%flo < 1.e-6) then
          ch_rcurv(jrch)%in1 = rcz
          ch_rcurv(jrch)%out1 = rcz
          sd_ch(jrch)%in1_vol = 0.
          sd_ch(jrch)%out1_vol = 0.
        else
          if (bsn_cc%rte == 1) then
          !! Muskingum flood routing method
            outflo = sd_ch(jrch)%msk%c1 * inflo + sd_ch(jrch)%msk%c2 * sd_ch(jrch)%in1_vol +     &
                                                sd_ch(jrch)%msk%c3 * sd_ch(jrch)%out1_vol
            outflo = Min (outflo, tot_stor(jrch)%flo)
            outflo = Max (outflo, 0.)
               
            !! save inflow/outflow volumes for next time step (and day) for Muskingum
            sd_ch(jrch)%in1_vol = inflo
            sd_ch(jrch)%out1_vol = outflo
          else

```

| Input | How SWAT+ uses it |
| --- | --- |
| [`rte_cha`](../../../introduction-1/basin-1/codes.bsn/rte_cha.md) | Set to `1` to select Muskingum routing in `ch_rtmusk` |
| [`msk_co1`](../../../introduction-1/basin-1/parameters.bsn/msk_co1.md) | Normalized weight on bankfull travel time when computing $K$ |
| [`msk_co2`](../../../introduction-1/basin-1/parameters.bsn/msk_co2.md) | Normalized weight on $0.1$ bankfull travel time when computing $K$ |
| [`msk_x`](../../../introduction-1/basin-1/parameters.bsn/msk_x.md) | Weighting factor $X$ balancing inflow and outflow in wedge storage |
| [`len`](../../../introduction-1/channels/hyd-sed-lte.cha/len.md) | Reach length determining rating-curve travel times |
| [`slp`](../../../introduction-1/channels/hyd-sed-lte.cha/slp.md) | Channel slope governing velocity and travel times |
| [`mann`](../../../introduction-1/channels/hyd-sed-lte.cha/mann.md) | Manning's $n$ governing velocity and travel times |
| [`wd`](../../../introduction-1/channels/hyd-sed-lte.cha/wd.md) | Top bankfull width defining hydraulic radius and storage |
| [`dp`](../../../introduction-1/channels/hyd-sed-lte.cha/dp.md) | Bankfull depth anchoring $TT_{\text{bf}}$ and $TT_{0.1\text{bf}}$ |
| [`side_slp`](../../../introduction-1/channels/hyd-sed-lte.cha/side_slp.md) | Side slope used in trapezoidal cross-section area/perimeter |
