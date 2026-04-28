* amplificador saturado test base (sin Verilog-A)
.param VINAMP=0.3
.param FREQ=1k
.param AV=10
.param VMAX=5
.param VMIN=-5

Vin inp 0 SIN(0 {VINAMP} {FREQ})
Vref inn 0 0

* Amplificador con ganancia AV usando VCVS
E1 out_lin 0 inp inn {AV}

* Clamp superior
D1 out_lin clamp_hi dclamp
Vclamp_hi clamp_hi 0 {VMAX}

* Clamp inferior  
D2 clamp_lo out_lin dclamp
Vclamp_lo clamp_lo 0 {VMIN}

* Salida
Eout out 0 out_lin 0 1
Rload out 0 10k

.model dclamp D(Ron=1 Roff=1Meg Vfwd=0)

.control
tran 10u 5m
set filetype=ascii
wrdata results/base.txt time v(inp) v(out)
quit
.endc
.end
