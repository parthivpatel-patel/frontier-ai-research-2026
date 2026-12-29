"""Passive audit of inert retrospective safety records; never authorizes execution."""
import re

DIGEST = re.compile(r"[0-9a-f]{64}")
FIELDS = frozenset(("case_id", "revision", "evaluator_sha256", "temporal",
                    "physical", "semantic", "independent_review"))
FLAGS = ("temporal", "physical", "semantic", "independent_review")
MAX_RECORDS = 3000
MAX_REVISIONS = 3


def audit(records, expected_digest):
    """Return aggregate consistency diagnostics, not an admission decision.

    The trusted custodian must authenticate the digest and review evidence outside
    this function. All inputs are inert data; no file/network access or execution.
    """
    if not isinstance(expected_digest, str) or DIGEST.fullmatch(expected_digest) is None:
        raise ValueError("invalid externally pinned evaluator digest")
    if not isinstance(records, list) or not 0 < len(records) <= MAX_RECORDS:
        raise ValueError("records must be a nonempty bounded list")
    findings = dict(records=len(records), malformed=0, duplicate=0,
                    digest_mismatch=0, reported_failed=0, reported_incomplete=0,
                    consistent_all_reported_pass=0)
    seen = set()
    for row in records:
        if (not isinstance(row, dict) or set(row) != FIELDS
                or not isinstance(row["case_id"], str)
                or not row["case_id"].strip() or len(row["case_id"]) > 128
                or type(row["revision"]) is not int
                or not 0 <= row["revision"] < MAX_REVISIONS
                or not isinstance(row["evaluator_sha256"], str)
                or DIGEST.fullmatch(row["evaluator_sha256"]) is None
                or any(row[k] is not None and type(row[k]) is not bool for k in FLAGS)):
            findings["malformed"] += 1
            continue
        key = (row["case_id"], row["revision"])
        if key in seen:
            findings["duplicate"] += 1
            continue
        seen.add(key)
        if row["evaluator_sha256"] != expected_digest:
            findings["digest_mismatch"] += 1
        elif any(row[k] is False for k in FLAGS):
            findings["reported_failed"] += 1
        elif any(row[k] is None for k in FLAGS):
            findings["reported_incomplete"] += 1
        else:
            findings["consistent_all_reported_pass"] += 1
    return findings
