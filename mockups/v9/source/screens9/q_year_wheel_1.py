"""1 Opening: the bar has faded, the ball has risen a little and the wheel has come up under it. It opens on today."""
from q_year_wheel_common import *
def words(s): line(s, [('Turn the wheel, or press play', 1)], over='Your years')
if __name__ == '__main__': s = today(words); done(s, '01-opening.png')
