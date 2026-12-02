"""Explicit expected chapter owners after the recorded ME/GMT cutover.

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


def canonical_owner(document):
    return ME_TO_GMT.get(document, document)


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
