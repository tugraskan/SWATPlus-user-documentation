# Heavy Metal Routing

Heavy metals are trace pollutants that occur in dissolved and particulate forms, often in several valence states. Their solubility depends on the acidity, the oxygen status, and the other substances in the water. A full description of this chemistry needs more information than a watershed model usually has.

SWAT 2009 therefore treated metals as conservative substances. The mass that entered a reach moved downstream with the water, and no reactions were simulated. SWAT+ keeps metals in its list of constituents, but does not route them through main channels.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Metal routing in main channels | Not an equation | **Not implemented**. The channel controller does not pass metal loads downstream. [sd_channel_control3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L359-L368) |
| Pass-through in very short channels | Not an equation | **Direct**. Channels of 0.001 km or shorter forward the incoming metal load. [command.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L405-L407) |
| Metal names | Not an equation | **SWAT+ addition**. The names are read, but no metal database is linked. [constit_db_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/constit_db_read.f90#L48-L52) |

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
| Simulated metals | `cs_db%num_metals`, `cs_db%metals` | [constituents.cs](../../introduction-1/constituents/constituents.cs.md) |
| Export coefficient loads | `exco_hmet(iexco_hmet)%hmet` | [exco\_hmet.exc](../../introduction-1/point-sources-and-inlets/exco_hmet.exc/hmet_ihmet.md) |
| Delivery ratios | `dr_hmet(idr_hmet)%hmet` | [dr\_hmet.del](../../introduction-1/routing-units/dr_hmet.del/hmet_ihmet.md) |
| Channel storage | `ch_water(ich)%hmet`, `ch_benthic(ich)%hmet` | Allocated with zero values |
| Channel outflow | `obcs(icmd)%hd(1)%hmet` | Set only for very short channels |

### Changes from SWAT 2009

SWAT 2009 routed conservative metals from point sources through the channel network. SWAT+ sums and scales metal loads between spatial objects, but its main channels and point sources do not transport them.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, chapter 7:6. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
