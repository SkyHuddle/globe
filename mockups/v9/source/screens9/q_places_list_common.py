"""The Places list screens of the BEST round: the v7 list, on tiles without arrows."""
from w_places_list_common import *
from q_places_common import *
import q_places_common as Q, q_places_regions
from y_places_list_common import header, heading, by_year, many, HEAD, BLOCK, AIR, LIST



def _air(k=.04):
    """A little more room after a figure that ends in 1 ("1 country", "1 of 8"): its straight stem makes the usual space look closed. In kit.text's own layout, so that measuring
    and drawing agree. Belongs in u_kit (asked for in out/v9/_requests/s-places.md); once it is there, `airy` is set and this does nothing."""
    import re, importlib; KT = importlib.import_module('kit.text')
    if getattr(KT, 'airy', False): return
    was = KT._layout; at = re.compile(r'(?<!\d\d\d)1 (?=[a-z])')
    def layout(txt, f, tnum):
        ids, xs, w = was(txt, f, tnum)
        for m in at.finditer(txt): xs = [v + k * (i >= m.end()) for i, v in enumerate(xs)]; w += k
        return ids, xs, w
    KT._layout, KT.airy = layout, True
_air()


def blocks(s, groups, y=LIST, facts=None, first_count=True):
    for n, (words, col, L) in enumerate(groups):
        y += AIR if n else 0
        if y > 780: break
        heading(s, y, words, many(len(L), 'country', 'countries') if n or first_count else None, col); y += BLOCK
        for c in L:
            if y > 790: break
            bar(s, c, y, facts and facts(c)); y += BAR_H + GAP
        y -= GAP
    return y


def done(s, name, f=(752, 789)): fade_bottom(s, *f); chrome(s, 1); save(s, OUT + name)
