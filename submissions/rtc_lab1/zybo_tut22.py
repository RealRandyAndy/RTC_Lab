# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021

@author: Net
$list 170
$comment read button state and output on leds and console
"""

import time

from zybo_hw import LED_REGISTER, PMOD_REGISTER, get_buttons, open_core


#  TODO: 1) instead of sliders, read button state and output values on console and on leds
#
def set_leds(core, led_config, buttons):
    core.set_u32(LED_REGISTER, led_config | (buttons & 0xF))


print('Press the buttons to mirror them on the LEDs. Press Ctrl+C to stop.')
with open_core() as core:
    previous_leds = core.get_u32(LED_REGISTER)
    led_config = previous_leds & ~0xF
    previous_pmod = core.get_u32(PMOD_REGISTER)
    pmod_config = previous_pmod & ~0x1FF
    previous_buttons = None
    try:
        while True:
            buttons = get_buttons(core)
            if buttons != previous_buttons:
                core.set_u32(PMOD_REGISTER, pmod_config | buttons)
                set_leds(core, led_config, buttons)
                print('Buttons and LEDs: {:04b}'.format(buttons))
                previous_buttons = buttons
            time.sleep(0.02)
    except KeyboardInterrupt:
        pass
    finally:
        core.set_u32(LED_REGISTER, previous_leds)
        core.set_u32(PMOD_REGISTER, previous_pmod)
