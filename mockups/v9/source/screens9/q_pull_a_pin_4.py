"""Pull a pin 4, a new country: a copy, byte for byte, of the Map tab's own screen (made by q_map_tab_5.py). As a check it is also drawn here from this flow's parts."""
from q_pull_a_pin_common import *
import shutil
SRC = '/mnt/project-files/mockups/v9/map-tab/05-sticker-waiting.png'


def main():
    shutil.copyfile(SRC, OUT + '04-new-country.png'); s = landed(); fade_globe(s, 690, 780); news(s); save(s, SCRATCH + 'check-04.png')
    from PIL import Image; a, b = (np.asarray(Image.open(f).convert('RGB')).astype(int) for f in (SRC, SCRATCH + 'check-04.png')); print('largest difference, 0..255:', np.abs(a - b).max(), 'same file:', open(SRC, 'rb').read() == open(OUT + '04-new-country.png', 'rb').read())


if __name__ == '__main__': main()
