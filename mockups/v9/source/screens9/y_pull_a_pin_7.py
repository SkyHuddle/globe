"""Pull a pin 7 and 7b, Add date: the shared sheet, first as it opens with nothing chosen, then with 2026 picked. The globe rides up so Australia stays centred above it."""
from y_pull_a_pin_common import *
from y_pull_a_pin_4 import landed


def main():
    a = landed().snapshot()[..., :3]
    for up, year, name in ((156, None, '07-add-date'), (296, 2026, '07b-add-date-picked')):
        f = np.zeros_like(a); f[:] = (11, 12, 14); f[:2622 - up * 3] = a[up * 3:]; s = Screen(); s.blit(f); s.changed(); scrim(s, 66, 160, up=True)
        print(name, date_sheet(s, 'Sydney', year=year)); save(s, OUT + name + '.png')


if __name__ == '__main__': main()
