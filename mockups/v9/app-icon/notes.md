# App icon (A): the passport cover's ball

- `icon-1024.png`: 1024 x 1024, full square, no rounded corners, no transparency, as the App Store wants it. iOS cuts the corners itself.
- `icon-preview.png`: with the iOS corners at 180, 120 and 60 px, on a dark and a light wallpaper, and beside the passport cover.

It is the icon you approved; the two pictures match to within normal rounding.

## How it is built
Script: `/home/user/v2/screens9/q_icon_1.py`. The ball is drawn by the same function that draws the ball on the cover (`p4_00_cover.globe4`, used by `q_kit_cover.py`), with the cover's colours and the same order of belts. If the ball's drawing on the cover changes, run this script and the icon follows.
Four things differ on purpose, because an icon is seen very small:
- four belts, not five: Africa's thin orange belt would be a hair at 60 px
- the belts' heights are made for the eye; on the cover they show the real share of the 19 countries
- wider lines (34 of 1024) and no straight line down the middle; the two curved lines stay apart at the poles
- no gold, no cloth and no light on the ball: iOS adds its own light

Sizes: ball radius 372, ground from #3A4CD6 at the top to #2230A2 at the foot, lines #2B3ABB.

## For the newest iOS: a layered "glass" version (not made)
iOS 26 and later can build the icon from layers and add the glass, shine and shadow itself. It would need:
1. **Background layer:** the cobalt fade alone, full square.
2. **Ball layer:** the four belts alone on transparent, as vector shapes, with the lines cut out so that the cobalt shows through. No shadow or shine drawn in. If wanted, the lines can be a layer of their own.
3. **The other looks:** dark (a deep navy ground, same belts), clear and tinted (the belts in four steps of grey, light to dark, so that they stay apart without colour).
These are put together in Apple's Icon Composer on a Mac and must be judged there; the dark, clear and tinted looks are not drawn yet.

After the outside check: the icon is drawn four times as large and reduced, so no hair of coral is left where a line meets the ball's edge.
