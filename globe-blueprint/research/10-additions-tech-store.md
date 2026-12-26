# 10. What the new additions need to build and to ship

Researched 26 December 2026. Planning input only. Not legal, tax or accounting advice. No app code was written, and nothing was run on a phone.

**How to read this**

- **[n]** points to the Sources table. A numbered source without another tag means I opened that page today. The page reader often serves a stored copy, days or weeks old. Some pages came back in full, others as an extract. The Sources table says which.
- **[S]** seen only as a search result. **[E 01]**, **[E 07]**, **[E 08]** taken from an earlier file in this folder and not rechecked.
- **[I]** my inference. **[M]** from memory, not checked.
- Laws were read as a tool's summary of the official text with short quotes, not word for word.

---

## Short answer

1. **Nothing in the additions is blocked by a rule I found.** Three need care: photo access, paid widgets, and wording on the store pictures.
2. **The two photo features are very different.** Picking one photo for a sticker needs no permission. Looking through the library needs the photo permission, and only full access gives a complete answer.
3. **"Look in my photos" must stay free, and the app must work without it.** Apple bars paid functionality that depends on granting data access.
4. **Selling one unlock is small in code and larger in paperwork.** The Paid Apps Agreement, bank and tax details must be in place before purchases can be tested in Apple's sandbox or TestFlight, not just before launch.
5. **Decide on the purchase before the first release.** In Texas and Utah, adding a first in-app purchase later is on the list of "significant changes" that bring notice and parental consent for minors.
6. **Charging points towards "trader" in the EU.** That puts an address or P.O. box, a phone number and an email address on the EU product page.
7. **A widget may not contain an in-app purchase or marketing.** A locked widget must be a quiet picture that opens the app, with no price and no buy button.
8. **Australia is not in Natural Earth's light 1:50m state file.** Canada is. Australia has to be cut from the detailed 1:10m file and simplified by us.
9. **Cheapest to build:** share pictures, the sticker photo, the purchase itself. **Costliest:** the photo scan, then large text across every screen, then the video clip.
10. **Settle the data layout first.** Once iCloud sync is live, fields can be added but not changed or removed. Photos make that matter more.

---

## Findings

### 1. Photos

#### (a) "Look in my photos": reading the library

**Permission**

- Fetching items from the library needs the person's permission and the purpose text `NSPhotoLibraryUsageDescription`. Without the text the app crashes [1].
- The prompt offers three choices: allow all, choose some photos, or refuse. It appears once. After that the person changes it in Settings [1].
- Apple advises asking after a direct tap, not at first launch [1]. A "Look in my photos" button fits this exactly [I].
- With only some photos shared, the app sees only those items [1]. The list of places would then be partial. The screen should say so and offer "Choose more photos" [I].
- The older permission calls report "authorized" even when access is partial. Use the `for: .readWrite` versions [1].
- Turn off the automatic repeat prompt for partial access and show the picker from our own button [1].

**Location and date without downloading**

- Confirmed. Apple says library items "contain only metadata" and that the picture itself "might not be stored on the local device". The item has its own `location` and `creationDate` fields [2]. So the scan does not need originals [I, strongly implied].
- Not every photo has a location, and dates carry no time zone before iOS 27.3 [E 01]. For this use a year and month are enough, so the time zone problem matters only around New Year and month ends [I].
- Photos in a shared iCloud library may belong to a partner, and Apple gives no way to tell them apart [E 01]. The "nothing is added until you press Add" step is the right protection [I].
- Read coordinates in the app and match them against the bundled borders and city list. Do not use Apple's place-name lookup, which is limited and needs a connection [E 01].

**What App Review says** [3]

| Rule | What it says | Effect here [I] |
|---|---|---|
| 5.1.1(ii) | "Paid functionality must not be dependent on or require a user to grant access to this data." | The scan must not be one of the paid extras, and no extra may need photo access to work |
| 5.1.1(iii) | Ask only for data "relevant to the core functionality". "Where possible, use the out-of-process picker" instead of full access to Photos | The picker cannot search a whole library. Say that in the review notes |
| 5.1.1(iv) | Respect the person's choice. "Where possible, provide alternative solutions" | Typing and the pin are the alternative. Refusal leads back to them, with no nagging |
| 5.1.2(iv) | No contact database from photos | Not relevant |

**Purpose text.** Apple's own guidance wants one clear sentence that names the feature and gives a concrete example. No marketing. It must be translated wherever the app is [4]. A draft that fits [I]:

> "The app reads the place and date saved in your photos to suggest countries and cities you have visited, such as Japan in 2019."

Say "your photos stay on your phone" on our own screen just before the prompt, not in the purpose text [I].

#### (b) One photo behind each sticker: the system picker

- **No permission needed.** "Apps don't need to request photo library permission", and the picker runs in a separate process. The app "can only read the assets that the user selects" [5]. Apple's 2023 session says the same for SwiftUI's `PhotosPicker` [6].
- **What comes back** is a placeholder that is then loaded as image data or a file. Loading can fail, for example when the photo is in iCloud and there is no connection. Apple's sample shows a progress indicator and an error state [7].
- **Keeping a copy.** Apple tells apps that load a file to "copy them to an app directory and remove them when they're no longer needed" [7]. So our own copy is normal use. I found no Apple rule against keeping it [I].
- **Keep our copy, not a link to the original.** If the person later deletes the photo, the sticker should still have its picture [I].
- **Location travels with the photo.** The picker includes metadata by default, and the person can remove location in its Options menu [6]. We do not need it. Drop all metadata when saving our copy, and never put it in a shared picture [I].
- If someone has already given full access for the scan, the picker still works, but that Options menu is not shown [6].

#### (c) The App Store privacy label

Apple's test: "collect" means sending data off the device so that "you and/or your third-party partners" can access it for longer than needed to answer the request. "Data that is processed only on device is not 'collected'" [8].

| Case | Label [I] |
|---|---|
| Scan reads places and dates on the phone | Not collected |
| Sticker photos stay on the phone | Not collected |
| Photos sync through the person's own iCloud | Not collected by us. Apple says "You are not responsible for disclosing data collected by Apple" [8]. That page names CloudKit in this context but does not discuss a person's private iCloud data directly, so this last step is inference |
| The person shares a picture or a backup file | Their own act through the system. Not collected by us |
| The purchase | We never see payment details [8]. No purchase history is sent to a server of ours |

- "Data Not Collected" still looks right, as in file 07. It stops being right if any crash, analytics or purchase-service kit (RevenueCat, for example) is added [I]. **Use Apple's StoreKit directly.**
- The privacy policy must still describe the photo scan, the kept photo copies, iCloud and the purchase. A policy is required even when nothing is collected [3].

