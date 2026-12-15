"""CP4 · So có cặp trước và sau khi sửa, trên CÙNG manifest (Video L3, N20, N23)."""
from __future__ import annotations

import math
from math import comb


def paired_table(before: dict[str, bool], after: dict[str, bool]) -> dict[str, int]:
    """Bảng 2×2 theo case (pass^k). Chỉ xét case có ở cả hai bên.

    Khoá: both_pass, both_fail, fixed (trượt -> đạt), broken (đạt -> trượt).
    """
    counts = {"both_pass": 0, "both_fail": 0, "fixed": 0, "broken": 0}
    for cid in set(before) & set(after):
        b, a = bool(before[cid]), bool(after[cid])
        if b and a:
            counts["both_pass"] += 1
        elif not b and not a:
            counts["both_fail"] += 1
        elif not b and a:
            counts["fixed"] += 1
        else:
            counts["broken"] += 1
    return counts


def mcnemar_exact_p(fixed: int, broken: int) -> float:
    """p-value hai phía của kiểm định McNemar chính xác (nhị thức, p = 0,5). Không có cặp lệch -> 1.0."""
    n = fixed + broken
    if n <= 0:
        return 1.0
    k = min(fixed, broken)
    tail = sum(comb(n, i) for i in range(k + 1)) / (2 ** n)
    return min(1.0, 2.0 * tail)


def same_manifest(sha_before: str, sha_after: str, frozen_sha: str) -> bool:
    """Luật "không dời cột gôn": cả hai lần chạy dùng đúng manifest đã đóng băng."""
    sb = (sha_before or "").strip()
    sa = (sha_after or "").strip()
    sf = (frozen_sha or "").strip()
    return bool(sf) and sb == sf and sa == sf


def compare_runs(before: dict, after: dict, sha_before: str, sha_after: str, frozen_sha: str) -> dict:
    """before/after: kết quả summarize_runs. Trả bảng so sánh cho results/cp4_compare.json."""
    b_map = before.get("case_pass_hat_k") or {}
    a_map = after.get("case_pass_hat_k") or {}
    common = set(b_map) & set(a_map)
    paired = paired_table(b_map, a_map)
    p = mcnemar_exact_p(paired["fixed"], paired["broken"])
    regressed = sorted(c for c in common if b_map[c] and not a_map[c])
    cps_b = before.get("cost_per_solved_vnd")
    cps_a = after.get("cost_per_solved_vnd")
    if cps_b is None or cps_a is None or math.isinf(cps_b) or math.isinf(cps_a):
        delta_cps = None
    else:
        delta_cps = round(cps_a - cps_b, 4)
    return {
        "same_manifest": same_manifest(sha_before, sha_after, frozen_sha),
        "paired": paired,
        "mcnemar_p": round(p, 6),
        "delta_pass_hat_k": round(after["pass_hat_k"] - before["pass_hat_k"], 4),
        "delta_cost_per_solved_vnd": delta_cps,
        "regressed_cases": regressed,
    }
