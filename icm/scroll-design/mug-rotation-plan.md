# Rotating Coffee Mug Website & App Mug Expansion Plan

**Status:** Draft plan for Stephen's morning review (nothing built yet).  
**Targets:** `cremaclip.com` (`~/Developer/cremaclip-site`, branch `scroll-story`) + Crema Clip app (`~/Developer/crema-clip/web/public/mug/variants/`).

---

## 1. Current App Mug Inventory (`crema-clip`)

- **Count:** **34** mug variants (`web/public/mug/variants/mug-01.webp` … `mug-36.webp`) + `mug-photo.png` fallback.
- **Selection:** `web/lib/mug-variants.ts` stores `lastMugId` in `localStorage` so every app launch picks a different mug than the last one, with optional user pins (`mug-pins.ts`).
- **Metadata:** Each mug has `steam`, `steamOrigin`, `rim`, `coffee`, `coffeeColor`, and `base` in `web/lib/mug-steam-origins.json` so the WebGL film visualizer (`intro.ts`) can dive straight into that exact mug.
- **Do we need more mugs in the app?**
  - **Core coffee:** 34 is already strong — no need to pad with generic coffee cups.
  - **Fun variety (YES):** Adding **8–10 rare "non-coffee hot beverages in mugs"** (weighted so classic coffee stays ~80% of visits and fun drinks appear ~20% as random surprises) makes both the app and `cremaclip.com` feel alive and memorable, at `< 1 MB` total WebP cost.

---

## 2. Bot Mug Submissions (Pick Your Favorites!)

### Weighting System (App + Website)
| Tier | Weight | Behavior |
| --- | --- | --- |
| **Classic Coffee (existing 34)** | **80%** | Everyday Night Roast core — espresso, crema, latte art, pour-over, ceramic diner mugs. |
| **Rare Hot Beverages (new 8–10)** | **20%** | Delightful random visits; never repeats twice in a row (`lastMugId`). |

### Antigravity's Submissions (Night Roast Craft + Cozy Classics)
1. **Campfire Hot Cocoa** — dark stoneware mug, toasted mini marshmallows + cocoa dust, rich chocolate `#3B2314` surface.
2. **Spiced Apple Cider** — matte terracotta mug, cinnamon stick resting on the rim + star anise float, warm amber `#B86B28` surface.
3. **Ceremonial Matcha Latte** — speckled cream Japanese ceramic mug, velvety jade-green microfoam `#6A8E4E` with a single fern leaf.
4. **London Fog (Earl Grey Latte)** — slate-blue glazed mug, creamy vanilla foam `#D8CBB8` + tiny dried lavender buds.
5. **Dirty Chai** — ribbed espresso-brown mug, frothy spiced milk `#C49A6C` with ground nutmeg swirl.

### Bonus Fun / Wildcard Submissions (Extra Random, Lower Weight ~5%)
6. **Golden Milk (Turmeric Latte)** — matte charcoal mug, glowing saffron-gold foam `#E0A42B` (looks killer in Night Roast dark mode!).
7. **Peppermint Mocha (Winter/Late-Night)** — dark emerald ceramic mug, whipped cream peak + crushed candy cane flecks.
8. **Chamomile Honey Tea** — clear double-walled glass mug, golden tea `#D49B35` + floating chamomile blossom + lemon twist.
9. **Mexican Hot Chocolate (Abuelita)** — hand-painted clay mug, frothy spiced dark cocoa `#4A2511` + cinnamon stick.
10. **Ramen Broth / Midnight Soup Mug (Ultra-Rare 1% Easter Egg)** — chunky diner mug with steaming golden broth + scallion rings (pure late-night editor humor).

> **Note on generation:** Per our rules, we'll generate **1 sample mug first** for your OK before batching the rest (max 20 images/window, WebP `< 90 KB` each, matching existing `mug-steam-origins.json` framing).

---

## 3. `cremaclip.com` Rotating-Mug Scroll Story

### Core Concept: "Orbit the Mug"
Instead of a static landing page, the **centerpiece mug** (randomly chosen on every visit using the same `lastMugId` + 80/20 rarity logic as the app) anchors the viewport while the story unfolds around it as you scroll:

1. **Hero — Pour & Greet:**
   - The visit's mug sits front-and-center on the Night Roast surface (`#141210`) with subtle CSS steam wisps and a tiny caption tag showing what's in the mug (e.g., *"Tonight's pour: Spiced Apple Cider"* — plain text, no pills).
   - One clear CTA: **Download for Mac & Windows** + subtle *"Pour another"* button to re-roll the mug on demand.
2. **Chapter 1 — Drop In (Scroll 1×):**
   - As you scroll, a stream timeline ribbon arcs into the mug; the mug gently tilts/scales (`transform` only) and amber crema ripples outward.
3. **Chapter 2 — Find the Moment (Pinned Stage, ≤ 2.5 screens):**
   - The mug slides to the left margin (acting as a live progress ring) while 3 real app UI layers glide in on the right: **Listen** (transcript highlight) → **Cut** (9:16 crop + captions) → **Pick** (hook/payoff score).
4. **Chapter 3 — Local First & Download (Unpinned, Calm):**
   - The mug settles quietly beside the real local-first speed/privacy numbers and the final Download button.

### Technical Guardrails (Zero Bloat)
- **First-load budget:** `< 1.5 MB` — only the **1 selected mug WebP** (`~60–90 KB`) is fetched per visit (never preload all 44 mugs!).
- **Motion:** Only `transform` and `opacity` (GSAP ScrollTrigger deferred, no scroll-jacking, native scrollbar intact).
- **Reduced motion (`prefers-reduced-motion`):** Static stacked layout with the visit's mug; zero hidden `opacity: 0` elements.
- **Mobile (`< 768 px`):** Pinned stage turns off automatically; clean vertical cards with the mug at top.

---

## 4. Next Steps (Waiting on Your Morning OK)
1. **Pick which mug submissions** (1–10) you want added to the app + website.
2. **OK the rotating-mug scroll structure** above (and whether you want the *"Pour another"* re-roll button in the hero).
3. Once approved, we'll generate 1 sample mug for your visual OK, then build `cremaclip.com` on branch `scroll-story`.
