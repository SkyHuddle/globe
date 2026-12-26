"""03 Australia opened, a minute after Sydney was added: one region, so it is already unfolded. It has no date yet, so "Latest first" keeps it in the
last group, under "No date yet", as on 11; the list has scrolled there and ends with it."""
from q_places_open_common import *
from q_places_list_common import heading, AIR, BLOCK, latest
if __name__ == '__main__':
    C_ = tile_cities('australia'); s = newscreen(); last = latest()[-1]; bar(s, last, Y0); y = Y0 + BAR_H + AIR; heading(s, y, 'No date yet', '1 country'); y += BLOCK; up = 12; B = 389 + 138 + 8 - up
    region_page(s, 'australia', y, box=(30, 88, 340, 334), h=372 - up, been=('NS',), facts='1 city', ends=(346 - up, 370 - up), bottom=B)
    count_line(s, 1, 8, 'states and territories', TXT, y + 377 - up)
    globe_button(s, y + 389 - up); e = region_open(s, 'australia', 'NS', y + 389 - up, C_, (244, 48, 344, 128)); print(last, 'region ends', e, 'card', y, y + B)
    header(s); finish(s, '03-australia.png', (776, 789))
