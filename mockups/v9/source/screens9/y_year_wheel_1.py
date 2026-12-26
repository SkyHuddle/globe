"""1 Opening: the clock pressed, a third of a second later. The bar has faded out first, then the wheel came up; the globe has not moved yet. It opens on today."""
from y_year_wheel_common import *


def main():
    s = map_home(globe_screen); a = s.snapshot()[..., :3]; s.blit(np.maximum(sink(a, 436, 574), np.uint8([11, 12, 14])), 0, 0)
    wheel(s, 12, slots()); put(s, 'Your years', 201, LINE - 22, 'headline', WHITE, 'center'); put(s, 'Turn the wheel, or press play', 201, LINE + 2, 'caption', T.rgba(WHITE, .86), 'center')
    play(s); closer(s); done(s, '01-opening.png')
main()
