import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from data import CATALOG, EXAMPLE_PROFILE
from engine import get, rank
from wallets import EXAMPLE_WALLETS, normalize, profile_from_wallets
from analytics import compute_metrics, track_analysis
import features as F

P = profile_from_wallets(EXAMPLE_PROFILE, [normalize(w) for w in EXAMPLE_WALLETS])
ROWS = rank(CATALOG, P)

def test_metrics():
    m = compute_metrics(CATALOG)
    assert m["programmes"] == 24 and m["by_scope"] == {"national": 6, "international": 18}
    assert m["total_participants"] > 20_000_000 and m["chains_covered"] >= 15
    assert track_analysis(CATALOG, ROWS)["digest"]

def test_features_count_and_watchlist():
    assert len(F.FEATURES) == 20
    assert len(F.f01_watchlist(CATALOG, P)) == 4

def test_alerts_and_gap():
    a = F.f02_deadline_alerts(CATALOG)
    assert sum(len(v) for v in a.values()) == 24 and a["URGENT"] == ["intl-zealy-sprints"]
    gap = F.f04_gap_plan(get("intl-binance-launchpool"), P)
    assert gap["hard_blockers"]  # US region exclusion is a hard blocker

def test_planners():
    assert F.f05_task_unlock_plan(CATALOG, P)
    b = F.f11_budget_plan(ROWS, 6)
    assert b["hours_used"] <= 6 and b["total_ev"] > 0
    cov = F.f06_wallet_coverage([normalize(w) for w in EXAMPLE_WALLETS], CATALOG)
    assert cov and cov[0]["covers"] >= 1

def test_exports_calendar_region():
    assert F.f09_export(ROWS, "csv").startswith("id,name,scope")
    assert "BEGIN:VCALENDAR" in F.f10_calendar(ROWS)
    us = F.f12_region_matrix(CATALOG, "US")
    assert "intl-binance-launchpool" in us["excluded"]
    assert "us-monad-testnet" in us["eligible"]

def test_risk_snapshot_diversity_dupes():
    assert F.f07_risk_score(get("us-monad-testnet")) < F.f07_risk_score(get("us-monad-testnet"), 90, "MALICIOUS")
    assert len(F.f08_snapshot(CATALOG)["sha256"]) == 64
    assert F.f15_diversity(CATALOG)["diversified"] is True
    assert F.f14_dupes(CATALOG) == []
    assert F.f13_chain_costs(CATALOG)["Ethereum"] == "high"

def test_dryrun_and_bundle(tmp_path):
    d = F.f17_dry_run(CATALOG, P)
    assert d["would_proceed"] + d["would_hold"] == 24
    assert all(not r["sealed"] for r in d["results"])
    b = F.f20_bundle(CATALOG, str(tmp_path / "none.jsonl"))
    assert b["ledger_verify"]["ok"] and "wallets.json" in b["note"]
