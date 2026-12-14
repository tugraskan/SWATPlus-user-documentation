# 1:3.2 Maximum Half-Hour Rainfall

Maximum half-hour rainfall is required by SWAT+ for peak runoff-rate calculations, rainfall erosivity, urban storm runoff, and sub-daily storm disaggregation. A representative monthly maximum half-hour rainfall fraction is computed from observed extreme half-hour rainfall statistics ([1:3.2.1 Monthly Maximum Half-Hour Rain](1-3.2.1-monthly-maximum-half-hour-rain.md)), and a daily maximum half-hour rainfall fraction is generated on each day from a triangular distribution ([1:3.2.2 Daily Maximum Half-Hour Rain Value](1-3.2.2-daily-maximum-half-hour-rain-value.md)). See **Source Code Implementation** below for SWAT+ routines and parameters.

### Source Code Implementation

The monthly fraction is set up at the start of the simulation. As each weather generator station is read, including its record length and monthly extreme half-hour rainfall, the initialization routine is called for that station in [cli_wgnread.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_wgnread.f90#L90-L105):

```fortran
      do iwgn = 1, db_mx%wgnsta
        read (114,*,iostat=eof) wgn_n(iwgn), wgn(iwgn)%lat, wgn(iwgn)%long, wgn(iwgn)%elev, wgn(iwgn)%rain_yrs
        if (eof < 0) exit
        read (114,*,iostat=eof) header
        if (eof < 0) exit
        do mo = 1, 12
          read (114,*,iostat=eof) wgn(iwgn)%tmpmx(mo), wgn(iwgn)%tmpmn(mo), wgn(iwgn)%tmpstdmx(mo),             &
              wgn(iwgn)%tmpstdmn(mo), wgn(iwgn)%pcpmm(mo), wgn(iwgn)%pcpstd(mo), wgn(iwgn)%pcpskw(mo),          &
              wgn(iwgn)%pr_wd(mo), wgn(iwgn)%pr_ww(mo), wgn(iwgn)%pcpd(mo), wgn(iwgn)%rainhmx(mo),              &
              wgn(iwgn)%solarav(mo), wgn(iwgn)%dewpt(mo), wgn(iwgn)%windav(mo)
        end do

        !! initialize weather generator parameters
        call cli_initwgn(iwgn)
        if (eof < 0) exit
      end do
```

The monthly calculation is described in [1:3.2.1](1-3.2.1-monthly-maximum-half-hour-rain.md), and the daily draw in [1:3.2.2](1-3.2.2-daily-maximum-half-hour-rain-value.md). The daily value is used by the peak runoff rate when `sed_det = 1` ([ero_pkq.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_pkq.f90#L43-L48)), rainfall erosivity ([ero_eiusle.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_eiusle.f90#L53-L57)), urban wash-off ([hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L134)), and sub-daily storm disaggregation ([cli_pgenhr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_pgenhr.f90#L76)).
