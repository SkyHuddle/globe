"""3: Countries, at rest. Title and count on one line, nineteen stickers in calm rows, none on another (q_stickers_page holds the places)."""
import q_air                                                 # more air after a figure that ends in 1
from q_passport_common import *
import q_stickers_page as SP
def countries(n=19): s = page8(2); SP.countries(s, n); return s
if __name__ == '__main__': end8(countries(), '03-countries.png')