#### (d) Cutting to an outline and keeping it small

- **The cut** is a mask using the country shape we already draw. No artificial intelligence or subject detection is needed [I].
- **Store the photo uncut**, scaled down, plus the crop position. Mask it when drawing. Then a later change to a sticker outline does not ruin saved photos [I].
- **Size.** I found no Apple limit for this use. A proposal: longest side about 1,600 pixels, in HEIC or JPEG, giving very roughly 0.3 to 0.8 MB each [M]. With 100 countries that is about 30 to 80 MB [calculated].
- Load the picture at the reduced size instead of opening the full photo first. A 12-megapixel photo takes about 48 MB of memory when opened [calculated at 4 bytes a pixel]. Apple's Image I/O tools do this [M; the session page I opened did not contain the text].
- **Database.** SwiftData has an external storage option that keeps large data in a file beside the database [9]. An Apple engineer recommended it for large data in June 2026 [10].
- **iCloud.** One CloudKit record may hold at most 1 MB, but attached files ("assets") do not count towards that [11]. SwiftData's iCloud sync uses Core Data's CloudKit machinery [12]. That it turns externally stored photos into assets by itself is [M]. **Test it with a real 2 MB photo on two phones.**
- Synced photos use the person's own iCloud space [E 07]. Tell them, and consider a "sync photos" switch [I].

### 2. A one-time purchase

#### Type and code

- **Type: non-consumable.** Bought once, does not expire [13] [14].
- **One product** unlocks all extras. Its product ID can never be edited or reused, even after deletion [15]. Choose a neutral one, such as `com.<name>.extras`, not one with a price or feature in it [I].
- **StoreKit 2** is the current route:
  - `Transaction.currentEntitlements` lists what the person owns. Refunded or revoked products do not appear in it [16].
  - `Transaction.updates` reports changes while the app runs, such as an approved request [13] [17].
  - Always show the price StoreKit returns, never a typed-in "$9.99", because it differs by country [I, consistent with 18].
- **Ready-made screens.** `ProductView` shows one product with its name, description, price and buy button. It has compact, regular and large styles, and can take a custom style. iOS 17 and later [19]. `StoreView` shows several, and can show a restore button with `.storeButton(.visible, for: .restorePurchases)` [13].
- **Newer than that:** Apple's June 2026 session added nothing specific to one-time purchases, apart from offer codes that can be redeemed for all product types [20]. Offer codes are handy for giving testers or press a free unlock [I].
- Our own price page around a `ProductView` with a custom style is enough [I].

**Rules for the screen** [18]
- Let people use the app before asking for money.
- Show the total price.
- Hide the shop, or explain, when purchases are not allowed on the phone.
- Do not imitate Apple's confirmation sheet.
- "Restore purchase" belongs on the page, and Settings is a common second place.

**Restore.** The guidelines require "a restore mechanism" [3]. In normal use nobody needs it, because a reinstalled app gets its purchases on first launch. The button calls `AppStore.sync()`, which asks for the Apple Account password, so only call it on a tap [21].

#### Edge cases to design

| Case | What happens | What the app does [I] |
|---|---|---|
| **Ask to Buy** (a child asks a parent) | The purchase returns "pending". If it is approved, the result arrives later through `Transaction.updates` [17]. If declined, the app hears nothing [22] | Say "Waiting for approval", unlock nothing, never show an error |
| **Bank check or other delay** | Same pending state [17] | Same |
| **Refund** | Apple decides, not us. The product disappears from the owned list [16]. Under its agreement Apple may refund within 90 days on request, and the developer repays the price [23] | Lock the extras again but **delete nothing**. Existing sticker photos stay stored and come back on re-purchase |
| **Family Sharing ends** | Access should stop at once [24] | Same as refund |
| **No connection** | StoreKit keeps purchase information on the phone up to date [21] | Extras keep working offline. Test it |

#### Family Sharing

- Allowed for non-consumables. It covers up to five other family members. The Account Holder or an App Manager turns it on, and **it can never be turned off** [25] [24].
- Apple says to tell buyers when a product can be shared [24].
- If it is switched on *after* people have bought, their family members may have to use Restore [24]. So switching it on at launch is cleaner [I].
- **Suggestion:** yes. It is generous, fits "free for good" and costs little on a $9.99 item. It is the owner's call because it cannot be undone [I].

#### Price and countries

- Up to 800 price points by default. More can be requested, up to $10,000 [26].
- Choose a base country and price. Apple works out the other 174 storefronts with exchange rates, certain taxes and local price habits, and adjusts them from time to time. It never changes the base price. A price you set by hand in one country is never adjusted there again [26].
- **Suggestion:** base United States, let Apple do the rest [I].

#### Testing

| Where | Needs App Store Connect set up? | Good for |
|---|---|---|
| **StoreKit testing in Xcode** | No. Works offline, in the Simulator and on a phone [27] | Buying, restoring, refunds, Ask to Buy approved and declined, forced errors [27] |
| **Sandbox** | Yes, **and the Paid Apps Agreement must be Active** [14] | The real product and prices, all the cases above again |
| **TestFlight** | Yes. It uses the sandbox, so testers are not charged [27] | Real people trying it |

Changes to a product can take up to an hour to reach the sandbox [14].

#### What the owner must do in App Store Connect

1. **Paid Apps Agreement.** Only the Account Holder can sign. Acceptance cannot be undone [28].
2. **Bank details and tax forms.** Both are prerequisites [14]. A US person files a W-9 [E 08]. The owner types these in, never an agent.
3. **Small Business Program.** A separate enrolment, below.
4. **Create the product.** Reference name, product ID, display name (2 to 30 characters), description (up to 45 characters), price, countries, tax category, **a review screenshot** and review notes [15] [14].
5. **Family Sharing,** on or off.
6. **Submit the first purchase together with an app version.** Apple requires it for the first product of each type [29]. Both go in the same submission.
7. **Accept new versions of the agreement** when Apple issues them. Until then you cannot create a new app or purchase [28].

#### What Apple keeps

| | Standard | Small Business Program |
|---|---|---|
| Most countries, US included | 30% [23] | **15%** [30] |
| EU, since 1 October 2026 | 26% [31] | **15%** [31] |
| Mainland China, since 15 March 2026 | 25% [32] | 12% [32] (we plan not to launch there) |

- Program terms today: up to $1 million in proceeds in the previous calendar year, or new to the App Store. The owner must be the Account Holder, accept the latest Paid Apps Agreement and list any associated accounts [30].
- **It does not start at once.** The lower rate begins 15 days after the end of the Apple fiscal month in which enrolment is approved [30]. Enrol as soon as the agreement is active.
- On a $9.99 US sale the owner receives about $8.49 at 15% or $6.99 at 30%, before income tax [calculated].
- Payment comes within 45 days of the end of the monthly period, by bank transfer, above a minimum amount [23].

