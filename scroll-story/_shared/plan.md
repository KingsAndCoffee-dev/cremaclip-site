# Scroll-tied design: plan for three targets (draft for Stephen's OK)

Status: draft. Nothing is built until Stephen OKs it. Research: Gemini 4 Carbon via Antigravity, 2026-12-13. Reviewed by Gemini 4 Neon; its 5 fixes and 4 cuts are applied. Reworked once more by Neon (low): 5 changes applied.

## Shared rules (all three)
- One story per target, told as you scroll. Pinned "scenes" only where they tell the story; everything else is a light reveal.
- Animate only `transform`, `opacity`, simple `clip-path`. No animated blur, no scroll-jacking, native scrollbar always works.
- Reduced motion: pinned scenes become a stacked static layout with one still frame each; nothing is ever left hidden at opacity 0.
- Keyboard, Cmd/Ctrl+F, screen readers and Page Down work; DOM order = reading order.
- Budgets: under 1.5 MB on first load and 4 MB total per page; no long frame sequences (short muted clips or a small sprite sheet instead). Pinned scenes off below 768 px wide (static frames instead).
- All text is in the page from the start (highlight it, never type it in), so Cmd/Ctrl+F and screen readers find it. A skip link jumps past every pinned scene.
- Each target gets its own git branch, its own ICM folder (`AGENTS.md`, `CONTEXT.md`, numbered stages with In / Do / Out / Check), and the two sites share one web check script with fixed pass/fail gates only: page weight, overflow, content visible with reduced motion, nothing animates layout properties. Smoothness is checked by eye, not by script. The app uses its existing verify suite.
- Media: only our own screen recordings and art. No stock footage, no copyrighted music.

