Status: pass

Page: index.html

| Gate | Result | Detail |
| --- | --- | --- |
| weight | pass | first load 174,585 B (limit 1,500,000); total 187,497 B (limit 4,000,000) |
| links | pass | all local files present, none from other sites |
| layout motion | pass | none |
| hidden content | pass | nothing starts hidden |

Browser (2026-12-13): pins at 768 px wide and 740 px tall or more, with motion allowed. Scrolling steps Listen, Cut, Pick at thirds of a 330vh section, and back again on the way up. Each beat's reveals play when that beat first shows. The pinned view fits 1440x900, 1024x740 and 800x1000. Below those sizes, or with reduced motion, the beats stay stacked and fully shown. No GSAP: CSS sticky plus one passive scroll listener. Still to check by eye (Stephen): smoothness in Safari, Chrome, Firefox and on a phone.