#### Review rules that apply [3]

| Rule | Meaning here [I] |
|---|---|
| **3.1.1** | Extras must be unlocked with in-app purchase, with restore |
| **2.1(b)** | The purchase must be complete, visible and working for the reviewer. Say in the notes where the price page is, because it appears only on a tap |
| **2.3.1(a)** | New features described "with specificity" in the review notes. No false price or promise |
| **2.3.2** | Description, screenshots and previews must "clearly indicate" when something shown costs extra |
| **2.3.7** | No prices in the name, subtitle, screenshots or previews |
| **4.10** | You may not sell iCloud storage or built-in phone abilities. Keeping sync and backup free avoids this |
| **5.6** | No tricking people into purchases |

**"Free for good" is a promise.** If a listed free part is later moved behind the payment, reviews and Apple's misleading-marketing rule both become a problem. Promise only what will hold [I].

#### EU trader status, rechecked [33]

- Everyone must declare a status, even if not selling in the EU.
- Apple will not decide for you. Pointers towards "trader" include revenue from the app, in-app purchases named, especially at high volume, promotion to consumers, VAT registration and working in a professional capacity. A hobbyist who never intended to commercialise is unlikely to be one.
- **A trader who is an individual shows:** an address **or P.O. box**, a phone number and an email address, on the product page wherever the app is offered in the 27 EU countries. A P.O. box needs proof that it is yours, such as a bill. A current document showing your name and address must be uploaded too.
- The displayed details can differ from the membership address.
- A trader must also certify that what it offers complies with EU law.
- **If you declare "not a trader",** EU customers are told that consumer rights laws do not apply to their contract with you.
- **Reading for this app:** a $9.99 unlock with marketing leans towards trader [I]. A lawyer should confirm. If the owner does not want this, the choices are a P.O. box and separate phone number, or leaving the EU out at first.

#### US age laws once there is a purchase

| State | Status, 26 December 2026 | What a purchase changes |
|---|---|---|
| **Texas** (SB 2420) | In force. The US Supreme Court refused to block it on **6 July 2026**, without ruling on whether it is constitutional. The appeal continues [34]. I found no later ruling | The law tells developers to give an age rating to the app **and to each purchase in it**. Before a "significant change" the developer must notify the store. That list includes **new in-app purchase opportunities or ads**, a changed rating, changed data types, and material changes in function or experience [35] |
| **Utah** (as amended by HB 498) | Developer duties and private lawsuits start **6 May 2027** [36] | A "significant change" includes bringing in purchases "where no in-app purchases were previously present". It also covers ads for the first time, new data categories and a changed rating [36]. Damages are the greater of actual loss or $1,000 per violation [36] |
| **California** (AB 1043, amended by AB 1856) | Starts **1 January 2027**. Copies downloaded before then must be handled by 1 July 2027 [37] | The developer must request an age signal when the app is downloaded and launched [37]. The summary I read lists no purchase-specific duty and no exemption for simple apps |
| **Louisiana** | 1 July 2027 [38] | Parental consent before a minor starts in-app purchases [38] |
| **Alabama** (HB 161) | Law starts 1 January 2027, but Apple has paused its rollout [39]. The industry lawsuit is on hold until rules are written. Comments close 8 January [40] | Similar to Louisiana [38] |

- **Who asks the parent?** For purchases in Texas, Apple does. For accounts created since 4 June 2026, parents "approve downloads, purchases, and significant changes" [39]. For the app this arrives as the pending state above [I].
- **What the app must do:** check whether the person is in a regulated region, request the age range, act on the answer, and run Apple's significant-change request before a change that needs it [39]. Apple says developers are responsible for deciding when a change is significant [41].
- The app is suitable for all ages, so the answer changes nothing on screen [I].
- California age ranges need iOS 27.3 or later and Texas ranges iOS 27.4 or later, by Apple's page [39]. Earlier phones cannot give them.
- **How a developer records the Texas rating "for each purchase"** in App Store Connect is something I did not find. Ask Apple or a lawyer.

### 3. Widgets

**Sizes on iPhone** [42]

| Place | Shapes |
|---|---|
| Home Screen | Small, medium, large. iOS 27 also adds an extra-large portrait shape [43] |
| Lock Screen | Circle, rectangle, and one line of text above the clock |
| StandBy and CarPlay | The small one, enlarged, with its background removed |

**What a widget can show**

- Widgets are SwiftUI views that the system draws in a separate process and stores. App code does not run while the widget is on screen [43] [44]. **So no live 3D globe. It must be a picture made earlier by the app** [I, follows directly].
- Developers report that large pictures make a widget fail. An error message appeared for a 1920 x 1080 image, and one developer found 800 pixels wide safe. Apple's limit is not stated there [45]. Keep widget pictures to about the size shown [I].

**Colours change.** On the Home Screen people choose light, dark, clear or tinted.

- In clear and tinted modes the system removes the background and replaces it with glass or a tint, and by default turns pictures white or grey. Each image can be told to stay in full colour, but Apple says to keep that for media-type pictures such as album covers [42] [46].
- In clear mode a book cover in Apple's demo became a plain white rectangle until this was set [43]. A sticker or globe picture would do the same [I].
- On the Lock Screen everything is without colour [42]. **The seven continent colours vanish there,** so the Lock Screen widgets should be numbers and a simple outline [I].
- Make three versions of the globe picture: full colour, grey for tinted, and outline for the Lock Screen [I].

**Getting the data across**

- The widget is a separate process and reads through a shared container, an App Group [43].
- SwiftData can place its database there [47].
- **Moving the database later is risky.** With default settings, adding an App Group later makes SwiftData look in the new place and open an empty store. People would think their travels were gone. This was explained by an Apple support engineer [48]. A June 2026 Apple lab says SwiftData moves the data itself with default settings, but not with a custom location [10]. **The two Apple statements disagree, so do not rely on either.**
- The lab also advised that only the app should upgrade the database, and that widgets should not carry the iCloud entitlement [10].

**Recommendation [I]: do not let the widget open the database at all.** After each change the app writes a tiny file (the three counts, the date) and the ready-made pictures into the shared container. The widget reads only those. This avoids the move, the double access and the upgrade problem. Set the database location explicitly (`groupContainer: .none` or a chosen group) so that adding a group later cannot shift it.

**Refresh.** A widget people often look at typically gets 40 to 70 refreshes a day. Refreshes caused while the app is open do not count [44]. Travel counts change only when the person uses the app, so this limit does not matter here [I]. Apple suggests a last refresh when the app goes to the background [43].

