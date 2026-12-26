"""06 The United States opened, in the same pattern as Canada: the count that lives here stands under the map."""
from q_places_open_common import *
if __name__ == '__main__':
    s = newscreen(); y = Y0; us_ground(s, y)
    s.c.save(); s.c.clipPath(rrect(X, y, W, 900, RADIUS.card), True); us_top(s, y); s.c.restore(); edge(s, y)
    far_states(s, X + 14, y + 228); head(s, 'united_states', y, '66 cities · 2014 to 2026'); count_line(s, 23, 50, 'states', TXT, y + 312); py = y + 324
    for j, k in enumerate(STATES):
        if py + j * ROW > 790: break
        state_line(s, k, py + j * ROW, line=j > 0)
    globe_button(s, py - 58); header(s); finish(s, '06-united-states.png', (742, 789))
