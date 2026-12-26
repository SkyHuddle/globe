"""14 A city tapped: its sheet, on the country's own piece of the map. The visits are pills; a pill opens the date sheet."""
from q_places_open_common import *

UP = 17                                                      # the list has moved up, so that the pressed row stands clear of the sheet
if __name__ == '__main__':
    s, y, b, py, P = uk_page(UK, up=UP); under_header(s); header(s); fade_bottom(s, 762, 789)
    j = [q['name'] for q in UK].index('Edinburgh'); q = UK[j]; assert q['years'] == [2016]; dim(s); pressed_row(s, q, py + j * ROW)
    city_sheet(s, q, 'united_kingdom', own=lambda r: not (r[:, 0].max() < -5.3 and r[:, 1].max() < 55.5))      # Northern Ireland would lie under the pills
    save(s, OUT + '14-place-sheet.png')
