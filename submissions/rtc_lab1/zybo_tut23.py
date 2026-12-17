# -*- coding: utf-8 -*-
"""
Created on Thu Mar 11 23:20:19 2021

@author: Net
$list 180
$comment  matplotlib demo - display image - X11 output on ZYBO
"""

import argparse
import time
from pathlib import Path

from zybo_hw import get_buttons, open_core


#  TODO:  add a function to plot the image, when a ZYBO button is pressed
#
def plot_on_press(image_path, output_path):
    import matplotlib

    matplotlib.use('Agg' if output_path else 'TkAgg')
    from matplotlib import image, pyplot

    pixels = image.imread(str(image_path))
    print('Image type: {}, shape: {}'.format(pixels.dtype, pixels.shape))
    print('Press a Zybo button to plot the image. Press Ctrl+C to stop.')
    with open_core() as core:
        previous = get_buttons(core)
        while True:
            current = get_buttons(core)
            if current & ~previous:
                break
            previous = current
            time.sleep(0.02)

    figure, axes = pyplot.subplots()
    axes.imshow(pixels)
    axes.set_axis_off()
    if output_path:
        figure.savefig(str(output_path), bbox_inches='tight')
        print('Saved plot to {}'.format(output_path.resolve()))
    else:
        pyplot.show()
    pyplot.close(figure)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Plot the supplied image on a Zybo button press.')
    parser.add_argument('--image', type=Path, default=Path(__file__).with_name('python_logo.png'))
    parser.add_argument('--output', type=Path, help='Save a PNG without an X11 display.')
    args = parser.parse_args()
    try:
        plot_on_press(args.image, args.output)
    except KeyboardInterrupt:
        pass
