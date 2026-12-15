# Design parity

For each route compare the same viewport, content, locale, theme, zoom and state. Wait for fonts and images. Disable nonessential motion only for snapshots. Compare header, component bounds, baseline, wrapping, color, icon size and placement. Investigate differences before updating baselines.

- Web: set lang and dir on the document, prefer logical properties and isolate mixed IDs with bdi. Preserve logo and media orientation. Use locale formatters for dates and amounts. Keep initial locale consistent across hydration.
- Mobile: keep native navigation and back behavior, safe areas, keyboard avoidance, dynamic text and reduced motion. Test the actual target for SwiftUI, Compose, Flutter or React Native. A desktop viewport cannot verify a native app.
- Dialog: open from the filtered queue, move focus inside, handle Escape, preserve the query, restore focus or fall back to a nearby item. For failure preserve the user's draft.
- Public gallery: reserve image dimensions, prioritize the visible hero, defer below-fold assets and supply descriptive alternatives. Test direct detail links and return navigation.

Check [WCAG 2.2](https://www.w3.org/TR/WCAG22/), [Core Web Vitals](https://web.dev/articles/vitals) and [W3C bidirectional text](https://www.w3.org/International/articles/inline-bidi-markup/). Separate field measurements from local lab results.