**Can a widget be a paid extra?**

- I found **no guideline that forbids it**. 3.1.1 covers unlocking "features or functionality" [3].
- **Hard limit:** the guideline on extensions says they "may not include marketing, advertising, or in-app purchases" [3]. It does not name widgets, but a widget is an extension [43].
- 4.10 bars selling "built-in capabilities provided by the hardware or operating system" [3]. I read our widget as our own content, not a system ability [I]. On Apple's forum one developer claimed that Apple would refuse purchase-locked widgets, and others say many apps do it [49]. None is identified as Apple staff.
- A locked widget still appears in the widget gallery. Developers say you cannot hide it, only change what it shows [49].
- **Safest design [I]:** one simple free widget (the three counts), with extra styles as the paid part. A locked one shows a plain picture and "Open the app", with no price.

### 4. Share pictures and a clip

- **Layout to image.** `ImageRenderer` turns a SwiftUI view into an image or PDF at a chosen scale (iOS 16). It draws text, images and shapes. Maps, web views, video and most UIKit views come out as a placeholder [50]. Its size, scale and transparency can be set.
- **The globe** must therefore be drawn to a picture first. `RealityRenderer` draws a RealityKit scene into our own output, iOS 18 and later [51]. Then place that picture in the SwiftUI layout. This is the same step the widgets need, so build it once [I].
- **Sizes.** 1080 x 1350 for a post and 1080 x 1920 for a story are the usual sizes [M]. Keep text away from the top and bottom of the story, where other apps put buttons [M].
- **Sharing** goes through the normal share sheet (`ShareLink`, iOS 16) [E 07]. Whether Instagram or another app offers "story" there is up to that app and must be tested [I]. No special connection to those apps is needed.
- **Watch out:** "Save Image" in the share sheet writes to the photo library. An app without the "add photos" purpose text can crash at that point [M]. Include `NSPhotoLibraryAddUsageDescription`. Apple documents that key for apps that add to the library [1].
- **The clip.** `AVAssetWriter` writes frames into a video file. Each writer makes one file, and it accepts pictures as pixel buffers [52]. Outline: for each year, set the colours, draw one frame with the globe renderer, add the text, append it, finish the file, share it.
  - A 10-second clip at 30 frames a second is 300 globe drawings [calculated]. Speed, heat and memory are unknown until tried.
  - Sound, a progress bar, Cancel, and what happens if the person leaves the app halfway all add work [I].
  - **Suggest leaving the clip out of the first release** [I]. "Stills first" also gives a working renderer to build on.
- **Guidelines on shared images.** Rule 1.2 sets filtering, reporting and blocking duties for apps where people create or share content, and names social media and user-content platforms [3]. Here nothing is posted or shown to others inside the app, so I read the risk as low [I]. I found no rule about pictures sent through the share sheet.

### 5. Regions

**What Natural Earth has**

| Scale | Coverage of states and provinces | Size, version |
|---|---|---|
| **1:10m** | "Over 4,500 internal administrative divisions", nearly all countries. Only Antarctica, some disputed areas, tiny islands and microstates are left out [53] | 14.22 MB zipped, 5.1.1 |
| **1:50m** | "Currently only the United States and Canada are represented" [54] | 890 KB, 5.1.1 |
| **1:110m** | Exists; the page does not say which countries [55] | 48 KB, 5.1.1 |

- **Canada: in both** the detailed and the light file [54]. The 1:10m page does not name individual countries, so Canada and Australia there follow from "nearly all countries" [I].
- **Australia: only in 1:10m** [54].
- **Terms:** public domain. "No permission is needed" and credit is optional [56].
- There is a version "without large lakes" at both scales [53] [54]. Use it, or Ontario will be painted across the Great Lakes [I].

**Consequence [I].** Australian states cut from the 1:10m file will not line up with a 1:50m Australian coast. Build all three countries' regions from 1:10m and simplify them together with the country outline, using one method that keeps shared borders identical.

**What to count**

| Country | Official picture | Suggested count [I] |
|---|---|---|
| **Canada** | Ten provinces and three territories (Northwest Territories, Yukon, Nunavut), with "a clear constitutional distinction" between them [57] | **13, always called "provinces and territories"** |
| **Australia** | Six states, plus the Australian Capital Territory and the Northern Territory [M; the statistics office page would not open] | **8, always called "states and territories"** |
| **United States** | 50 states. DC fills but is not counted (existing plan) | 50 |

- **There is an inconsistency to settle.** Canada's and Australia's territories would count, but DC would not. That is defensible, because DC is not a state and the US line says "states". Write the rule on the help screen [I].
- **Australia's outer territories.** Natural Earth lists Norfolk Island, Heard and McDonald Islands, Ashmore and Cartier Islands and the Coral Sea Islands as their own entries at country level, under Australian sovereignty. Christmas Island and the Cocos Islands sit together as "Indian Ocean Territories" [58]. In our plan these belong on the separate "territories" line, not among the regions [I]. Christmas Island and Cocos would need splitting to be separate places [I].
- **Small pieces to check in the file:** Jervis Bay Territory, Lord Howe Island and Macquarie Island may appear as their own small entries under Australia [M]. Merge or hide them so nobody sees a ninth region. I could not open the data file: its download server is blocked from this session.
- **The Australian Capital Territory is tiny** inside New South Wales. It needs a pin or a minimum tap size [I].
- Use fixed codes from the start, such as "CA-ON" and "AU-NSW" [I].

### 6. Large text and increased contrast

**Large text**

| Setting | Body text | Smallest style |
|---|---|---|
| Default | 17 pt | 11 pt |
| Largest ordinary size | 23 pt | 17 pt |
| Accessibility 3 (AX3) | 40 pt | 29 pt |
| Accessibility 5 (largest) | 53 pt | 40 pt |

Source: Apple's type tables [59].

- To claim "Larger Text" on the App Store, people must be able to enlarge text **to at least 200%**. AX3 passes that, and AX5 is over 300% for body text [60].
- Apple's layout advice: stack items that normally sit side by side, use fewer columns, let text wrap, make meaningful icons grow, and show about as much useful text as at the largest ordinary size [59] [60].
- Tab bars do not grow. Apple points to its Large Content Viewer, which enlarges a tab on a long press [60].
- **Hard spots here [I]:** the three counts in one row, the passport page with stickers and names, the price page, and the year wheel. Text inside a sticker picture will not grow, so its name must also appear as ordinary text.
- Text inside shared pictures should stay at a fixed size [I].

**Increase Contrast**

