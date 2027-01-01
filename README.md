# AI Meeting Notes Pricing Benchmark (Updated January 2027)

Public, reproducible pricing dataset (55 verified plans) and zero-dependency Python calculator comparing **Granola**, **Fireflies.ai**, **Fathom**, **Otter.ai**, **Krisp**, **Read AI**, **Notta**, **Fellow**, **Grain**, **tl;dv**, **Tactiq**, **Avoma**, **Circleback**, **MeetGeek**, and **Supernormal** across team sizes, billing cycles, workspace caps, capture modes, MCP/API access, and HIPAA/BAA tiers.

> **Disclosure:** Some links in this README are partner links. If you sign up through them, WindSeed may earn a referral fee or commission at no extra cost to you. **Granola**, **Fireflies.ai**, **Fathom**, **Otter.ai**, and **Read AI** were re-verified live on **2027-01-01** (no list-price changes vs December 2026; Fathom monthly pricing `$19` Team / `$34` Business now explicitly shown). Krisp was verified on **2026-12-26**; Notta on **2026-12-27**; MeetGeek & Supernormal on **2026-12-29**.
>
> **Quick Try — Granola (bot-free AI meeting notes, partner link):** [Get 100% off your first month](https://windseed.app/go/granola?from=gh-meeting-bench-2027&surface=github&placement=readme_top) *(new users; check official checkout terms).*

## Verified Pricing Snapshot (January 2027)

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
| **Fathom** | Team | **`$19`** | **`$15`** | 2+ | Bot or bot-free beta | Yes | Yes | **Yes (std BAA)** |
| **Fathom** | Business | **`$34`** | `$25` | 2+ | Bot or bot-free beta | Yes | Yes | **Yes (std BAA)** |
| **Fathom** | Enterprise | Annual only | `$35` | 2+ | Bot or bot-free beta | Yes | Yes | **Yes (custom BAA)** |
| **Otter.ai** | Basic | `$0` | `$0` | **Max 5** | Meeting bot | No | Yes | No |
| **Otter.ai** | Pro | `$16.99` | **`$8.33`** | **Max 5** | Meeting bot | No | Yes | No |
| **Otter.ai** | Business | `$30.00` | `$19.99` | **Max 25** | Meeting bot | No | Yes | No |
| **Otter.ai** | Enterprise | Custom | Custom | Unlimited | Meeting bot | Yes | Yes | **Add-on** |
| **Krisp** | Free | `$0` | `$0` | Unlimited | Desktop / noise cancel + bot | Yes | No | No |
| **Krisp** | Core | `$16` | **`$8`** | Unlimited | Desktop / noise cancel + bot | Yes | Yes | No |
| **Krisp** | Advanced | `$30` | `$15` | Unlimited | Desktop / noise cancel + bot | Yes | Yes | No |
| **Krisp** | Enterprise | Custom | Custom | 100+ (BAA) | Desktop / noise cancel + bot | Yes | Yes | **100+ seats** |
| **Read AI** | Free | `$0` | `$0` | 1+ | Meeting bot / desktop app | No | Yes | No |
| **Read AI** | Pro | `$19.75` | `$15.00` | 1+ | Meeting bot / desktop app | No | Yes | No |
| **Read AI** | Enterprise | `$29.75` | `$22.50` | 1+ | Meeting bot / desktop app | Yes | Yes | No |
| **Read AI** | Enterprise+ | `$39.75` | `$29.75` | **Min 5** | Meeting bot / desktop app | Yes | Yes | **Yes** |
| **Notta** | Free | `$0` | `$0` | **1 seat** (3-min cap) | Meeting bot / web ext | No | No | No |
| **Notta** | Pro | `$13.49` | **`$8.17`** | **1 seat** | Meeting bot / web ext | No | No | No |
| **Notta** | Business | `$27.99` | `$16.67` | **1–50** | Meeting bot / web ext | Yes | No | No |
| **Notta** | Enterprise | Custom | Custom | **51+** | Meeting bot / web ext | Yes | No | No |

*Note:* On **2027-01-01**, Otter.ai still displayed its seasonal `"2027 Head Start Sale: 40% off Pro annual and Business annual"` banner; Notta showed `"40% OFF"` promo badges on 2026-12-27 plus paid add-ons (Monolingual `$6` ann / `$10` mo, Bilingual `$9` ann / `$15` mo, Notta Brain Pro `$93.59/yr` / `$12.99/mo`). List rates are shown above. Confirm live promos, taxes, and recording consent laws directly at checkout.

## Worked 10-Seat Year-1 Totals (List Rates)

- **Monthly billing (10 seats):** **Granola Business** `$1,540` yr 1 w/ 1st mo free (`$140/mo`), Krisp Core `$1,920/yr` (`$160/mo`), Fireflies Pro `$2,160/yr` (`$180/mo`), Read AI Pro `$2,370/yr` (`$197.50/mo`), Notta Business `$3,358.80/yr` (`$279.90/mo` — *Pro caps at 1 seat!*), **Otter.ai Business** `$3,600/yr` (`$300/mo` — *Pro caps at 5 members!*).
- **Annual billing (10 seats):** **Krisp Core** `$960/yr` (`$80/mo`), Fireflies Pro `$1,200/yr` (`$100/mo`), Granola Business `$1,540` yr 1 w/ 1st mo free (`$1,680` list), Fathom Team `$1,800/yr`, Krisp Advanced `$1,800/yr`, Read AI Pro `$1,800/yr`, Notta Business `$1,999.90/yr`, Otter.ai Business `$2,398.80/yr`.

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

- **Interactive web calculator (all 7 tools):** [Meeting Notes Cost Calculator](https://scrapemath.windseed.app/meeting-math)
- **Granola vs Fireflies.ai vs Fathom (2026):** [Full Guide](https://windseed.app/blog/granola-vs-fireflies-fathom-2026-ai-meeting-notes-pricing)
- **Granola vs Otter.ai vs Krisp (2026):** [Full Guide](https://windseed.app/blog/granola-vs-otter-krisp-2026-ai-meeting-notes-pricing)
- **Granola vs Read AI vs Notta (2026):** [Full Guide](https://windseed.app/blog/granola-vs-read-ai-notta-2026-ai-meeting-notes-pricing)
- **Program terms overview:** [Granola Partner Program on AffLedger](https://affledger.windseed.app/programs/granola)
- **Granola offer (100% off first month, partner link):** [Try Granola Business](https://windseed.app/go/granola?from=gh-meeting-bench&surface=github&placement=readme)

## Sources & Verification Notes

- [Granola Official Pricing](https://www.granola.ai/pricing) — re-verified **2027-01-01**
- [Fireflies.ai Official Pricing](https://fireflies.ai/pricing) — re-verified **2027-01-01**
- [Fathom Official Pricing](https://fathom.video/pricing) — re-verified **2027-01-01** (`$19` Team / `$34` Business monthly rates added)
- [Otter.ai Official Pricing](https://otter.ai/pricing) — re-verified **2027-01-01**
- [Krisp Official Pricing](https://krisp.ai/pricing/) — verified 2026-12-26
- [Read AI Official Pricing](https://www.read.ai/plans-pricing) — re-verified **2027-01-01**
- [Notta Official Pricing](https://www.notta.ai/en/pricing) — verified 2026-12-27

Always confirm current pricing, billing cycles, taxes, formal BAA terms, and local one-party or two-party recording consent rules directly with each vendor before purchasing or recording calls.

## License

MIT — see [LICENSE](LICENSE).

## Fellow & Grain Addendum (Verified December 27, 2026)

| Vendor | Plan | Monthly | Annual | Seat Rules | Key Limits & Features |
| --- | --- | ---: | ---: | --- | --- |
| **Fellow** | Free | `$0` | `$0` | Per user | **5 AI notes & 5 recordings lifetime/user** |
| **Fellow** | Team | `$11` | `$7` | Per user | **10 AI notes & 10 recordings/user/mo**, Notion/Confluence, API |
| **Fellow** | Business | `$23` | `$15` | Per user | Unlimited notes & recordings, Salesforce/HubSpot CRM, bot avatar, API |
| **Fellow** | Enterprise | — | `$25` | **10-user min** | Domain control, SCIM, org analytics, AI CRM updates |
| **Grain** | Free | `$0` | `$0` | 1 user | **45-min max/meeting**, 30-day history, bot-free desktop app, Basic MCP |
| **Grain** | Pro | `$19` | `$15` | 1 user | 4-hr max/meeting, unlimited history, custom AI notes |
| **Grain** | Business | `$39` | `$29` | **2-seat min** | 8-hr max/meeting, **Advanced MCP**, API/webhooks, Free Lite seats |

- **10-seat worked guide:** [Granola vs Fellow vs Grain (2026)](https://windseed.app/blog/granola-vs-fellow-grain-2026-ai-meeting-notes-pricing) — Granola Business (`$1,540` Year 1 with 100% off first month) beats Fellow Business (`$1,800` ann / `$2,760` mo) and Grain Business (`$3,480` ann / `$4,680` mo).
- **Sources:** [Fellow Pricing](https://fellow.app/pricing/) · [Grain Pricing](https://grain.com/pricing)

## tl;dv & Tactiq Addendum (Verified December 27, 2026)

| Vendor | Plan | Monthly | Annual | Seat Rules | Key Limits & Features |
| --- | --- | ---: | ---: | --- | --- |
| **tl;dv** | Free | `$0` | `$0` | Per user | Unlimited video recordings & transcription (100+ langs); **10 AI notes**, 10 Ask AI queries |
| **tl;dv** | Pro | `$29` | `$18` | Per user | Unlimited AI notes & uploads, custom templates, 5,000+ integrations, **MCP server, API & webhooks** |
| **tl;dv** | Business | `$39` | `$29` | Per user | Multi-meeting AI insights, scheduled AI reports, playbook monitoring, objection handling |
| **Tactiq** | Free | `$0` | `$0` | **1 user** | 5 AI credits/mo, 10 transcripts/mo |
| **Tactiq** | Pro | `$12` | `$8` | **1 user** | 10 AI credits/mo, unlimited transcripts |
| **Tactiq** | Team | `$20` | `$16.67` | **1–20 users** | Unlimited AI credits, auto-share transcripts, priority support; no MCP or SAML SSO |
| **Tactiq** | Business | `$40` | `$29.17` | **20–200 users** | SAML SSO, advanced data retention, **Tactiq MCP beta & Claude Connector beta** |

- **10-seat worked guide:** [Granola vs tl;dv vs Tactiq (2026)](https://windseed.app/blog/granola-vs-tldv-tactiq-2026-ai-meeting-notes-pricing) — Granola Business (`$1,540` Year 1 with 100% off first month) beats tl;dv Pro (`$2,160` ann / `$3,480` mo), tl;dv Business (`$3,480` ann / `$4,680` mo), and Tactiq Team (`$2,000.40` ann / `$2,400` mo).
- **Sources:** [tl;dv Pricing](https://tldv.io/pricing/) · [Tactiq Pricing](https://tactiq.io/pricing)

## Avoma & Circleback Addendum (Verified December 27, 2026)

| Vendor | Plan | Monthly | Annual | Seat Rules | Key Limits & Features |
| --- | --- | ---: | ---: | --- | --- |
| **Avoma** | Startup | `$29` | `$19` | Up to 25 recorders; **free viewers** | Video recording, 1:1 scheduler, CRM auto-save, dialer integration |
| **Avoma** | Organization | `$39` | `$29` | Up to 100 recorders; **free viewers** | Custom AI topics, group/round-robin scheduler, API & webhooks |
| **Avoma** | Enterprise | — | `$39` | **10-seat min**; **free viewers** | Annual only, SSO, DPAs, **HIPAA**; CI/RI add-ons extra (`$19–$29` ann) |
| **Circleback** | Free | `$0` | `$0` | 2 teams | Bot-free desktop + Apple Watch + **API/MCP/CLI**, 30-day history |
| **Circleback** | Pro | `$18` | `$15` | 5 teams | Unlimited history, 1-yr storage, Notion/HubSpot/Salesforce/Attio/webhooks |
| **Circleback** | Business | `$29` | `$25` | Unlimited teams; **free viewers** | Admin/member roles, custom retention, 2-yr storage |
| **Circleback** | Enterprise | — | `$35` | Volume discounts | Annual only, SSO/SCIM, **HIPAA**, unlimited storage, invoice/PO |

- **10-seat worked guide:** [Granola vs Avoma vs Circleback (2026)](https://windseed.app/blog/granola-vs-avoma-circleback-2026-ai-meeting-notes-pricing) — Granola Business (`$1,540` Year 1 with 100% off first month) beats Circleback Pro (`$1,800` ann / `$2,160` mo), Avoma Startup (`$2,280` ann / `$3,480` mo), Circleback Business (`$3,000` ann / `$3,480` mo), and Avoma Organization (`$3,480` ann / `$4,680` mo).
- **Sources:** [Avoma Pricing](https://www.avoma.com/pricing) · [Circleback Pricing](https://circleback.ai/pricing)

## MeetGeek & Supernormal Addendum (Verified December 29, 2026)

| Vendor | Plan | Monthly | Annual | Billing Unit & Seat Rules | Key Limits & Features |
| --- | --- | ---: | ---: | --- | --- |
| **MeetGeek** | Basic | `$0` | `$0` | Per user | 3 hrs/mo (max 2 hrs/call), bot-free recording, 3-mo transcript, **API & MCP** |
| **MeetGeek** | Pro | `$15.99` | `$9.99` | Per user | **20 hrs/mo** (`$0.50`/extra hr), 1-yr transcript, CRM sync, Zapier/Make/n8n |
| **MeetGeek** | Business | `$27` | `$17` | Per user | Unlimited transcription, 12-mo **HD video storage**, team spaces, 14-day free trial |
| **MeetGeek** | Enterprise | Custom | Custom | Custom | SSO/SCIM, zero/custom retention, **HIPAA BAA on annual plans** |
| **Supernormal** | Free | `$0` | `$0` | Org credit pool | 5 daily / 15 monthly credits, unlimited rooms, connect Claude & ChatGPT |
| **Supernormal** | Team | `$20` | `$18` | **Unlimited seats** (org pool) | Base **50 credits/mo** (selector up to 500), 2-yr rollover, remove badge |
| **Supernormal** | Business | `$40` | `$36` | **Unlimited seats** (org pool) | Base **50 credits/mo**, SSO, audit logs, data retention; page shows HIPAA badge (confirm signed BAA) |

- **10-seat worked guide:** [Granola vs MeetGeek vs Supernormal (2026)](https://windseed.app/blog/granola-vs-meetgeek-supernormal-2026-ai-meeting-notes-pricing) — Granola Business (`$1,540` Year 1 with 100% off first month) beats MeetGeek Business (`$2,040` ann / `$3,240` mo) and MeetGeek Pro monthly (`$1,918.80`); MeetGeek Pro annual (`$1,198.80`) is cheaper only if every seat stays under 20 hrs/mo. Supernormal's headline rates cover its base 50 cr/mo shared pool across unlimited seats.
- **Sources:** [MeetGeek Pricing](https://meetgeek.ai/pricing) · [Supernormal Pricing](https://www.supernormal.com/pricing)
