# Heavy Metal Routing

Heavy metals are trace pollutants whose dissolved and particulate forms can span multiple valence states. Because solubility and redox speciation depend on complex aquatic chemistry, simplified watershed-scale formulations treat heavy metals as conservative mass-balance tracers transported with water without simulating in-stream kinetic transformations.

### Source Code Implementation

**Classification: Not implemented in routed main channels — constituent array allocated and passed through only on zero-length channels and delivery ratios.**

[`constit_db_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/constit_db_read.f90#L48-L52) reads the simulated metal count and names from `constituents.cs`, while the database-lookup loop immediately below remains commented out ([`constit_db_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/constit_db_read.f90#L88-L95)):

```fortran
        read (106,*,iostat=eof) cs_db%num_metals
        if (eof < 0) exit
        allocate (cs_db%metals(cs_db%num_metals))
        allocate (cs_db%metals_num(0:cs_db%num_metals), source = 0)
        read (106,*,iostat=eof) (cs_db%metals(i), i = 1, cs_db%num_metals)
```

For channels, [`sd_channel_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_read.f90#L123-L128) allocates zero-initialized `ch_water(ich)%hmet` and `ch_benthic(ich)%hmet` arrays when `cs_db%num_metals > 0`, and initial-file matching is commented out at [`sd_channel_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_read.f90#L251-L256). During daily reach routing, [`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L359-L368) copies routed pesticides, salts, and other constituents to `obcs(icmd)%hd(1)`, omitting `%hmet`, so routed main channels export zero heavy-metal mass:

```fortran
      !! set constituents for routing
      if (cs_db%num_pests > 0) then
        obcs(icmd)%hd(1)%pest = hcs2%pest
      end if
      if (cs_db%num_salts > 0) then !rtb salt
        obcs(icmd)%hd(1)%salt = hcs2%salt
      end if
      if (cs_db%num_cs > 0) then !rtb cs
        obcs(icmd)%hd(1)%cs = hcs2%cs
      end if
```

Only zero-length artificial channels (`sd_ch(isdch)%chl <= 1.e-3` km) forward heavy-metal mass verbatim from incoming constituent hydrographs ([`command.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L405-L407)):

```fortran
                if (cs_db%num_tot > 0 .and. obcs_alloc(icmd).eq.1) then
                  obcs(icmd)%hd(1) = obcs(icmd)%hin(1)
                end if
```

Elsewhere in the network, [`command.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L207-L210) and [`constituent_mass_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/constituent_mass_module.f90#L632-L697) sum and scale `%hmet` across object connections, [`exco_read_hmet.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/exco_read_hmet.f90#L84-L92) sets export-coefficient outflows, and [`constit_hyd_mult.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/constit_hyd_mult.f90#L29-L32) scales delivery-ratio outflows. Point-source `recall` dispatch resets `obcs(icmd)%hd(1)` and calls only salt and constituent routines without loading any metal recall file ([`command.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L354-L356)), and legacy `met1`–`met3` fields on channel output structs ([`channel_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/channel_module.f90#L162-L164)) remain unused.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Simulated metal list | `cs_db%num_metals`, `cs_db%metals` | [constituents.cs](../../introduction-1/constituents/constituents.cs.md) |
| Export-coefficient metal load | `exco_hmet(iexco_hmet)%hmet` | [exco_hmet.exc](../../introduction-1/point-sources-and-inlets/exco_hmet.exc/hmet_ihmet.md) |
| Delivery-ratio metal multiplier | `dr_hmet(idr_hmet)%hmet` | [dr_hmet.del](../../introduction-1/routing-units/dr_hmet.del/hmet_ihmet.md) |
| Channel metal storage pools | `ch_water(ich)%hmet`, `ch_benthic(ich)%hmet` | Allocated `0.` in `sd_channel_read`; initial lookup commented out |
| Channel outflow metal load | `obcs(icmd)%hd(1)%hmet` | Forwarded verbatim only when `chl <= 1.e-3` km; omitted in `sd_channel_control3` |
| Legacy metal output fields | `met1`, `met2`, `met3` | Unused fields in `channel_module` (`0.`) |

### Changes from SWAT 2009

SWAT 2009 described conservative heavy-metal routing across main channels with point-source metal inputs ([Neitsch et al., 2011, TR-406, Chapter 7:6](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=517)). In the pinned SWAT+ source, `%hmet` arrays are allocated on constituent hydrographs, export coefficients, and delivery ratios, but routed `chandeg` channels and `recall` objects do not transport heavy-metal loads.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*, TR-406, Chapter 7:6. [References](../references.md)
