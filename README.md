# AI Meeting Notes Pricing Benchmark (December 2026)

Public, reproducible pricing dataset (19 verified plans) and zero-dependency Python calculator comparing **Granola**, **Fireflies.ai**, **Fathom**, **Otter.ai**, and **Krisp** across team sizes, billing cycles, workspace caps, capture modes, MCP/API access, and HIPAA/BAA tiers.

> **Disclosure:** Some links in this README are partner links. If you sign up through them, WindSeed may earn a referral fee or commission at no extra cost to you. Granola, Fireflies.ai, and Fathom were verified on official pricing pages on **2026-12-21**; Otter.ai and Krisp were verified on **2026-12-26**.

## Verified Pricing Snapshot (December 2026)

| Vendor | Plan | Monthly Billing | Annual Billing | Seat Limits | Capture Mode | Video Replay | MCP / API | HIPAA / BAA |
| --- | --- | ---: | ---: | --- | --- | :---: | :---: | :---: |
| **Granola** | Basic | `$0` | `$0` | 1+ | Bot-free (device audio) | No | No | No |
| **Granola** | Business | **`$14`** | **`$14`** | 1+ | Bot-free (device audio) | No | **Yes** | No |
| **Granola** | Enterprise | Sales quote | From **`$35`** | 50+ | Bot-free (device audio) | No | **Yes** | No |
| **Fireflies.ai** | Free | `$0` | `$0` | 1+ | Bot / upload / desktop | No | Yes | No |
| **Fireflies.ai** | Pro | `$18` | **`$10`** | 1+ | Bot / video recording | Yes | Yes | No |
| **Fireflies.ai** | Business | `$29` | `$19` | 1+ | Bot / video recording | Yes | Yes | No |
| **Fireflies.ai** | Enterprise | Annual only | `$39` | 1+ | Bot / video recording | Yes | Yes | **Yes** |
| **Fathom** | Free | `$0` | `$0` | 1+ | Bot or bot-free beta | Yes | No | No |
| **Fathom** | Team | Annual shown | **`$15`** | 2+ | Bot or bot-free beta | Yes | Yes | **Yes (std BAA)** |
| **Fathom** | Business | Annual shown | `$25` | 2+ | Bot or bot-free beta | Yes | Yes | **Yes (std BAA)** |
| **Fathom** | Enterprise | Annual only | `$35` | 2+ | Bot or bot-free beta | Yes | Yes | **Yes (custom BAA)** |
| **Otter.ai** | Basic | `$0` | `$0` | **Max 5** | Meeting bot | No | Yes | No |
| **Otter.ai** | Pro | `$16.99` | **`$8.33`** | **Max 5** | Meeting bot | No | Yes | No |
| **Otter.ai** | Business | `$30.00` | `$19.99` | **Max 25** | Meeting bot | No | Yes | No |
| **Otter.ai** | Enterprise | Custom | Custom | Unlimited | Meeting bot | Yes | Yes | **Add-on** |
| **Krisp** | Free | `$0` | `$0` | Unlimited | Desktop / noise cancel + bot | Yes | No | No |
| **Krisp** | Core | `$16` | **`$8`** | Unlimited | Desktop / noise cancel + bot | Yes | Yes | No |
| **Krisp** | Advanced | `$30` | `$15` | Unlimited | Desktop / noise cancel + bot | Yes | Yes | No |
| **Krisp** | Enterprise | Custom | Custom | 100+ (BAA) | Desktop / noise cancel + bot | Yes | Yes | **100+ seats** |

*Note:* Otter.ai showed a seasonal `"2027 Head Start Sale: 40% off Pro annual and Business annual"` banner on 2026-12-26; list rates are shown above. Confirm live promos, taxes, and recording consent laws directly at checkout.

## Worked 10-Seat Year-1 Totals (List Rates)

- **Monthly billing (10 seats):** **Granola Business** `$1,540` yr 1 w/ 1st mo free (`$140/mo`), Krisp Core `$1,920/yr` (`$160/mo`), Fireflies Pro `$2,160/yr` (`$180/mo`), **Otter.ai Business** `$3,600/yr` (`$300/mo` — *Pro caps at 5 members!*).
- **Annual billing (10 seats):** **Krisp Core** `$960/yr` (`$80/mo`), Fireflies Pro `$1,200/yr` (`$100/mo`), Granola Business `$1,540` yr 1 w/ 1st mo free (`$1,680` list), Fathom Team `$1,800/yr`, Krisp Advanced `$1,800/yr`, Otter.ai Business `$2,398.80/yr`.

## Quickstart CLI

Requires Python 3.9+ with standard library only:

```bash
python3 scripts/compare_meeting_notes.py --seats 5 --billing annual
python3 scripts/compare_meeting_notes.py --seats 10 --billing annual --partner-offer
python3 scripts/compare_meeting_notes.py --seats 10 --billing monthly --partner-offer
python3 scripts/compare_meeting_notes.py --seats 5 --need-hipaa
```

## Companion Calculator & Full Guides

*Disclosure: Partner links below may earn WindSeed a commission or referral fee at no extra cost to you.*

- **Interactive web calculator (all 5 tools):** [Meeting Notes Cost Calculator](https://scrapemath.windseed.app/meeting-math)
- **Granola vs Fireflies.ai vs Fathom (2026):** [Full Guide](https://windseed.app/blog/granola-vs-fireflies-fathom-2026-ai-meeting-notes-pricing)
- **Granola vs Otter.ai vs Krisp (2026):** [Full Guide](https://windseed.app/blog/granola-vs-otter-krisp-2026-ai-meeting-notes-pricing)
- **Program terms overview:** [Granola Partner Program on AffLedger](https://affledger.windseed.app/programs/granola)
- **Granola offer (100% off first month, partner link):** [Try Granola Business](https://windseed.app/go/granola?from=gh-meeting-bench&surface=github&placement=readme)

## Sources & Verification Notes

- [Granola Official Pricing](https://www.granola.ai/pricing) — verified 2026-12-21
- [Fireflies.ai Official Pricing](https://fireflies.ai/pricing) — verified 2026-12-21
- [Fathom Official Pricing](https://www.fathom.ai/pricing) — verified 2026-12-21
- [Otter.ai Official Pricing](https://otter.ai/pricing) — verified 2026-12-26
- [Krisp Official Pricing](https://krisp.ai/pricing/) — verified 2026-12-26

Always confirm current pricing, billing cycles, taxes, formal BAA terms, and local one-party or two-party recording consent rules directly with each vendor before purchasing or recording calls.

## License

MIT — see [LICENSE](LICENSE).
