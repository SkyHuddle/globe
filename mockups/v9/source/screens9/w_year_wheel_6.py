"""6 Closing: x pressed. The bar and the plus are up (a touch past their place, about to settle), the wheel is a last sliver behind them, the globe is home."""
from w_year_wheel_common import *
LIFT, RISE = 166, -4


def main():
    s = home(); wheel(s, 12, slots(), cy=CY + LIFT, words=-1, shadow=.35, pointer=False)
    bar(s, RISE, icons=1, words=1); done(s, '06-closing.png')
main()
