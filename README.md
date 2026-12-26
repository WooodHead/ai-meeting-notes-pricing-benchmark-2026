# AI Meeting Notes Pricing Benchmark (December 2026)

Public, reproducible pricing dataset and zero-dependency Python calculator comparing **Granola**, **Fireflies.ai**, and **Fathom** across team sizes, billing cycles, capture modes, MCP/API access, and HIPAA/BAA tiers.

> **Disclosure:** Some links in this README are partner links. If you sign up through them, WindSeed may earn a referral fee or commission at no extra cost to you. All pricing figures were copied from official vendor pricing pages verified on **2026-12-21**.

## Verified Pricing Snapshot (2026-12-21)

| Vendor | Plan | Monthly Billing | Annual Billing | Min Seats | Capture Mode | Video Replay | MCP / API | HIPAA / BAA |
| --- | --- | ---: | ---: | ---: | --- | :---: | :---: | :---: |
| **Granola** | Basic | `$0` | `$0` | 1 | Bot-free (device audio) | No | No | No |
| **Granola** | Business | **`$14`** | **`$14`** | 1 | Bot-free (device audio) | No | **Yes** | No |
| **Granola** | Enterprise | Sales quote | From **`$35`** | 50 | Bot-free (device audio) | No | **Yes** | No |
| **Fireflies.ai** | Free | `$0` | `$0` | 1 | Bot / upload / desktop | No | Yes | No |
| **Fireflies.ai** | Pro | `$18` | **`$10`** | 1 | Bot / video recording | Yes | Yes | No |
| **Fireflies.ai** | Business | `$29` | `$19` | 1 | Bot / video recording | Yes | Yes | No |
| **Fireflies.ai** | Enterprise | Annual only | `$39` | 1 | Bot / video recording | Yes | Yes | **Yes** |
| **Fathom** | Free | `$0` | `$0` | 1 | Bot or bot-free beta | Yes | No | No |
| **Fathom** | Team | Annual shown | **`$15`** | 2 | Bot or bot-free beta | Yes | Yes | **Yes (std BAA)** |
| **Fathom** | Business | Annual shown | `$25` | 2 | Bot or bot-free beta | Yes | Yes | **Yes (std BAA)** |
| **Fathom** | Enterprise | Annual only | `$35` | 2 | Bot or bot-free beta | Yes | Yes | **Yes (custom BAA)** |

## Worked 10-Seat Year-1 Totals

| Scenario | Granola Business | Fireflies.ai Pro | Fireflies.ai Business | Fathom Team | Fathom Business |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Annual billing (10 seats)** | `$1,680/yr` (`$1,540` w/ 1st mo free offer) | **`$1,200/yr`** | `$2,280/yr` | `$1,800/yr` | `$3,000/yr` |
| **Monthly billing (10 seats)** | **`$1,680/yr`** (`$1,540` w/ 1st mo free offer) | `$2,160/yr` (`$180/mo`) | `$3,480/yr` (`$290/mo`) | Annual rate shown | Annual rate shown |

## Quickstart CLI

Requires Python 3.9+ with standard library only:

```bash
python3 scripts/compare_meeting_notes.py --seats 10 --billing annual --partner-offer
python3 scripts/compare_meeting_notes.py --seats 10 --billing monthly --partner-offer
python3 scripts/compare_meeting_notes.py --seats 5 --need-hipaa
python3 scripts/compare_meeting_notes.py --seats 1 --bot-free --need-mcp
```

## Companion Calculator & Full Guide

*Disclosure: Partner links below may earn WindSeed a commission or referral fee at no extra cost to you.*

- **Interactive web calculator:** [Meeting Notes Cost Calculator](https://scrapemath.windseed.app/meeting-math)
- **Full comparison article:** [Granola vs Fireflies.ai vs Fathom (2026)](https://windseed.app/blog/granola-vs-fireflies-fathom-2026-ai-meeting-notes-pricing)
- **Program terms overview:** [Granola Partner Program on AffLedger](https://affledger.windseed.app/programs/granola)
- **Granola offer (100% off first month, partner link):** [Try Granola Business](https://windseed.app/go/granola?from=gh-meeting-bench&surface=github&placement=readme)

## Sources & Verification Notes

- [Granola Official Pricing](https://www.granola.ai/pricing) — verified 2026-12-21
- [Fireflies.ai Official Pricing](https://fireflies.ai/pricing) — verified 2026-12-21
- [Fathom Official Pricing](https://www.fathom.ai/pricing) — verified 2026-12-21

Always confirm current pricing, billing cycles, taxes, formal BAA terms, and local one-party or two-party recording consent rules directly with each vendor before purchasing or recording calls.

## License

MIT — see [LICENSE](LICENSE).
