# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021

@author: Net
$list 160
$comment Access sliders and pmod - write similar function for buttons
"""

import time

from zybo_hw import INPUT_REGISTER, PMOD_REGISTER, get_buttons, open_core


#  TODO: write a similar function to access the buttons, and also print the button state
#
def get_sliders(core):
    return (core.get_u32(INPUT_REGISTER) >> 4) & 0xF


print('Move the sliders or press a button. Press Ctrl+C to stop.')
with open_core() as core:
    previous_pmod = core.get_u32(PMOD_REGISTER)
    output_config = previous_pmod & ~0x1FF
    previous_inputs = None
    try:
        while True:
            sliders = get_sliders(core)
            buttons = get_buttons(core)
            if (sliders, buttons) != previous_inputs:
                core.set_u32(PMOD_REGISTER, output_config | sliders)
                print('Sliders: {:04b}  Buttons: {:04b}'.format(sliders, buttons))
                previous_inputs = sliders, buttons
            time.sleep(0.05)
    except KeyboardInterrupt:
        pass
    finally:
        core.set_u32(PMOD_REGISTER, previous_pmod)
