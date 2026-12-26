"""First launch 6, the first minute after: home with its one city, then the other eighteen. Home's sticker is not stuck in yet, so the Passport dot is on."""
from y_first_launch_places import *

if __name__ == '__main__':
    s = Screen(); header(s, 'Add cities as you remember them'); y = bars(s, LIST, [('united_states', '23 states · 1 city', True)])
    y = bars(s, heading(s, y, 'No cities yet', '18 countries'), DAY_ONE[:6]); end(s, '06-places-first-minute.png', dot=2)
