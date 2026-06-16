"""
Backup integrity validation module.

This module checks whether:
- backup checksums match
- the backup looks restorable
- corruption flags are present

In a real-world system, you could integrate:
- checksum verification
- sample restore tests
- backup catalog validation
- backup metadata sanity checks
"""

from typing import List
from .models import IntegrityResult


def evaluate_integrity(results: List[IntegrityResult]) -> List:
    """
    Convert raw integrity results into readable status summaries.
    """
    output = []

    for item in results:
        status = "PASS"
        reasons = []

        if not item.checksum_match:
            status = "FAIL"
            reasons.append("Checksum mismatch detected.")

        if item.restorability_score < 0.7:
            status = "FAIL"
            reasons.append("Low restorability score.")

        if item.corruption_flags > 0:
            status = "WARN" if status != "FAIL" else status
            reasons.append(f"{item.corruption_flags} corruption flag(s) found.")

        if not reasons:
            reasons.append("Integrity checks look healthy.")

        output.append({
            "asset_id": item.asset_id,
            "status": status,
            "restorability_score": item.restorability_score,
            "reasons": reasons
        })

    return output
