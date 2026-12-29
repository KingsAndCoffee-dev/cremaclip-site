# 00 · Kings & Coffee / Streamlabs
**In** — Duplicate draft or unpublished preview. Record browser, viewport and date.
**Do** — Try one isolated .kc-story block. Never publish or change live settings.
**Out** — Record pass, fail or unknown beside each test, with preview evidence.
**Check** — Choose the simplest supported layout below. All tests currently pending.

- [ ] Insert a heading, text link and scoped style. Save draft and reopen.
      Verify markup, amber test border, link focus and unchanged site navigation.
- [ ] Try an inline script changing only the heading's test text.
      Compare preview text and console errors. Keep production script-free.
- [ ] Embed an owned HTTPS test page. Check sandbox restrictions, resizing and keyboard exit.
      Record blocked frames or nested scrollbars.
- [ ] Give a two-screen wrapper a sticky heading below the host header.
      Verify it holds then releases during normal page scrolling.
      Inspect ancestor overflow and any iframe clipping if it fails.
- [ ] Inside @supports (animation-timeline: view()), test a small transform.
      Verify scroll progress both ways. Disable the rule and confirm full visibility.
- [ ] Test owned SVG, images and muted hover video with a still poster.
      Confirm touch users see the poster and merch links remain reachable.
- [ ] Check desktop and 375px preview, reduced motion, Tab, Find and Page Down.
      Confirm skip link bypasses the crown and no horizontal overflow occurs.
- [ ] Measure added bytes in Network. Target under 1.5 MB initially, 4 MB total.

**Decision** — Prefer scoped inline HTML/CSS. Pin only if sticky and timelines work.
Below 768px or with reduced motion, stack stills. Use static content when uncertain.
If styles are stripped, try an allowed responsive iframe without nested scrolling.
Otherwise use native builder sections. Never depend on scripts or GSAP.

Chosen layout ___   Evidence ___   Remaining unknowns ___