- Aim for 4.5:1 for text and 3:1 for controls and selected states [61].
- System colours adapt by themselves. Our own seven continent colours do not, so each needs a stronger second version [I, from 61].
- Apple recommends testing Bold Text, Increase Contrast and Reduce Transparency together, and also Increase Contrast alone with see-through backgrounds, in light and dark [61].
- To claim "Sufficient Contrast" on the App Store, the app must meet the standard **by default**, not only when the setting is on [61].

**How to test**

- Xcode's Accessibility Inspector switches these settings on a Simulator or phone and has a contrast calculator [62].
- On a phone: Settings > Accessibility > Display & Text Size > Larger Text [60].
- Do the main tasks at AX5 on the smallest supported iPhone: add a place, place a sticker, buy, restore, share [I].

### 7. App Store pictures

**Designed pictures are allowed, within limits**

- Screenshots "should show the app in use, and not merely the title art, login page, or splash screen". They "may also include text and image overlays" [3, rule 2.3.3].
- Apple's design advice: show the app in use, lead with the best feature, use one short phrase if text is needed, keep it readable, and translate it [63].
- **Not allowed or advised against:** unverifiable claims, Apple awards or "Editor's Choice", specific prices, website addresses and other platforms' logos [63].
- Use invented travel data, not a real person's [3, rule 2.3.9]. All photos shown, including the one behind a sticker, need rights [3, rule 2.3.9].
- **Device frames:** neither Apple page I read mentions them, for or against. A headline over a real app screen in a frame is common practice [M].
- **If a paid extra is shown** (widgets, the photo sticker, one-year pictures), the picture or description must say so clearly [3, rule 2.3.2], without the price. For example, a small "Extra" tag [I].

**How many and what size** [64]

- 1 to 10 per size. JPEG or PNG, no transparency. Six is fine.
- Up to three can appear in search results [63], so the first three matter most.

| Display | Portrait size in pixels | What Apple says |
|---|---|---|
| Large, Dynamic Island | 1320 x 2868, 1290 x 2796 or 1260 x 2736 | If missing, scaled ones from the older large size are used |
| **Medium, Dynamic Island** | **1206 x 2622 or 1179 x 2556** | Named under "Required device sizes": at least one |
| Older large, Face ID | 1284 x 2778 or 1242 x 2688 | Required only if the large Dynamic Island set is missing |
| iPhone Duo, outer and inner | 1398 x 2034 and 2007 x 2853 | Optional now. **Required from April 2027 for apps using the iOS 27.1 SDK or later** |

The page also says smaller sizes are scaled automatically from the highest one, so its parts do not fully agree. **Make both the large and the medium set.** From one design file this costs little [I].

If the first upload is in or after April 2027, or is built with a 27.1 or later SDK by then, plan a Duo set as well: another 6 to 12 pictures [I].

**Preview video.** Optional. Up to three, 15 to 30 seconds, at most 500 MB, 886 x 1920 for large iPhones [65]. It must be made from screen recordings of the app itself, with text or voice added [3, rule 2.3.4]. The peel is a movement that still pictures cannot show, so **one 15 to 20 second video is worth planning, after the pictures and not as a launch blocker** [I].

---

## What each addition adds to the build

Effort and risk are judgements [I], relative to the rest of this app.

| Addition | Use | Effort | Risk | Must be tested on a real iPhone |
|---|---|---|---|---|
| **Look in my photos** | PhotoKit (`PHAsset` location and date), bundled borders and cities, own review list | **Large** | Medium: partial access, partner's photos, wrong guesses at borders, review questions | A real library of 20,000 or more photos: time, heat and memory. All three permission answers. Airplane mode. Optimised storage switched on |
| **Photo behind a sticker** | `PhotosPicker`, Image I/O, shape mask, external storage | Small to medium | Low now, medium with sync | iCloud-only photo with no signal, panorama, very large photo, 100 stickers with photos, long thin countries such as Chile |
| **Price page and purchase** | StoreKit 2, `ProductView`, `AppStore.sync()` | Small in code, **medium in owner paperwork** | Medium: review, pending and refund states | Sandbox purchase, restore after reinstall, Ask to Buy, refund, offline use |
| **Widgets** | WidgetKit, App Group, pictures made by the app | Medium | Medium: colour modes, picture sizes, locked state | Every size in light, dark, clear and tinted. Lock Screen, Always-On, StandBy. After a restart, before the first unlock |
| **Share pictures** | `RealityRenderer` or flat drawing, then `ImageRenderer`, `ShareLink` | Small once the renderer exists | Low | Real sharing to Messages, Photos, Instagram and WhatsApp. "Save Image" |
| **Video clip** | The same renderer, `AVAssetWriter` | **Large for its value** | Medium: speed, heat, interruptions | Time and heat on the oldest phone. Leaving the app halfway. Playback in other apps |
| **Canada and Australia regions** | Natural Earth 1:10m, simplified with the coast | Small in code, medium in data checking | Low. Misaligned edges and small islands | Tapping the ACT, Prince Edward Island and Nunavut. Smoothness with 21 more shapes |
| **Settings** | Ordinary SwiftUI | Small | Low | – |
| **Large text** | Text styles, stacked layouts | **Medium to large, because it touches every screen** | Medium if left to the end | AX5 on the smallest supported phone, whole journey |
| **Increased contrast** | A second set of seven colours, solid backgrounds | Small to medium | Low | Glass tab bar over ice, sea and coloured countries |
| **Six store pictures** | Design file, real captures | Small to medium | Low | Real captures, not mock-ups that differ from the app |

**Shared pieces worth building once [I]:** one still-globe renderer (share pictures, widgets, clip), one place-matching engine (pin and photo scan), one "is this unlocked?" check, and one picture-shrinking routine.

**Suggested order [I]**
1. *First release:* regions, settings, large text, contrast, the sticker photo, still share pictures, the purchase with at least one or two extras that are really finished.
2. *First update:* widgets if not ready, then the photo scan.
3. *Later, if wanted:* the clip.

If the purchase ships first with few extras, the price page must list only what exists. "Coming soon" items on a paid page risk 2.1 and 2.3.1 [I].

---

## What changes in the launch checklist

### New owner-only steps

| # | Step | When | Cost |
|---|---|---|---|
| A | Decide free or one-time unlock, what is in it, and the price | Before the price page is built | $0 |
| B | Sign the Paid Apps Agreement | As soon as membership is active | $0 |
| C | Enter bank details and tax forms | Same day. **Before sandbox or TestFlight purchase tests** | $0 |
| D | Enrol in the Small Business Program | Straight after B. The 15% rate starts 15 days after the end of the approval month | $0 |
| E | Decide EU trader status and what contact details to show | Before submission. Get a P.O. box, phone number and email address first if wanted | P.O. box and phone not priced |
| F | Decide on Family Sharing (permanent) | When creating the product | $0 |
| G | Approve the product ID (permanent), name, 45-character description and price | Before sandbox tests | $0 |
| H | Test a sandbox purchase, restore and refund on the owner's phone | During TestFlight | $0 |
| I | Submit the purchase **in the same submission** as version 1 | At submission | $0 |
| J | Accept updated agreements when Apple issues them | Ongoing | $0 |

