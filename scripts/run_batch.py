from pathlib import Path
import itertools
import subprocess

Path("results").mkdir(exist_ok=True)

template = """* Batch demo
.param AV={av}
.param VINAMP={vinamp}
.param FREQ={freq}

Vin inp 0 SIN(0 {{VINAMP}} {{FREQ}})
E1 out 0 inp 0 {{AV}}
Rload out 0 10k

.control
set filetype=ascii
tran 10u 5m
wrdata results/case_{case}.txt time v(inp) v(out)
quit
.endc

.end
"""

gains = [2, 5, 10]
amps = [0.1, 0.3]
freqs = ["1000"]

case = 1

for g, a, f in itertools.product(gains, amps, freqs):
    net = template.format(av=g, vinamp=a, freq=f, case=case)

    netfile = Path("results") / f"case_{case}.sp"
    with open(netfile, "w") as fobj:
        fobj.write(net)

    subprocess.run(["ngspice", str(netfile)])

    case += 1

