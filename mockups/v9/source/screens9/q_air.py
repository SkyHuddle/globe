"""A little more room after a figure that ends in 1 ("1 country", "21 places"): its straight stem makes the usual space look closed. .04 of the type size, no more:
at .10 "1 city" looked pulled apart.
It works inside kit.text's own layout, so that measuring and drawing agree, and leaves years such as 2021 alone. `import q_air` once, anywhere before drawing.
The same rule stands in q_places_list_common.py and q_photos_common.py (whichever comes first sets `airy`, the others then do nothing)."""
import sys, re, importlib
if '/home/user/v2' not in sys.path: sys.path.append('/home/user/v2')
KT = importlib.import_module('kit.text')
if not getattr(KT, 'airy', False):
    _was = KT._layout; _at = re.compile(r'(?<!\d\d\d)1 (?=[a-z])'); K = .04
    def _layout(txt, f, tnum):
        ids, xs, w = _was(txt, f, tnum)
        for m in _at.finditer(txt): xs = [v + K * (i >= m.end()) for i, v in enumerate(xs)]; w += K
        return ids, xs, w
    KT._layout, KT.airy = _layout, True
