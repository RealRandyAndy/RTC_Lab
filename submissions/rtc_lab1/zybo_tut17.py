# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021 

@author: Net
$list 120
$comment Dictionary example with Ip-Cores using RegBlock
"""

import time

from zybo_hw import LED_REGISTER, open_bridge, open_core

# Bridge word 1 is the system time in milliseconds, as in the supplied C demo.
SYSTEM_TIME_REGISTER = 1

with open_bridge() as bridge, open_core() as core:
    ip = {'bridge': bridge, 'core': core}
    # Demonstrate write/read on the documented read/write LED register.
    original = ip['core'].get_u32(LED_REGISTER)
    pattern = (original & ~0xF) | 0x5
    try:
        ip['core'].set_u32(LED_REGISTER, pattern)
        print('LED readback: 0x{:X}'.format(ip['core'].get_u32(LED_REGISTER) & 0xF))
    finally:
        ip['core'].set_u32(LED_REGISTER, original)

    timestamps = [ip['bridge'].get_u32(SYSTEM_TIME_REGISTER)]
    for _ in range(9):
        time.sleep(0.1)
        timestamps.append(ip['bridge'].get_u32(SYSTEM_TIME_REGISTER))

#  TODO: 1) analyze the results of the measurements
#        2) determine the max. and min. delta time
# The mask accounts for rollover of the unsigned 32-bit counter.
deltas = [(current - previous) & 0xFFFFFFFF
          for previous, current in zip(timestamps, timestamps[1:])]
print('System time (ms):', timestamps)
print('Intervals (ms):', deltas)
print('Min: {} ms, max: {} ms'.format(min(deltas), max(deltas)))
print('Requested sleep: 100 ms. Max interval minus requested sleep: {} ms'.format(
    max(deltas) - 100
))
