# ScrapeFlow — Desktop Data Extraction Showcase

A portfolio showcase of an existing Python / PySide6 desktop scraping prototype:
configure CSS fields, collect paginated records and inspect structured results.

**Repository scope:** real desktop captures, observed results and a runnable
synthetic catalog. The private application's source code and binaries are not
included. This showcases an early local prototype, not a product download or
commercial release.

![ScrapeFlow running natively on macOS, with six synthetic records from two local pages](docs/images/native-results.png)

## Demonstrated workflow

1. Enter the local fixture URL and analyze its repeated item structure.
2. Review detected Title, Price and URL fields, including text/attribute rules.
3. Run extraction across two linked pages with a background Qt worker.
4. Inspect six records in the table, matching the controlled catalog exactly.
5. Export the same records and verify CSV/Excel contents; save and reload the
   extraction configuration.

Rule-based field detection, CSS extraction, relative-link resolution, pagination,
HTTP requests and a Playwright browser path are present in the observed prototype.
The browser path also extracted three records inserted by JavaScript in a
separate local fixture. These are observed examples, not arbitrary-site coverage
or a measured detection-accuracy claim.

## Inspect the evidence

| Material | What it contains |
| --- | --- |
| [Native field editor](docs/images/native-fields.png) | Actual visible macOS Qt window after detection |
| [Extracted records](docs/sample-results/records.json) | Six invented records extracted by the app |
| [Observed CSV](docs/sample-results/results.csv) | CSV exporter output from those same records |
| [Sample project](demo/project.json) | Loopback URL, selectors and two-page limit |
| [Verification notes](docs/VERIFICATION.md) | Exact environment, methods, observations and limits |
| [Observation receipt](docs/verification.json) | Recorded local check results; not a release certificate |

The names and prices are invented fixture data. They do not describe a real shop,
customer, transaction or commercial result. Screenshots were captured from the
running native application, not generated mockups or offscreen-only renders.

## Run the public catalog

The fixture server uses Python's standard library and binds only to loopback.
No API keys, package installation or external website is needed.

```sh
python3 demo/serve_catalog.py
# http://127.0.0.1:4751/page-1.html
# http://127.0.0.1:4751/dynamic.html
```

The normal catalog has three cards per page and six records total. The dynamic
fixture adds three cards after 100 ms. Its HTTP HTML initially has no card nodes;
the browser-rendered DOM contains them. `demo/project.json` documents the static
catalog's selectors. The catalog server does not contain a scraping engine and
does not launch or install the private desktop app. Product links are extraction
samples, not implemented storefront detail pages. Stop the server with Ctrl+C.

## What was verified

On macOS arm64 with Python 3.13.7 and PySide6/Qt 6.12.0, an unmodified copy of the
early prototype was shown using Qt's native `cocoa` backend. Qt test input clicked
Analyze and Start; the real worker fetched the two local pages and populated a
six-row, three-column table. Source hashes were checked unchanged.

Both HTTP and actual Chromium modes returned the expected static records. The
JavaScript fixture yielded three browser records and zero HTTP records. Export
and configuration round trips were checked through actual library calls. Native
file-picker interaction was not automated. See the verification notes for the
exact distinction and runtime versions.

## Scope and rights

This is a focused, controlled demonstration. Cancellation, hostile/untrusted
sites, security hardening, full accessibility, cross-platform installation,
packaging and commercial release readiness were not qualified here. Sidebar
labels and the historical version label in screenshots do not establish that
all corresponding product features are implemented or released.

No private repository history, application code, credentials, licensing keys,
customer exports, databases or application bundles are distributed by this
showcase. No license to the private application is granted. Runtime provenance
and third-party metadata are recorded in [third-party notices](THIRD_PARTY_NOTICES.md).
