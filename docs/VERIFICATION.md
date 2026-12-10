# Controlled local verification

Checked on 2026-12-10. Subject: an unchanged isolated copy of the existing early
ScrapeFlow desktop prototype. This is not a qualification of the current private
commercial candidate and does not establish a product release.

## Environment

macOS arm64, Python 3.13.7, PySide6/Qt 6.12.0, HTTPX 0.28.1, Beautiful Soup 4.15.0,
lxml 6.1.3, pandas 3.1.0, openpyxl 3.1.5, Playwright 1.64.1 and its installed
matching Chromium. The original older Qt environment failed to discover its Cocoa
platform plugin. Verification used the already-installed newer Qt environment
with its matching platform-plugin path; application source was not modified.
The font named Inter was unavailable, so Qt used its system fallback. No font was
added or distributed.

## Observations

| Area | Actual observation |
| --- | --- |
| Native window | Qt backend `cocoa`, visible window with an exposed native handle |
| Detection | Qt Analyze click fetched a real local HTTP page and detected Title/Price/URL and the next-page link |
| Native scrape | Qt Start click, actual QThread worker completion, two pages, six rows and three columns |
| Static HTTP/backend parity | HTTP and actual Chromium each returned exactly the six expected records |
| JavaScript fixture | Browser returned three DOM-inserted records; HTTP returned zero card records |
| CSV | Exporter file read back as the same six dictionaries |
| Excel | Workbook read back with matching cells, header bold, freeze A2 and filter A1:C7 |
| Project | Saved configuration loaded with an identical dataclass representation |
| Negative backend case | Local HTTP 404 produced a recorded backend error and no records |
| Source preservation | Both original files and the isolated runtime copy matched their starting hashes |

The final captures use a 1420 × 949 logical-pixel window at device scale 2. They
are widget captures from the actual exposed Cocoa window. They were visually
reviewed; the results capture shows all six rows. No image generation was used.

## Method boundaries

GUI input used Qt's QTest on the real native window, not an offscreen platform.
The HTTP catalog was a real loopback server, not an HTTP transport mock. Browser
checks used installed Chromium, not a fake browser. Exports and project save/load
used the actual app libraries directly; native save/open dialogs were not driven.
No unexpected error dialog occurred in the positive GUI scenario.

Only synthetic local pages were scraped. No external shop, account, credential,
Google API, payment service or trading system was used. The public fixture has
no external assets. The numeric detection confidence is an internal heuristic,
not an independently measured accuracy benchmark.

This does not establish behavior on arbitrary websites, cancellation/recovery,
error presentation in every GUI route, accessibility, other window sizes,
Windows/Linux parity, distribution rights for an app bundle, signing/notarization,
or release acceptance. The original commercial product gates were not changed.

## Public reproduction scope

Anyone can run the included standard-library catalog server and inspect its
static/dynamic HTML, the sample configuration and observed records. The private
application and private verification harness are not included, so this repository
does not offer an independently runnable desktop-app test suite. The JSON receipt
is a local observation record, not a signed or third-party verification.
