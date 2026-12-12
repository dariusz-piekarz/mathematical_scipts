"""Explicit expected chapter owners after the recorded ME/GMT, AA and LA cutovers.

Keep literal historical reference strings separate from current endpoints.
The production resolver must still prove each alias against actual labels.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ALIASES = ROOT / "application/config/ALIASY_PO_SCALENIACH.json"
ME_TO_GMT = {
    "ME-24": "GMT-01", "ME-25": "GMT-02", "ME-26": "GMT-03",
    "ME-27": "GMT-04", "ME-28": "GMT-05", "ME-29": "GMT-06",
    "ME-30": "GMT-07",
}


# Current owners after the recorded AA and LA splits, checked against labels
# on c1af8e2e9 and the active catalog; one lookup, never an alias chain.
ALGEBRA_CUTOVER = {
    "AA-20": "TG-01",
    "AA-21": "TG-02",
    "AA-22": "TG-03",
    "AA-23": "TG-04",
    "AA-24": "TG-05",
    "AA-25": "TG-06",
    "AA-26": "TG-07",
    "AA-27": "TG-08",
    "AA-28": "TG-09",
    "AA-29": "TG-10",
    "AA-30": "TG-11",
    "AA-31": "AA-20",
    "AA-32": "TG-12",
    "AA-33": "TG-13",
    "AA-34": "TG-14",
    "AA-35": "TG-15",
    "AA-36": "TG-16",
    "AA-37": "AA-21",
    "AA-38": "AA-22",
    "AA-39": "AA-23",
    "AA-40": "AA-24",
    "AA-41": "TR-01",
    "AA-42": "TR-02",
    "AA-43": "DA-01",
    "AA-44": "DA-03",
    "AA-45": "DA-04",
    "AA-46": "DA-05",
    "AA-47": "DA-06",
    "AA-48": "DA-07",
    "AA-49": "DA-08",
    "AA-50": "DA-09",
    "AA-51": "AA-25",
    "AA-52": "AA-26",
    "AA-53": "TR-03",
    "AA-54": "TR-04",
    "AA-55": "TR-05",
    "AA-56": "LIE-01",
    "AA-57": "LIE-02",
    "AA-58": "LIE-03",
    "AA-59": "LIE-04",
    "AA-60": "LIE-05",
    "AA-61": "LIE-06",
    "AA-62": "LIE-07",
    "AA-63": "LIE-08",
    "AA-64": "LIE-09",
    "AA-65": "LIE-10",
    "AA-66": "LIE-11",
    "AA-67": "LIE-12",
    "AA-68": "LIE-13",
    "AA-69": "LIE-14",
    "AA-70": "LIE-15",
    "AA-71": "LIE-16",
    "AA-72": "LIE-17",
    "LA-22": "TS-01",
    "LA-23": "TS-02",
    "LA-24": "TS-06",
    "LA-25": "TS-03",
    "LA-26": "TS-07",
    "LA-27": "TS-04",
    "LA-28": "TS-05",
    "LA-29": "LA-25",
    "LA-30": "LA-26",
    "LA-31": "LA-27",
    "LA-32": "LA-28"
}


CAT_TO_KAT = {"CAT-23": "KAT-23", "CAT-24": "KAT-24"}

# These sources now cite the current chapter explicitly. Keep this table
# separate from historical owner cutovers: present AA-24 is not old AA-24.
CURRENT_READING_LITERALS = {
    ("ALG-01", "AA-21", "aa:def:algebraic-closure"): "TG-02",
    ("ALG-05", "AA-40", "aa:prz:integral-cusp-normalization"): "AA-24",
    ("ALG-08", "AA-37", "aa:tw:transcendence-degree"): "AA-21",
    ("ALG-17", "AA-39", "aa:tw:krull-quotient-primes"): "AA-23",
    ("ALG-17", "AA-39", "aa:cor:krull-height-local"): "AA-23",
    ("ALG-17", "AA-39", "aa:tw:krull-localization-primes"): "AA-23",
    ("ALG-17", "AA-39", "aa:def:krull-dimension"): "AA-23",
    ("ALG-03", "AA-40", "aa:prz:integral-cusp-normalization"): "AA-24",
    ("ALG-04", "AA-40", "aa:ch:integral-extensions"): "AA-24",
    ("ALG-04", "AA-38", "aa:tw:noether-normalization"): "AA-22",
    ("ALG-04", "AA-39", "aa:def:krull-dimension"): "AA-23",
    ("ALG-04", "AA-37", "aa:tw:transcendence-degree"): "AA-21",
    ("RTPC-28", "ME-25", "thm:lebesgue-diff-25"): "GMT-02",
}


def reading_literal(source, historical_target, label):
    return CURRENT_READING_LITERALS.get((source, historical_target, label), historical_target) + "::" + label


def canonical_owner(document):
    return ME_TO_GMT.get(document, ALGEBRA_CUTOVER.get(document, CAT_TO_KAT.get(document, document)))


def reference_status(literal, owner):
    return "alias_resolved" if literal.split("::", 1)[0] != owner else "external_resolved"


def assert_reference_targets(test, con, required):
    """Require exact status and actual label/entity ownership for each link."""
    for source, literal, target in required:
        with test.subTest(source=source, literal=literal, target=target):
            rows = con.execute(
                "SELECT status,target_document,target_entity FROM references_tex "
                "WHERE source_document=? AND target_label=? AND command='atlasref'",
                (source, literal),
            ).fetchall()
            test.assertTrue(rows)
            labels = con.execute(
                "SELECT entity_id FROM label_occurrences WHERE document_id=? AND name=?",
                (target, literal.split("::", 1)[1]),
            ).fetchall()
            test.assertEqual(len(labels), 1)
            test.assertIsNotNone(labels[0][0])
            for status, owner, entity in rows:
                test.assertEqual(status, reference_status(literal, target))
                test.assertEqual(owner, target)
                test.assertEqual(entity, labels[0][0])
