# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021 

@author: Net
$list 153
$comment Access the buzzer
"""

import time

from zybo_hw import BUZZER_REGISTER, open_bridge, open_core, read_profiler, ticks_to_us

#  TODO: 1) print out the buzzer frequency
#
#
toggle_intervals = []
with open_bridge() as bridge, open_core() as core:
    previous = core.get_u32(BUZZER_REGISTER)
    # Bits 1:0 select software control. Bit 4 drives the buzzer signal.
    software_control = (previous & ~0x13) | 1
    try:
        core.set_u32(BUZZER_REGISTER, software_control)
        read_profiler(bridge)
        for toggle in range(1000):
            time.sleep(0.001)
            signal = 0x10 if toggle % 2 == 0 else 0
            core.set_u32(BUZZER_REGISTER, software_control | signal)
            toggle_intervals.append(ticks_to_us(read_profiler(bridge)))
    finally:
        core.set_u32(BUZZER_REGISTER, previous)

mean_period_us = 2 * sum(toggle_intervals) / len(toggle_intervals)
if mean_period_us <= 0:
    raise SystemExit('The profiler reported a zero buzzer period.')
print('Mean full period: {:.2f} us'.format(mean_period_us))
print('Buzzer frequency from timed software toggles: {:.2f} Hz'.format(
    1000000 / mean_period_us
))
