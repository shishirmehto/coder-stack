---
name: go-best-practices
description: Go best practices for lifecycle, concurrency, config, logging, and tests. Use when reading or editing any .go file.
paths: ["**/*.go"]
disable-model-invocation: true
---

# Go best practices

Follow the repository's own conventions first. Apply a rule below where the repository has no pattern of its own, and do not restructure working code just to match it.

| Rule | Summary |
|------|---------|
| Minimal main | `main.go` calls one entry function and nothing else. Gate diagnostics such as pprof behind an env var. |
| One bootstrap path | Every mode (interactive, headless, test) shares one initialization function. Two paths drift. |
| Ordered shutdown | Cancel dependents before their dependencies. Then run independent cleanup in parallel under one timeout context, and wait for it. |
| Never block the sender | Fan out with non-blocking sends and a documented drop policy. Log drops at debug level. Where losing an event is a bug, use a queue with backpressure instead. |
| Test concurrency mechanically | `testing/synctest` for deterministic time, `goleak` for leaked goroutines, and a regression test for each deadlock you fix. |
| Explicit config precedence | Global, then project (closest directory wins), then flags. |
| Central platform paths | One function per path concern. Resolve env override, then XDG, then the platform default. |
| Redact debug logs | Wrap `http.RoundTripper`. Drop auth, cookie, key, and token headers, and keep query strings out of logged URLs. |
| Golden test matrices | Cross dimensions such as layout, theme, and size as parallel subtests. Sweep ranges to catch off-by-one errors. |
| Focused linters | Enable linters that catch real bugs. Always run tests with `-race`. |

Read [`references/patterns.md`](references/patterns.md) for a code example of each rule. For the rules that hold in any typed language, see the **type-system-discipline** principle skill.
