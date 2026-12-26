"""7 and 7b: the button on the wheel pressed. The share screen is the share flow's own (q_share_screens.share_screen); what lies behind it differs, and the sheet
stops lower, so that the ball it came from stays in sight. 7 stands on the finished picture 04 (run q_year_wheel_4.py first), 7b on the wheel of someone with three countries.
python3 q_year_wheel_7.py [7 | 7b]"""
import sys
from q_year_wheel_common import *
import q_share_screens as SH
_switch, _picture = SH.switch, SH.picture
TOP7 = 232                                                    # the ball's top is at 194, the bold line at 173


def risen(behind, name, picture=None, on=1):
    """behind() gives the wheel screen. picture: another ready picture in v8/share, on: which side of the switch is chosen."""
    SH.overview, SH.chrome, SH.OUTS = behind, (lambda *a, **k: None), OUT
    SH.switch = lambda s, words, _on, *a, **k: _switch(s, words, on, *a, **k)
    SH.picture = lambda s, f, *a, **k: _picture(s, os.path.join(os.path.dirname(f), picture) if picture else f, *a, **k)
    SH.share_screen(1, name, veil=SH.NAVY_VEIL, top=TOP7)      # the wheel stands in navy air, so what lies behind and the sheet are navy, as over the Passport


def screen_04():
    """The Today screen as it is, from its own script's copy without the status bar (the share screen draws that on top)."""
    from PIL import Image
    s = Screen(); a = np.asarray(Image.open(SCRATCH + '04-no-status-bar.png').convert('RGB')).copy(); s.blit(a, 0, 0); s.changed(); return s


def first_week():
    """Someone who has added three countries and nothing else, no name set."""
    ks = [k for _, k in DATED]; s = planet_screen(ks, (), []); counts_row(s, (3, 0, 6)); y, k = DATED[-1]; line(s, [(NAME[k], 1)], over=f'New in {y}')
    dial(s, 2, [(str(y), [CONT[k]]) for y, k in DATED]); closer(s); return s


if __name__ == '__main__':
    if '7b' not in sys.argv[1:]: risen(screen_04, '07-share-this-year.png')
    if '7' not in sys.argv[1:]: risen(first_week, '07b-share-first-week.png', 'picture-first-week.png', 0)
