"""Pull a pin 7 and 7b, Add date: the shared sheet, first as it opens, then with 2026 picked. The ball steps back and rises, so that it stays whole above the sheet."""
from q_pull_a_pin_common import *
DATE = dict(cx=603, cy=1032, radius=828, lat0=-9, lon0=137, roll_deg=0)               # its top edge at y 68, Australia above the sheet (566)
PICKED = dict(cx=603, cy=786, radius=582, lat0=-22, lon0=137, roll_deg=0)              # the whole ball, 68 to 456; the sheet starts at 379


def main():
    for cam, year, name in ((DATE, None, '07-add-date'), (PICKED, 2026, '07b-add-date-picked')):
        s = landed(cam); print(name, date_sheet(s, 'Sydney', year=year)); save(s, OUT + name + '.png')


if __name__ == '__main__': main()
