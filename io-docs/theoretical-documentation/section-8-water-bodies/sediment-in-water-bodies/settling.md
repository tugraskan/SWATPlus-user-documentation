# Water-Body Sediment Settling

When the suspended concentration exceeds the configured reference concentration, a settling factor is applied to the excess concentration.

$$C_{\rm after}=\max(C_{\rm ref}, C_{\rm ref}+f_s(C_{\rm before}-C_{\rm ref}))$$

where $C$ is sediment concentration in the model's concentration units and $f_s$ is the configured settling factor. The relation applies only when concentration exceeds the reference.

### Source Code Implementation

[res_sediment](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_sediment.f90#L29-L53) calculates the pre-settling concentration, applies the excess-concentration factor and updates total suspended sediment mass. In the settling branch the particle-size masses are reset. The routing calculation uses total suspended mass.
