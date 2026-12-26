# App Store pictures

Six pictures, 1290 x 2796, in store order. `00-store-row.png` shows them small, side by side, as a store page does. No app name or logo appears anywhere. All data is sample data.

## v9 (26 December): what changed
Headlines, their type and the six continent colours are as before. All six are drawn again from the finished v9 screens (new globe, navy Passport, new stickers, new sticker message). The row no longer repeats one layout.

| # | Headline | Ground | The one thing in it | What leaves the frame |
|---|---|---|---|---|
| 1 | Everywhere you've been. | Sunflower | The lit globe, wider than the picture, in front of the phone. The app's own seven markers | The globe at both sides; Mexico lies across the seam into 2 |
| 2 | Every country is a sticker. | Violet | Stickers only, no phone. Costa Rica's tree frog and the new Japan are in the first rows | The last row runs off the foot; Mexico at the left |
| 3 | Stick it in yourself. | Pink | A larger phone, cut at the foot. Australia is held over the page and its empty pink place is in view | The phone, at the foot |
| 4 | Drop a pin. Fill a country. | Green | The app's own ball, close up and without a phone, one large pin on Sydney, Australia filling with pink, and the app's message with its sticker | The ball at both sides and the foot |
| 5 | All 50 states, too. | Orange | The states map, lifted off the page as one die-cut sheet, wider than the phone | Nothing; Alaska, Hawaii and the two codes are loose pieces |
| 6 | Watch your years fill in. | Coral | The year wheel, wider than the picture | The wheel at the foot and both sides |

- **1.** The approved test is kept: the globe is in front of the phone. Drawn behind it, the phone's black frame cut through the west coast and Africa, so that was not used. The screen above the globe is the Map's own lit navy, not black, and the year wheel's button is back.
- **2.** Compared with the test, no head or name is covered now. There the llama, the eagle and the flamingo lost their heads under the sticker above.
- **3.** Differs from the approved row: there the phone was the same size as in 4, 5 and 6, and the sticker hid its own place.
- **5.** Both flaws of the test are gone: no "TEXAS" name sticker, and Texas is in the map, so all 23 states are there as the page says. No row or number is covered, and the sheet keeps clear of the line "First state". Massachusetts and New Jersey have their codes on two small pieces beside them, each on a fine line, as on the page.
- **6.** The close button is drawn, as on the app's screen.

## Still weak
- 1, 5 and 6 still have the phone at the same place and size; what lies over it differs.
- Pictures 1 and 6 both show the Americas.
- The seam sticker depends on the store's gap between pictures. Check on a real page.
- "All 50 states, too" is for the US store only.

## Which script makes which picture
All in `/home/user/v2/screens9/`. If a screen of the app changes, run the picture that shows it, then the row.

| Picture | Script | Screen inside |
|---|---|---|
| 1 | `q_store_1.py` (its globe: `q_store_ball.py`) | the Map, drawn by the app's code without its small globe |
| 2 | `q_store_2b.py` | none |
| 3 | `q_store_3b.py` | `stick-it-in/02` without its small sticker and the paper strip |
| 4 | `q_store_4b.py` | none: the ball, wave and message of `pull-a-pin/03`, drawn larger |
| 5 | `q_store_5b.py` | `passport/05` without its map |
| 6 | `q_store_6b.py` | `year-wheel/03`; the wheel is separate and larger |
| row | `q_store_0b.py` | the six pictures as they are at that moment |

Run 1, 4 and 6 with `flock /tmp/globe.lock` in front. `q_store_2.py` to `q_store_6.py` only point to these now. `q_store_globes.py 4|6` draws the bare screens of 4 and 6.

## Last pass
- **4 is a new composition, without a phone.** v8 and the first v9 row showed `pull-a-pin/03` in a phone, as large as the phones beside it.
- **4:** the wave now ends behind the message. Before, its light looked out under the message as a brown smear.
- Also weak on 4: at this size the pin's shoulder looks a little angular; it is the app's own marker shape, enlarged.