An agent can draft the product text, the review screenshot, the review notes and the purpose texts.

### Changes to existing steps

- **Paid paperwork moves earlier** than file 08 placed it (step 11). It now blocks testing.
- **Privacy policy** gains photo access, kept photo copies, iCloud photos and purchases.
- **Privacy label** probably stays "Data Not Collected" (section 1c).
- **Review notes** gain: why the photo library is needed and that it is optional and free, where the price page is, what is free and what is paid, and that Texas and other age checks store nothing.
- **App description** must say which features are paid.
- **Store pictures:** two iPhone sizes, plus iPhone Duo from April 2027.
- **Test group:** add someone with a big photo library, someone on a family plan with Ask to Buy, and someone using the largest text size.

### Costs

| Item | Change |
|---|---|
| Apple membership | $99 a year, unchanged [E 08] |
| Apple's share of each sale | 15% in the program, 30% (26% in the EU) without it |
| Server or purchase service | None needed |
| P.O. box, second phone number, accountant | Optional. Not priced |
| Lawyer | The EU trader question and age laws with purchases are now more pressing |

### Dates

| Date | What |
|---|---|
| **1 January 2027** | California age law starts [37]. Alabama's starts on paper, with Apple's rollout paused [39] |
| **12 January 2027** | Apple's new age questions must be answered [E 08] |
| **April 2027** | iOS 27 SDK for uploads [E 08]. iPhone Duo screenshots required with the iOS 27.1 SDK or later [64] |
| **6 May 2027** | Utah developer duties and lawsuits start [36] |
| **1 July 2027** | Louisiana starts [38]. California deadline for older installs [37] |

None of the additions creates a new date of its own. The purchase makes the Texas and Utah entries matter more.

### Added review risks

1. **Photo permission judged unnecessary** (5.1.1(iii)). Prevent it with a clear button, purpose text and notes.
2. **An extra that needs photo access** (5.1.1(ii)). The sticker photo is safe because the picker needs no permission.
3. **Purchase not found or not working** (2.1(b)), more likely because the price appears only on a tap.
4. **Pictures showing paid extras without saying so** (2.3.2), or showing a price (2.3.7).
5. **Marketing inside a locked widget** (4.4).
6. **Selling iCloud or a system ability** (4.10). Avoided while sync is free.

---

## Decide before the first release

| Decision | Why it is hard later | Suggestion [I] |
|---|---|---|
| **Will there ever be a purchase?** | Adding the first one later is a listed significant change in Texas and Utah [35] [36] | If "maybe", ship it in version 1, even with few extras. In Texas a *second* new purchase later may count as well |
| **What is free for good** | A public promise | Keep the owner's list. Add the photo scan to it, because it may not be paid |
| **Product ID** | Never editable or reusable [15] | One neutral ID |
| **Family Sharing** | Cannot be turned off [25] | On |
| **Where the database lives** | Moving it can look like lost data [48] | Set the location explicitly in version 1. Give widgets a small separate file |
| **iCloud on or off in version 1** | SwiftData switches sync on by itself when it finds the iCloud entitlement, unless told `.none` [12]. After release the cloud layout can only be added to [12] | Design every field for sync now, set `.none`, and turn sync on only after two-phone tests |
| **How photos are stored** | Same rule | A separate photo record linked to the country, optional, with external storage, crop position, a format number, and room for more than one photo |
| **Backup file format** | People will keep old files | One package with a versioned data file and a photos folder, not photos inside JSON. Older files must always open |
| **Region codes and what counts** | Changes people's totals | 50, 13 and 8, with standard codes |
| **Seller name and EU details** | Public from day one | Decide with the trader question |
| **Text and colour system** | Retrofitting every screen is slow | Text styles and two colour sets from the first screen |

**Safe to add later:** widgets (with the separate file), the clip, more share layouts, more cover colours, more regions. New extras may join the same unlock without a new purchase, which also avoids the Texas "new purchase" question [I; lawyer].

---

## Risks and unknowns

**Biggest risks**
1. The photo scan disappoints when people allow only some photos.
2. Purchase paperwork is left late and holds up testing.
3. The photo behind the sticker swells iCloud storage or the backup file.
4. The owner's address appears publicly in the EU because nobody planned for it.
5. Large text is left until last.

**Corrections and updates to earlier files**

| File | It said | Now |
|---|---|---|
| 08 | "One large set is enough" for screenshots | Apple's page also lists at least one **medium** (1206 x 2622 or 1179 x 2556) picture as required, while also describing automatic scaling. Make both [64] |
| 08 | In Texas "a changed age rating" is a significant change | True but incomplete. New in-app purchases, ads, changed data types and material changes in function are listed too [35] |
| 08 | In Utah, "adding in-app purchases or ads" counts | More exactly: where none were **previously present** [36] |
| 08 | Commission 15% or 30% | Also 26% standard in the EU since 1 October 2026. The small business rate stays 15% there [31] |
| 08 | Paid paperwork is one late step | It must be **Active before sandbox purchase tests** [14] |
| 08 | A trader's "address or P.O. box, phone and email" are public | Confirmed. A P.O. box needs proof of ownership [33] |
| 08 | Texas "appeal pending" | Add: the Supreme Court declined to block the law on 6 July 2026 [34] |
| 07 | "US states only" from Natural Earth; 1:50m covers the US and Canada | Canada fits the light file. Australia does not and needs 1:10m [54] |
| 07 | Put the database in a shared app group from the first version [Memory] | A workable option, but a small separate file for widgets is simpler [I]. Either way, set the location explicitly |
| 07 | Widgets not researched | Covered in section 3 |
| 01 | Written for an app built on full access | The scan is now optional, so its background updates, visit detection and photo recognition parts do not apply |
| Blueprint | "Finding places in your photos" after the first update | Still my suggestion for the order. Now designed, so the plan must cover it |
| Blueprint | Export and backup as a simple file | Needs a package format once photos are included [I] |

**A lawyer should confirm**
- EU trader status with one $9.99 unlock, and which contact details may be shown.
- What a small app with one purchase must do in Texas, Utah, California, Louisiana and Alabama, including rating "each purchase" and whether later extras count as significant changes.
- The wording "free for good".

**An accountant should confirm**
- Income tax on the proceeds, the W-9, and whether any registration is needed.

