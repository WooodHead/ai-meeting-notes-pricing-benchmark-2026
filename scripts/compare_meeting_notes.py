#!/usr/bin/env python3
"""Compare verified December 2026 team pricing for Granola, Fireflies.ai, and Fathom.

Uses Python standard library only. Never estimates unlisted monthly billing rates.
"""
import argparse
import json
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "pricing-2026-12.json"


def compute_year1_cost(plan: dict, seats: int, billing: str, partner_offer: bool) -> dict:
    rate = plan["annual_usd"] if billing == "annual" else plan["monthly_usd"]
    max_seats = plan.get("max_seats")
    if max_seats is not None and seats > max_seats:
        return {
            "vendor": plan["vendor"],
            "plan": plan["plan"],
            "effective_seats": seats,
            "rate": None,
            "monthly_total": None,
            "year1_total": None,
            "note": f"Capped at {max_seats} member(s) (higher tier required)",
        }
    effective_seats = max(seats, plan["min_seats"])
    if rate is None:
        return {
            "vendor": plan["vendor"],
            "plan": plan["plan"],
            "effective_seats": effective_seats,
            "rate": None,
            "monthly_total": None,
            "year1_total": None,
            "note": "No public rate shown for this billing toggle / custom quote",
        }
    paid_months = 11 if (partner_offer and plan.get("partner_first_month_free")) else 12
    is_org_pool = plan.get("billing_unit", "seat") == "org_pool"
    monthly_total = rate if is_org_pool else (rate * effective_seats)
    year1_total = monthly_total * paid_months
    note = ""
    if is_org_pool:
        note = "Org credit pool (base 50 cr/mo, unlimited seats)"
    elif effective_seats > seats:
        note = f"Min {plan['min_seats']} seats billed"
    if paid_months == 11:
        note = (note + "; " if note else "") + "11 paid mo (100% off 1st mo partner offer)"
    return {
        "vendor": plan["vendor"],
        "plan": plan["plan"],
        "effective_seats": effective_seats,
        "rate": rate,
        "monthly_total": monthly_total,
        "year1_total": year1_total,
        "note": note,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="AI meeting notes Year-1 seat cost comparator (Dec 2026)")
    parser.add_argument("--seats", type=int, default=10, help="Active user seats (default: 10)")
    parser.add_argument("--billing", choices=["annual", "monthly"], default="annual", help="Billing cycle")
    parser.add_argument("--partner-offer", action="store_true", help="Apply Granola 100%% off 1st month partner offer")
    parser.add_argument("--bot-free", action="store_true", help="Filter to bot-free device-audio capture only")
    parser.add_argument("--need-video", action="store_true", help="Filter to plans with video recording replay")
    parser.add_argument("--need-mcp", action="store_true", help="Filter to plans with MCP/API access")
    parser.add_argument("--need-hipaa", action="store_true", help="Filter to HIPAA / BAA eligible tiers")
    parser.add_argument("--include-free", action="store_true", help="Include $0 free plans")
    args = parser.parse_args()

    if args.seats < 1:
        raise SystemExit("--seats must be >= 1")

    dataset = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    rows = []
    for plan in dataset["plans"]:
        if not args.include_free and plan["annual_usd"] == 0.0:
            continue
        if args.bot_free and not plan["capture_mode"].startswith("Bot-free"):
            continue
        if args.need_video and not plan["video_replay"]:
            continue
        if args.need_mcp and not plan["mcp_api"]:
            continue
        if args.need_hipaa and not plan["hipaa_baa"]:
            continue
        rows.append(compute_year1_cost(plan, args.seats, args.billing, args.partner_offer))

    rows.sort(key=lambda r: (r["year1_total"] is None, r["year1_total"] if r["year1_total"] is not None else 0.0))

    print(f"Verified dataset: {dataset['verified_date']} | Seats requested: {args.seats} | Billing: {args.billing}")
    print(f"{'Vendor':<14} {'Plan':<12} {'Seats':>5} {'$/seat':>8} {'$/mo':>9} {'Year 1':>10}  Notes")
    print("-" * 88)
    for r in rows:
        if r["year1_total"] is None:
            print(f"{r['vendor']:<14} {r['plan']:<12} {r['effective_seats']:>5} {'N/A':>8} {'N/A':>9} {'N/A':>10}  {r['note']}")
        else:
            print(
                f"{r['vendor']:<14} {r['plan']:<12} {r['effective_seats']:>5} "
                f"${r['rate']:>7.2f} ${r['monthly_total']:>8.2f} ${r['year1_total']:>9.2f}  {r['note']}"
            )


if __name__ == "__main__":
    main()