## 1. cremaclip.com (`~/Developer/cremaclip-site`, branch `scroll-story`)
Brand: Night Roast (Stephen's apps). Calm, crafted, "coffee shop after hours". Mona Sans 800 headings, Outfit body, amber `#E8A33D` accent, radius ladder, no pills.
Tech: plain HTML/CSS plus GSAP ScrollTrigger (free licence, loaded deferred) as the one scroll engine for reveals and the pinned stage. No smooth-scroll library.
Decision 2026-12-13 (after stage 05, Stephen: "kinda boring"): all four punch-ups added. Scenes are scrubbed by scroll (--t per scene, rewinds), the hero is alive (stream drifts, playhead sweeps, app steam, headline words land), the clip plays as animated art, and the look is bolder (huge type, amber Local-first block, 87/100 and a 1-to-3 counter that count with scroll). The example clip is a full-court trick shot, not a rooftop fall (Stephen: too dark).
Decision 2026-12-13 (stage 04): reveals use a ~25-line script of our own (IntersectionObserver + one passive scroll listener) instead of GSAP: no download, no dependency, ~4 KB. Stage 05 tries the pinned stage the same way (CSS sticky + scroll progress); GSAP only if that falls short, and only after Stephen OKs the download.

Story, top to bottom:
1. **Pour** (hero): a long stream timeline, dark. As you start scrolling, a single amber line runs along it, like crema settling.
2. **Find the moment** (one pinned stage, at most 3 screens of scrolling, 3 beats):
   - Listen: the waveform and transcript slide past; words light up; three moments rise out of the timeline.
   - Cut: one moment snaps into a 9:16 frame; trim handles close in; caption words highlight in turn.
   - Pick: the score and why it was picked (hook, payoff) slide in beside it.
   Built from layered captures of the real app (SVG/PNG), moved with transform and opacity: less work, and it always matches the app.
3. **Ship**: Export / Upload / Publish versions fan out to platform frames, then settle.
4. **Local first**: a quiet section: runs on your Mac, light on your computer, cloud optional. Static numbers from our load tests, no motion.
5. **Download**: one clear call to action; no motion.
Stages: 01 storyboard (sketch frames, Stephen OKs) → 02 export real app UI layers → 03 build static layout (works with zero motion) → 04 add reveals → 05 add pinned scenes → 06 check (Safari, Chrome, Firefox, phone, reduced motion, budgets) → 07 Stephen reviews locally, then he publishes.

## 2. Kings & Coffee site (`~/Developer/kc-site`, branch `scroll-story`)
Brand: Kings & Coffee lane, not Night Roast. Energetic, hand-drawn, gamer-dad humour, game-keyed accents (GTA VI dusk, Warzone), crown marks, Chibi Stephen.
Host limits: the live site sits on a builder (Streamlabs). Step 00 runs first and decides the design: what the host allows (scripts, sticky, iframes). Build one self-contained block with namespaced classes. CSS scroll animations only inside `@supports (animation-timeline: view())`, so content shows by default. No GSAP and no smooth scroll: one engine, nothing the host can strip.

Story:
1. **Brew** (hero): the coffee-bean "o" in the wordmark spins once as you scroll; LIVE box slams in.
2. **The crown** (pinned): the Fuego Crown builds from three offset colour layers as you scroll.
3. **Highlights**: clip thumbnails slide past like a film strip (still images; one short muted clip plays on hover).
4. **Games**: GTA VI and Warzone panels with game-keyed colours, mask reveals.
5. **Merch**: product photos with a mask reveal; buy button always visible.
6. **Schedule and socials**: plain and fast.
Stages: 00 host check → 01 storyboard → 02 assets (own clips, art) → 03 static block → 04 reveals → 05 pinned scenes → 06 check (inside the host's preview) → 07 Stephen pastes it in.

## 3. Crema Clip app (`crema-clip`, two branches: `scroll-work-screens`, then `scroll-story-screens`)
Usability first: no pinned scenes inside work screens. Scroll tied to function. Use `motion` (already installed) `useScroll` / `useTransform` and CSS `position: sticky`. No new libraries. macOS 13 to 15 WebViews lack CSS scroll timelines, so use `motion` (falls back) or `@supports`.

Where:
1. **Library and job lists**: header collapses into a slim bar; scroll shadows under sticky headers. No decorative card motion.
2. **Clip review**: during playback the transcript follows the playhead; scrolling yourself pauses following and shows a "Follow playhead" button. Only a click seeks. Picked moments are marked in the scrollbar.
3. **Settings**: section titles stick; the left nav highlights the section in view.
4. **Onboarding / New page**: the one story screen: a short scroll from mug to first clip, coffee-mug steam cheap at idle (existing rule).
5. **Story view** (story-context feature): beats as a vertical scroll timeline with a sticky overview.
Follows DESIGN.md: fill-only selection, radius ladder, tokens only, Reduce motion shown as text and respected (250 ms crossfade fallback), holds up narrow, resized, full screen.
Tech split: CSS `sticky` plus `IntersectionObserver` for headers, lists and Settings; `motion` `useScroll` only for onboarding and the story view.
Branch A ships first: Library, Clip review, Settings (items 1 to 3). Branch B follows: Onboarding and Story view (items 4 and 5), so nothing waits on the story feature.
Stages (per branch): 01 Design mockups (Design bot, per DESIGN.md process) → 02 build screen by screen → 03 checks (tsc, tests, build, ui_check, design_scan, reduced motion; smoothness checked by eye) → 04 Stephen tests a local build.

## Order and cost
0. Kings & Coffee host check (minutes; settles what that site can do). 1. cremaclip.com (biggest payoff). 2. App, branch A then B. 3. Kings & Coffee build.
Antigravity use: research (1 call), Neon review (1 call), Neon low rework (1 call); building is done here. No paid services.

## What you may be missing
- **Storyboard sign-off**: the look of each scene should be OKed from sketches before code.
- **Real footage**: the sites need your own screen recordings and clips; I'll list exactly which.
- **Publishing**: cremaclip.com's domain is still waiting on you (GitHub Pages); kc-site goes in by your paste.
- **Brand split**: Kings & Coffee and Crema Clip must not look alike; they get separate designs on purpose.
