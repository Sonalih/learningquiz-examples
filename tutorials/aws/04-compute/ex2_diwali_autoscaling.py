"""Session 4, The Diwali Rush: one server vs an Auto Scaling group, in 5-minute steps.

Example numbers: one server handles 400 orders a minute and a new server needs
5 minutes to boot. Target tracking keeps servers about 60% busy: the spare 40%
absorbs the rise while new servers are still booting.
"""
import math

PER_SERVER = 400
TARGET = 0.60
BOOT_MINUTES = 5
MIN_SERVERS, MAX_SERVERS = 2, 20
STEP = 5

# Orders per minute every 10 minutes from 6:00 p.m. (example data); the 5-minute points in between are averaged
every10 = [300, 500, 900, 1600, 2600, 3800, 4600, 4800, 4400, 3200, 1800, 900, 500]
load = []
for a, b in zip(every10, every10[1:]):
    load += [a, (a + b) // 2]
load.append(every10[-1])

servers, starting = MIN_SERVERS, []
dropped_one = dropped_asg = 0
print(f"{'time':7} {'orders/min':>10} {'1 server':>12} {'auto scaling':>14} {'servers':>8}")
for i, orders in enumerate(load):
    minute = i * STEP
    servers += sum(1 for ready in starting if ready <= minute)
    starting = [ready for ready in starting if ready > minute]

    one = max(0, orders - PER_SERVER)
    asg = max(0, orders - servers * PER_SERVER)
    dropped_one += one * STEP
    dropped_asg += asg * STEP
    t = f"{6 + minute // 60}:{minute % 60:02d}pm"
    print(f"{t:7} {orders:>10} {('drops ' + str(one)) if one else 'OK':>12} "
          f"{('drops ' + str(asg)) if asg else 'OK':>14} {servers:>8}")

    wanted = min(MAX_SERVERS, max(MIN_SERVERS, math.ceil(orders / (PER_SERVER * TARGET))))
    if wanted > servers + len(starting):  # scale out: these servers are ready in BOOT_MINUTES
        starting += [minute + BOOT_MINUTES] * (wanted - servers - len(starting))
    elif wanted < servers:  # scale in after the rush
        servers = wanted

print(f"Orders lost over the evening: 1 server {dropped_one:,}, auto scaling {dropped_asg:,}")
print(f"Peak: {max(load)} orders/min needs {math.ceil(max(load) / PER_SERVER)} servers at 100%, "
      f"auto scaling ran up to {MAX_SERVERS} and back down to {servers}")
