# Example test pyramid

For changing an appointment, test the transition rule in isolation. Then verify concurrent requests cannot confirm the same slot and that a failed change preserves the old booking. In a browser choose another time, simulate a conflict, recover and verify the result after reload.

Use role and accessible-name locators. Wait for the expected UI state instead of a fixed sleep. Separate tests with unique fixtures. Pin locale, fonts, device size, theme and reduced-motion settings for screenshots. Compare AR and EN at narrow and wide widths, zoom, keyboard and error recovery. For native targets use instrumented simulator or device evidence.

For performance compare repeated runs on the same setup against documented budgets. Identify cold versus warm caches. For flakiness retain logs and trace IDs with personal information redacted. A passing retry alone is insufficient.

See [Playwright testing practices](https://playwright.dev/docs/best-practices) and [WAI evaluation](https://www.w3.org/WAI/test-evaluate/).