**Not verified**
- Exact wording of today's photo permission prompt.
- How long scanning a large library takes. No published figure found [E 01].
- That SwiftData sends externally stored photos to iCloud as assets.
- The exact size limit for widget pictures.
- Apple's own word on purchase-locked widgets. Only the rule texts and developers' forum opinions.
- How a Texas rating "for each purchase" is entered in App Store Connect.
- Natural Earth's individual entries for Canada and Australia. The download server is blocked from this session, and I did not use copies held elsewhere.
- Australia's official list of territories (statistics office page unreadable).
- Family Sharing, availability and tax fields on Apple's product information page (cut off).
- Apple's rules for using pictures of its devices in marketing. Not researched.
- Post and story picture sizes, and the "Save Image" crash, are from memory.
- Whether Apple returns its commission on refunds.
- P.O. box and phone costs.

No page I read tried to give me instructions.

---

## Sources

All read on 26 December 2026. "Copy" is the date of the stored copy where the reader gave one. "Full" means the page text came back whole. "Extract" means a tool's selection or summary.

| # | Page | Address | How read |
|---|---|---|---|
| 1 | Delivering an Enhanced Privacy Experience in Your Photos App | https://developer.apple.com/documentation/photokit/delivering-an-enhanced-privacy-experience-in-your-photos-app.md | Full, copy 18 Dec |
| 2 | PHAsset | https://developer.apple.com/documentation/photos/phasset.md | Full, copy 16 Dec |
| 3 | App Review Guidelines, last updated 16 October 2026 | https://developer.apple.com/app-store/review/guidelines/ | Extracts, several requests, long quotes |
| 4 | Write clear purpose strings (5.1.1(ii)) | https://developer.apple.com/help/app-review/guideline-reference/5-1-1-purpose-strings | Extract, copy 21 Dec |
| 5 | Selecting Photos and Videos in iOS | https://developer.apple.com/documentation/photokit/selecting-photos-and-videos-in-ios.md | Full, copy 17 Dec |
| 6 | Embed the Photos Picker in your app, WWDC23 | https://developer.apple.com/videos/play/wwdc2023/10107/ | Extract, copy 12 Dec |
| 7 | Bringing Photos picker to your SwiftUI app | https://developer.apple.com/documentation/photokit/bringing-photos-picker-to-your-swiftui-app.md | Full, copy 14 Nov |
| 8 | App privacy details | https://developer.apple.com/app-store/app-privacy-details/ | Extract with quotes, copy 25 Dec |
| 9 | SwiftData externalStorage | https://developer.apple.com/documentation/swiftdata/schema/attribute/option/externalstorage.md | Full, copy 4 Dec |
| 10 | SwiftData Group Lab, WWDC26 | https://developer.apple.com/videos/play/wwdc2026/8017/ | Extract, copy 12 Dec |
| 11 | CKRecord | https://developer.apple.com/documentation/cloudkit/ckrecord.md | Full, copy 8 Dec |
| 12 | Syncing model data across a person's devices | https://developer.apple.com/documentation/swiftdata/syncing-model-data-across-a-persons-devices.md | Full, copy 25 Dec |
| 13 | Getting started with In-App Purchase using StoreKit views | https://developer.apple.com/documentation/storekit/getting-started-with-in-app-purchases-using-storekit-views.md | Full, copy 8 Dec |
| 14 | Overview for configuring In-App Purchases | https://developer.apple.com/help/app-store-connect/configure-in-app-purchase-settings/overview-for-configuring-in-app-purchases/ | Extract, copy 21 Dec |
| 15 | In-app purchase information | https://developer.apple.com/help/app-store-connect/reference/in-app-purchase-information/ | Extract with quotes, copy 25 Dec, end unread |
| 16 | Transaction.currentEntitlements | https://developer.apple.com/documentation/storekit/transaction/currententitlements.md | Full, copy 22 Dec |
| 17 | Product.PurchaseResult.pending | https://developer.apple.com/documentation/storekit/product/purchaseresult/pending.md | Full, copy 22 Nov |
| 18 | Human Interface Guidelines: Apple In-App Purchase | https://developer.apple.com/design/human-interface-guidelines/apple-in-app-purchase.md | Full, copy 25 Dec |
| 19 | ProductView | https://developer.apple.com/documentation/storekit/productview.md | Full, copy 25 Dec |
| 20 | What's new in Apple In-App Purchase, WWDC26 | https://developer.apple.com/videos/play/wwdc2026/210/ | Extract, copy 16 Dec |
| 21 | AppStore.sync() | https://developer.apple.com/documentation/storekit/appstore/sync().md | Full, copy 12 Dec |
| 22 | Testing Ask to Buy in Xcode | https://developer.apple.com/documentation/storekit/testing-ask-to-buy-in-xcode.md | Full, copy 27 Nov |
| 23 | Paid Apps Agreement, Schedules 2 and 3 (v127, 13 October 2026) | https://developer.apple.com/support/downloads/terms/schedules/Schedule-2-and-3-English.pdf | Extract, copy 23 Dec, exhibits unread |
| 24 | Supporting Family Sharing in your app | https://developer.apple.com/documentation/storekit/supporting-family-sharing-in-your-app.md | Full, copy 19 Dec |
| 25 | Turn on Family Sharing for In-App Purchases | https://developer.apple.com/help/app-store-connect/configure-in-app-purchase-settings/turn-on-family-sharing-for-in-app-purchases/ | Extract, copy 20 Dec |
| 26 | Set a price for an In-App Purchase | https://developer.apple.com/help/app-store-connect/manage-in-app-purchases/set-a-price-for-an-in-app-purchase/ | Extract, copy 22 Dec |
| 27 | Testing at all stages with Xcode and the sandbox | https://developer.apple.com/documentation/storekit/testing-at-all-stages-of-development-with-xcode-and-the-sandbox.md | Full, copy 8 Dec |
| 28 | Sign and update agreements | https://developer.apple.com/help/app-store-connect/manage-agreements/sign-and-update-agreements/ | Extract, copy 25 Dec |
| 29 | Submit an In-App Purchase | https://developer.apple.com/help/app-store-connect/manage-submissions-to-app-review/submit-an-in-app-purchase/ | Extract, copy 22 Dec |
| 30 | App Store Small Business Program | https://developer.apple.com/app-store/small-business-program/ | Extract with quotes, copy 25 Dec |
| 31 | Apple announces changes for apps in the EU, August 2026 | https://www.apple.com/newsroom/2026/08/apple-announces-changes-for-apps-in-the-european-union/ | Extract, copy 25 Dec |
| 32 | Adjustments to the China storefront, 12 March 2026 | https://developer.apple.com/news/?id=dadukodv | Read, copy 30 Nov |
| 33 | EU Digital Services Act trader requirements | https://developer.apple.com/help/app-store-connect/manage-compliance-information/manage-european-union-digital-services-act-trader-requirements/ | Extract, copy 25 Dec, end unread |
| 34 | NBC DFW: Supreme Court lets the Texas law stand, July 2026 | https://www.nbcdfw.com/news/local/supreme-court-allows-texas-age-verification-law-for-mobile-apps-to-stand/4045443/?amp=1 | Read, press |
| 35 | Texas SB 2420, final bill text | https://capitol.texas.gov/tlodocs/89R/billtext/html/SB02420F.HTM | Tool's summary of the official text, two requests |
| 36 | Utah HB 498 (2026), enrolled | https://le.utah.gov/Session/2026/bills/enrolled/HB0498.pdf | Tool's summary with short quotes, copy 4 Dec. The code page for section 13-76-101 was also opened; its definition was cut short |
| 37 | CalMatters: AB 1856 (digest and text) | https://calmatters.digitaldemocracy.org/bills/ca_202520260ab1856 | Extract, copy 25 Dec, secondary. The signing date matches Digital Policy Alert: https://digitalpolicyalert.org/change/21430-age-verification-signals-software-applications-act-ab-1856 |
| 38 | Wiley: state app store acts | https://www.wiley.law/alert-Key-Developments-With-State-App-Store-Accountability-Acts-as-Texas-Act-Takes-Effect | Extract, copy 25 Dec, law firm |
| 39 | Apple: age assurance | https://developer.apple.com/support/age-assurance | Extract with quotes, copy 25 Dec |
| 40 | FOX10: Alabama rules and lawsuit, 19 November 2026 | https://www.fox10tv.com/2026/11/19/alabama-ag-asks-input-app-store-age-verification-rules-amid-lawsuit/ | Read, press |
| 41 | Next steps for apps distributed in Texas | https://developer.apple.com/news/?id=2ezb6jhj | Extract, copy 30 Nov. Its dates are out of date |
| 42 | Human Interface Guidelines: Widgets | https://developer.apple.com/design/human-interface-guidelines/widgets.md | Full, searched for iPhone parts, copy 25 Dec |
| 43 | WidgetKit foundations, WWDC26 | https://developer.apple.com/videos/play/wwdc2026/277/ | Extract, copy 24 Dec |
| 44 | Keeping a widget up to date | https://developer.apple.com/documentation/widgetkit/keeping-a-widget-up-to-date.md | Full, copy 25 Dec |
| 45 | Forum: widget image too large (2022) | https://developer.apple.com/forums/thread/710745 | Extract, developers' reports |
| 46 | Optimizing your widget for accented rendering and Liquid Glass | https://developer.apple.com/documentation/widgetkit/optimizing-your-widget-for-accented-rendering-mode-and-liquid-glass.md | Full, copy 25 Dec |
| 47 | SwiftData ModelConfiguration and GroupContainer | https://developer.apple.com/documentation/swiftdata/modelconfiguration.md and https://developer.apple.com/documentation/swiftdata/modelconfiguration/groupcontainer-swift.struct.md | Full, copies 21 and 8 Dec |
| 48 | Forum: add an App Group to an existing SwiftData app | https://developer.apple.com/forums/thread/789173 | Extract, Apple engineer's reply. A related thread without an identified Apple reply: https://developer.apple.com/forums/thread/746928 |
| 49 | Forum: locking widgets behind a purchase | https://developer.apple.com/forums/thread/663731 and https://developer.apple.com/forums/thread/652061 | Extracts, developers' opinions, undated |
| 50 | ImageRenderer | https://developer.apple.com/documentation/swiftui/imagerenderer.md | Full, copy 25 Nov |
| 51 | RealityRenderer | https://developer.apple.com/documentation/realitykit/realityrenderer.md | Full, copy 14 Dec |
| 52 | AVAssetWriter | https://developer.apple.com/documentation/avfoundation/avassetwriter.md | Full, copy 20 Dec |
| 53 | Natural Earth 1:10m states and provinces | https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-admin-1-states-provinces/ | Extract |
| 54 | Natural Earth 1:50m states and provinces | https://www.naturalearthdata.com/downloads/50m-cultural-vectors/50m-admin-1-states-provinces/ | Extract, copy 25 Dec |
| 55 | Natural Earth 1:110m cultural | https://www.naturalearthdata.com/downloads/110m-cultural-vectors/ | Extract, copy 25 Dec |
| 56 | Natural Earth terms | https://www.naturalearthdata.com/about/terms-of-use/ | Extract with quotes, copy 25 Dec |
| 57 | Government of Canada: provinces and territories | https://www.canada.ca/en/intergovernmental-affairs/services/provinces-territories.html | Extract, copy 23 Dec |
| 58 | Natural Earth country-level details | https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-admin-0-details/ | Extract, copy 25 Dec |
| 59 | Human Interface Guidelines: Typography | https://developer.apple.com/design/human-interface-guidelines/typography.md | Full, size tables and Dynamic Type part read, copy 24 Dec |
| 60 | Larger Text evaluation criteria | https://developer.apple.com/help/app-store-connect/manage-app-accessibility/larger-text-evaluation-criteria/ | Extract, copy 21 Dec, end unread |
| 61 | Sufficient Contrast evaluation criteria | https://developer.apple.com/help/app-store-connect/manage-app-accessibility/sufficient-contrast-evaluation-criteria/ | Extract, copy 23 Dec, end unread |
| 62 | Testing system accessibility features | https://developer.apple.com/documentation/accessibility/testing-system-accessibility-features-in-your-app.md | Full, copy 22 Nov |
| 63 | App Store asset best practices | https://developer.apple.com/app-store/asset-best-practices/ | Extract with quotes, copy 24 Dec |
| 64 | Screenshot specifications | https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications/ | Extract, four requests, copy 25 Dec, end unread |
| 65 | App preview specifications | https://developer.apple.com/help/app-store-connect/reference/app-information/app-preview-specifications/ | Extract, end unread |

**Also opened, little or nothing used:** the older purchase sample (https://developer.apple.com/documentation/storekit/offering-completing-and-restoring-in-app-purchases.md, uses the old purchase code), TestFlight overview page, Natural Earth change log on GitHub (no entry about Canadian or Australian regions in the extract), Apple's required-reason page (the category list is on other pages), and the App Store Connect upload page (cut off).

**Wanted but not read**
- Natural Earth data files: their download server (naciscdn.org) is not allowed from this session.
- Australian Bureau of Statistics page on states and territories: refused by the reader.
- WWDC18 image session (https://developer.apple.com/videos/play/wwdc2018/219/): the copy held only a list of session titles.
