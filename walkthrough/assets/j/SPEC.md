# Riders Club – Google / Email onboarding journeys: implementation spec

Source: Figma file `AC3kTdoew181E5bRg1yG3H`, page "Onboarding Presentation" (182:16979).
All coordinates are **absolute px inside the 430×932 frame** (x, y, w, h), computed from `get_metadata` + auto-layout values in `get_design_context`.
Reference screenshots (430×932): `/tmp/claude-0/s/907679728700/scratchpad/figma/<node id with - instead of :>.png`.

Font everywhere: **Noto Sans** (`--font-english-and-turkish`), `font-variation-settings: "wdth" 100`. Weights: Regular 400, Medium 500, SemiBold 600.

---

## 0. Design tokens seen (from `get_variable_defs`)

| Token | Value | Used for |
|---|---|---|
| `--background` | `#ffffff` | screen bg, inputs, chips, radio bg |
| `--text-primary` / `--contrast` / `--color-grey-950` | `#060a0e` | headings, values, status-bar time, home-indicator bar |
| `--text-secondary` | `#647486` | sub-titles, descriptions, "Not listed?", resend text; search/clear icons are `#647486` too |
| `--text-placeholder` | `#94a1af` | input placeholder |
| `--primary` / `--bg-dark` | `#101f30` | primary button bg; Skip button border; back-arrow fill |
| `--primary-foreground` | `#ffffff` | button labels |
| `--secondary` | `#e6eaef` | inactive pagination dot |
| `--secondary-foreground` | `#12181e` | Skip label, "02:59" timer |
| `--border` | `#e6eaef` | list dividers, setup-steps card border, keyboard bg |
| `--input` | `#c5ccd3` | default input/chip/radio/OTP border; **disabled button bg** |
| `--border-focus` / `--checked-light` / `--text-caret` | `#8fb8e6` | focused border, caret, radio-on ring + dot |
| `--ring` | `#8fb8e699` | focus shadow (spread 2) |
| `--ring-outer` | `#8fb8e666` | focus shadow (spread 4) |
| `--info-ring` | `#b1cff1` | active & completed pagination pills; 75% ring arc |
| `--bg-checked` | `#6a97ca` | selected chip bg |
| `--success` | `#00813a` | "Username is available." text + icon |
| `--bg-success` | `#00c65a` | circle-check & circle-dashed icons in setup list |
| `--success-ring` | `#b9f8cf` | 100% ring |
| `--card` | `#fbfcfe` | profile-photo dashed circle bg |
| `--info` | `#37608e` | (only in hidden Bottom-section CTA text, not visible) |
| `--radius-full` | 9999 | pills |
| `--radius-lg` | 16 | cards / results box |
| `--font-letter-spacing-cta` | 0.25px | all button labels |

Focus effect ("Focus/Focus"): `box-shadow: 0 0 0 2px #8fb8e699, 0 0 0 4px #8fb8e666;` + `border: 1px solid #8fb8e6`.

Type styles:
- Title: 24/32 SemiBold, `#060a0e`, centred.
- Body/Medium: 16/24 Medium. Body/Regular: 16/24 Regular. Body/SemiBold: 16/24 SemiBold.
- Small/Medium 14/20 Medium; Small/Regular 14/20 Regular; Caption/Regular 12/16 Regular.
- CTA/Large 16/24 Medium ls 0.25px; CTA/Small 14/20 Medium ls 0.25px.

---

## 1. Shared chrome (identical on every screen unless noted)

### Status bar (standard 9:41, "Dark") – 0,0 430×52
padding 16 top / 12 bottom / 24 sides. Assets already in `assets/common/` (signal.svg, wifi.svg, battery.svg).
- "9:41": 16/24 Medium `#060a0e`, box (71.67, 16, 32, 24).
- Signal 18×12 at (305.83, 22); Wifi 16×12 at (329.83, 22); Battery 27×13 at (351.83, 21.5). Gap 6.

