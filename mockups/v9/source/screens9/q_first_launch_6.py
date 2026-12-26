"""First launch 6, the first minute after: home with its one city, then the other eighteen. Home's sticker is not stuck in yet, so the Passport dot is on."""
from q_first_launch_places import *

if __name__ == '__main__':
    s = Screen(); header(s, 'Add cities as you remember them'); y = bars(s, FIRST, [('united_states', '23 states · 1 city', True)])
    y = bars(s, heading(s, y, 'No cities yet', '18 countries'), DAY_ONE[:5]); end(s, '06-places-first-minute.png', dot=2)