### Nav bar (screens with "Step progress" top section) – 0,52 430×56, px 16, then 12px bottom padding → top section ends at y=120
- Back button: 40×40 circle hit area at (16, 60), no bg. Arrow icon 16×16 at (28, 72) → `assets/common/back.svg` (fill `#101F30`; identical bytes to Figma's asset).
- Pagination ("Progress indicator") – a **straight row of pills, not an arc**. Box (151.33, 76, 127.33, 8), content centred on x=215, y=76..84. Gap 8.
  - Active step: 32×8 pill, `#b1cff1`, radius full.
  - Completed step: 8×8 dot, `#b1cff1` (same colour as active – only the width differs).
  - Inactive step: 8×8 dot, `#e6eaef`.
  - Row width = 32 + 16·(n−1): n=2 → 48 wide, starts x=191; n=4 → 80, starts x=175; n=6 → 112, starts x=159.
- Right slot (286.67, 64, 127.33, 32): empty except Profile photo (Skip).
- Divider under top section is hidden.

### Bottom section, "1 CTA" – 0,828 430×104
- Button 390×56 at (20, 844), radius full, px 24. Label 16/24 Medium, ls 0.25px, white, centred.
  - Enabled: bg `#101f30`.
  - **Disabled: bg `#c5ccd3`, label still `#ffffff`.**
- Home indicator bar: 128×4 at (151, 920), `#060a0e`, radius full.
- Top border / info message hidden.

### Bottom section, "Home indicator" only (progress-ring screens) – 0,900 430×32: bar 128×4 at (151, 920).

### Content area
x padding 20 (content width 390), 24 top padding. Intro block (20, 144, 390, 64): Title (20,144,390,32) centred, gap 8, sub-title (20,184,390,24) centred `#647486`.

---

## 2. 189:17341 – Onboarding - Username (Google journey)
Pagination: **2 steps** – [active 32 pill at x=191] [inactive dot at x=231].
- Title "What’s your username?" (curly apostrophe U+2019). Sub "The other riders will see you with this name." – 16/24 **Medium** `#647486`.
- Input field (20, 240, 390, 56): bg white, border 1px `#c5ccd3`, radius full, px 20 (+1 border). Value "studioscale" 16/24 Medium `#060a0e` at (41, 256), box w 348. No clear icon, no caret, not focused.
- Info row (20, 304, 390, 16), centred: check-circle icon 16×16 at (139.5, 304) `icon-check-circle-success.svg` (`#00813A`), gap 8, text "Username is available." 12/16 Regular `#00813a` at (163.5, 304) w127.
- Button "Continue" enabled `#101f30`.

## 3. 189:17437 – Onboarding - Motorcycle - Search (Google journey)
Pagination: 2 steps – [completed dot x=191] [active pill x=207..239].
Content gap here is 24 (not 32).
- Title "Add your motorcycle"; sub "Type a make or model and we'll find it." (straight apostrophe) 16/24 Medium `#647486`.
- **Search field, focused/typing** (20, 232, 390, 48): white, border 1px `#8fb8e6`, radius full, focus ring shadow, px 16, gap 8.
  - Search icon 20×20 at (37, 246) `icon-search.svg` (`#647486`).
  - Value "honda nt" (seen on the screenshot; the code-gen default said "Search text") 16/24 Medium `#060a0e` at (65, 244), text width 70.
  - Caret 1×20 `#8fb8e6` at (135, 246).
  - Clear icon 20×20 at (373, 246) `icon-clear.svg` (`#647486`).
- Results card (20, 304, 390, 316): white, border 1px `#c5ccd3`, radius 16, overflow clip.
  - Row 1 (21, 305, 388, 78), padding 16: label "Honda NT1100" 16/24 Medium `#060a0e` at (37, 321); description "Touring" 14/20 Regular `#647486` at (37, 347). **Radio on** 20×20 at (373, 334): white bg, border 1px `#8fb8e6`, round; inner dot `#8fb8e6`, inset `calc(20.83% - 0.58px)` ≈ 3.2px inside the border → ≈11.7px dot, centred. No divider under row 1.
  - Year block (21, 383, 388, 80): px 16, pb 16. "Choose a year" 14/20 Medium `#060a0e` at (37, 383). Chips row at y=415, h 32, gap 8 (wrap):
    - 2026 (37, 415, 59×32), 2025 (104, 415, 59×32), **2024 selected (171, 415, 57×32)**, 2023 (236, 415, 59×32), 2022 (303, 415, 59×32).
    - Unselected chip: white, border 1px `#c5ccd3`, radius full, px 12 (label at +13 incl. border), label 14/20 Medium `#060a0e`.
    - Selected chip: bg `#6a97ca`, **no border**, label 14/20 Medium white.
  - Row 2 (21, 463, 388, 78): "Honda NT700V Deauville" / "Touring"; **radio off** at (373, 492): white, border 1px `#c5ccd3`. Divider 1px `#e6eaef` at bottom (y=540, x 21..409).
  - Row 3 (21, 541, 388, 78): "Honda NT650V Deauville" / "Touring"; radio off at (373, 570). No divider.
- "Not listed" row (20, 644, 390, 20), centred, gap 4: "Not listed?" 14/20 Medium `#647486` at (126, 644) w72; "Enter Manually" 14/20 Medium `#060a0e` underlined at (202, 644) w102.
- Button "Add Motorcycle" enabled `#101f30`.

## 4. 189:17826 – Progress ring 75% "Getting your garage ready..."
Top section = status bar only (no nav bar, no pagination). Bottom = home indicator only.
- Ring group (55, 167, 320, 320), overflow clip:
  - Track: `ring-track.svg` 320×320 – full annulus, outer r 160, **stroke thickness 9.6px**, `#E6EAEF`.
  - Progress: `ring-progress-75.svg` 320×320 – same annulus thickness, `#B1CFF1`, a filled 270° arc starting at 12 o'clock and running **clockwise to 9 o'clock** (the top-left quarter shows the grey track). Flat (butt) ends. If you redraw as a stroked circle: r = 155.2, stroke-width 9.6, dasharray 75% of 2πr, start at −90°.
  - Photo: `moto-ring.webp` 280×280 at (75, 187) – already circular (transparent corners). 20px white gap between photo and ring's outer edge (ring inner edge at 9.6 → ~10.4px gap).
- Title "Getting your garage ready..." (20, 519, 390, 32) 24/32 SemiBold centred.
- Sub "75% done. This takes a few seconds." (20, 559, 390, 24) 16/24 **Regular** `#647486` centred.
- Setup steps card (20, 615, 390, 170): border 1px `#e6eaef`, radius 16, no fill (white).
  - Rows 388×56 at y = 616, 672, 728 (x=21), padding 16, gap 12. Icon 20×20 at (37, row_y+20); label 16/24 Medium `#060a0e` at (69, row_y+16).
  - Row 1 "Account created" – `icon-circle-check.svg` (done, `#00C65A`); divider 1px `#e6eaef` at y=671.
  - Row 2 "Honda NT1100 added" – circle-check; divider at y=727.
  - Row 3 "Ride options" – `icon-circle-dashed.svg` (pending, dashed ring, `#00C65A`); no divider.

## 5. 189:17841 – Progress ring 100% "Welcome to Riders Club!"
Same layout as 75%; differences:
- Track `ring-track.svg` still present underneath; progress `ring-progress-100.svg` is a **full annulus `#B9F8CF`** (`--success-ring`) covering it.
- Photo `moto-ring-green.webp` 280×280 at (75, 187): the **green tint is baked into the bitmap** (separate image from Figma, ~`#02944a` centre pixel), not a CSS overlay.
- White check `icon-check-big.svg` 76×76 at (177, 289) centred on the photo.
- Title "Welcome to Riders Club!"; sub "100% done."
- All three rows use circle-check (Row 3 "Ride options" now done).

## 6. 189:17857 – Onboarding - Home - Welcome_sheet
**There is no layered UI and no welcome sheet / modal layer (hidden or otherwise).** The frame contains exactly one child: rounded-rectangle "image 1" (189:17858) 430×932 with an image fill – a flattened screenshot of the Home screen. Exported as `home-flat.webp` (860×1864, 2×; tiny transparent rounded corners, keep alpha). Use it as a full-bleed `<img>` at (0,0,430,932).
Note the bitmap's own status bar reads "09:32" with a dynamic-island pill and a different font (looks like Inter/SF), unlike the 9:41 Noto bar elsewhere.

Content of the bitmap (coordinates **measured from the bitmap**, ±1px, for hotspot placement only):
- Header "Ne yapmak istersiniz?" bold ~28px, `#16161e`, left 16, baseline ≈ y 85.
- Card 1 (16, 103, 398, 305) radius ≈ 20, photo + dark bottom gradient: "Grup sürüşü planla" / "Rotayı belirleyin, sürücüleri davet edin." / outlined white pill button with flag icon "Planlamaya başla" (≈ 32, 352, 156, 40).
- Card 2 (16, 420, 192.5, 260): "Yol tarifi" / "Gideceğiniz yeri seçin" / pill with pin icon "Hedef seç" (≈ 28, 628, 108, 40).
- Card 3 (221, 420, 193, 260): "Hemen sür" / "Plansız sürüş" / pill with play icon "Sürüşü başlat" (≈ 233, 628, 123, 40).
- Card 4 (16, 692, 398, 114): bg `#f5f5f5`, border ≈ `#dfdfdf`, radius ≈ 20: "Buluşma planla" bold / "Yeri ve saati seçin, arkadaşlarınızı çağırın." / outlined dark pill with calendar icon "Buluşma oluştur" (≈ 33, 753, 139, 40); badge "YENİ" white text on `#fe7176` pill at top-right (≈ 359, 705, 42, 20).
- Tab bar from y ≈ 818 (top hairline), white: "Akış" (home icon), "Sürüşler" (route-pin icon), centre black rounded-square "RIDERS CLUB" logo (≈ 191, 815, 48, 48), "Gelen Kutusu" (chat icon), "Profil" (person icon). Labels ≈ `#8c8ca0`.
None of these are separate assets in Figma (no card photos, no tab icons, no logo layer) – they exist only inside the flattened bitmap. (`assets/common/logo.webp`, `flag.svg`, `map-pin.svg` exist from earlier work if a rebuilt version is ever needed.)

## 7. 189:18549 – 2.2 Email (Email journey)
Pagination: **4 steps** – [active pill x=175] [inactive 211] [inactive 227] [inactive 243].
- Title "What's your email?" (straight apostrophe); sub "We'll email you a 6-digit code to continue." 16/24 **Regular** `#647486`.
- Email input (20, 240, 390, 56), **focused/typing**: white, border 1px `#8fb8e6` + focus ring shadows, radius full, px 20, gap 12.
  - Value "deniz@example.com" 16/24 Medium `#060a0e` at (41, 256), width 158.
  - Caret 1×20 `#8fb8e6` at (199, 258).
  - Clear (x) icon 20×20 at (369, 258) `icon-clear.svg`.
  - No label, no info row (hidden).
- Button "Continue" **enabled** `#101f30`.

## 8. 189:18558 – Email code, keyboard open
Pagination: 4 steps – [completed dot x=175] [active pill 191..223] [inactive 231] [inactive 247].
- Title "Enter your code"; sub (16/24 Medium `#647486`): "We sent a 6-digit code to " + **"deniz@example.com"** (SemiBold, same colour) + ".".
- OTP row (20, 240, 390, 56), 6 circles 56×56, justify-between: x = 20, 86.8, 153.6, 220.4, 287.2, 354.
  - Filled (1–3): white, border 1px `#c5ccd3`, radius full, digit 24/32 SemiBold `#060a0e` centred: "4", "8", "2".
  - Focused (4th, x=220.4): border 1px `#8fb8e6` + focus ring shadows; caret 1×28 `#8fb8e6` left-aligned at padding 16 → x ≈ 237.4, y 254..282.
  - Empty (5, 6): white, border 1px `#c5ccd3`.
  - Info message under code is hidden.
- Resend row (20, 336, 390, 24), space-between: "Didn't get the code?" 14/20 Medium `#647486` at (20, 338); timer "02:59" 16/24 SemiBold `#12181e` at (368, 336) w42. (Hidden "Numarayı değiştir" button exists – ignore.)
- Button "Verify E-mail" at (20, 518, 390, 56) – **disabled**: bg `#c5ccd3`, label white. (Sits in a 0,506 430×80 frame, py 12 – it is above the keyboard, not in a Bottom section.)
- Keyboard (0, 586, 430, 346), bg `#e6eaef` (iOS 26 "Numbers and Punctuation" keypad, Code-Connect component – internal styles not exposed; values below are metadata + pixel samples):
  - Keys 134.22×50, **white `#ffffff`**, no visible shadow, corner radius ≈ 8.5 (estimated from the key raster, not given). Columns x = 7.67, 147.89, 288.11; rows y = 610, 666, 722, 778 (6px gaps).
  - Row 1: 1 2 3; row 2: 4 5 6; row 3: 7 8 9; row 4: [empty – no key, bg shows], 0, backspace.
  - Digit glyph: black, centred (text box 13×28 at key-relative (60.6, 10.5)); font is the iOS system font, size not exposed (looks ≈ 25px Regular). Letter sub-labels (ABC…) are **not shown**.
  - Backspace (no key background): `icon-backspace.svg` 23.11×19.70 at (342.78, 793.49), fill `#595959` (Figma uses mix-blend plus-darker).
  - Keyboard home indicator: bar 139×5 at (145.5, 919), black `#000`, radius 3 (different from the 128×4 app home indicator).

## 9. 189:18921 – Name and surname - Empty
Pagination: **6 steps** – [completed 159] [completed 175] [active pill 191..223] [inactive 231] [inactive 247] [inactive 263].
- Title "What's your name?"; sub "It will appear on your profile." 16/24 Medium `#647486`.
- Two empty inputs, gap 20: (20, 240, 390, 56) placeholder "First name"; (20, 316, 390, 56) placeholder "Last name". White, border 1px `#c5ccd3`, radius full, placeholder 16/24 Medium `#94a1af` at x=41 (y 256 / 332). No icons.
- Button "Continue" **disabled** (`#c5ccd3`, white label).

## 10. 189:19116 – Username (Email journey)
Identical to 189:17341 (same text, "studioscale" value, green "Username is available.", enabled Continue) **except pagination: 6 steps** – [completed 159] [completed 175] [completed 191] [active pill 207..239] [inactive 247] [inactive 263].

## 11. 189:18939 – Profile photo - Empty
Pagination: 6 steps – completed ×4 (159, 175, 191, 207), active pill (223..255), inactive (263).
- **Skip** button (359, 64, 55, 32): white bg, border 1px `#101f30`, radius full, px 12, label "Skip" 14/20 Medium ls 0.25px `#12181e`.
- Title "Add a profile photo"; sub "Other riders will see it on your profile." 16/24 Regular `#647486`.
- Add-photo circle (125, 240, 180, 180): bg `#fbfcfe`, border 1px **dashed** `#c5ccd3`, radius full; column centred, gap 8:
  - Camera icon 24×24 at (203, 304) `icon-camera.svg` (`#060A0E`).
  - "Add a photo" 14/20 Medium `#060a0e` at (174, 336) w82.
- Button "Add Photo" **disabled** (`#c5ccd3`, white label).

## 12. 189:19180 – Motorcycle - Search (Email journey)
Identical to 189:17437 in every element and coordinate **except pagination: 6 steps with the FIRST step active** – [active pill 159..191] then 5 inactive dots at 199, 215, 231, 247, 263 (the instance was left at its "1st" default; likely a design oversight – the logical state after Profile photo would be step 6 active / 5 completed).

---

## Journey pagination summary

| Screen | Google | Email |
|---|---|---|
| Email | – | 4 dots, step 1 active |
| Email code | – | 4 dots, step 2 active |
| Name | – | 6 dots, step 3 active |
| Username | 2 dots, step 1 active | 6 dots, step 4 active |
| Profile photo | – | 6 dots, step 5 active |
| Motorcycle | 2 dots, step 2 active | 6 dots, **step 1 active** (inconsistent) |
| Progress ring / Home | no pagination | no pagination |

Email & Email-code use 4 dots while the later Email steps use 6 – also inconsistent in the source.

---

## Assets

All in `/home/user/Edspace/walkthrough/assets/j/` unless marked common.

| File | What | Where used | Displayed size |
|---|---|---|---|
| `icon-check-circle-success.svg` | circle with check, `#00813A` | Username "available" info row (both journeys) | 16×16 |
| `icon-search.svg` | magnifier, `#647486` | Motorcycle search field | 20×20 |
| `icon-clear.svg` | circle-x, `#647486` | Motorcycle search clear; Email input clear | 20×20 |
| `ring-track.svg` | full annulus, 9.6 thick, `#E6EAEF` | Progress ring 75% & 100% | 320×320 |
| `ring-progress-75.svg` | 270° annulus arc (12→9 o'clock clockwise), `#B1CFF1` | Progress ring 75% | 320×320 |
| `ring-progress-100.svg` | full annulus, `#B9F8CF` | Progress ring 100% | 320×320 |
| `moto-ring.webp` | circular NT1100 coastal photo (RGBA, 560×560) | Progress ring 75% | 280×280 |
| `moto-ring-green.webp` | same photo, green-tinted, baked (RGBA, 560×560) | Progress ring 100% | 280×280 |
| `icon-check-big.svg` | white check mark | Progress ring 100%, over photo | 76×76 |
| `icon-circle-check.svg` | circle-check, `#00C65A` | Setup-steps rows (done) | 20×20 |
| `icon-circle-dashed.svg` | dashed circle, `#00C65A` | Setup-steps row 3 on 75% (pending) | 20×20 |
| `home-flat.webp` | flattened Home screenshot (860×1864, RGBA) | Home - Welcome_sheet | 430×932 |
| `icon-backspace.svg` | iOS delete.left glyph, `#595959` (extracted from the keyboard SVG export; it is an SF-Symbol text glyph in Figma) | Email-code keyboard | 23.11×19.70 |
| `icon-camera.svg` | camera, `#060A0E` | Profile photo circle | 24×24 |
| common `back.svg` | back arrow `#101F30` | all nav bars | 16×16 |
| common `signal.svg`, `wifi.svg`, `battery.svg` | status bar | all screens | 18×12, 16×12, 27×13 |

Not provided as assets (draw in CSS): radio on/off, chips, OTP boxes, caret, pagination pills, keyboard keys, buttons, home indicator bars.
