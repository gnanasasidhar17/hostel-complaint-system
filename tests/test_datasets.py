import csv
import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")


def load_csv(name):
    with open(os.path.join(DATA_DIR, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def test_datasets():
    rooms = load_csv("rooms.csv")
    users = load_csv("users.csv")
    sla_rules = load_csv("sla_rules.csv")
    complaints = load_csv("complaints.csv")
    escalations = load_csv("escalation_logs.csv")

    assert len(rooms) == 60, f"Expected 60 rooms, got {len(rooms)}"
    assert len(users) == 50, f"Expected 50 users, got {len(users)}"
    assert len(sla_rules) == 16, f"Expected 16 SLA rules, got {len(sla_rules)}"
    assert len(complaints) == 180, f"Expected 180 complaints, got {len(complaints)}"
    assert len(escalations) > 0, "Expected at least one escalation log"

    room_ids = {r["room_id"] for r in rooms}
    user_ids = {u["user_id"] for u in users}
    sla_pairs = {(s["category"], s["priority"]): int(s["resolve_hours"]) for s in sla_rules}
    escalated_cmp_ids = {e["complaint_id"] for e in escalations}

    for c in complaints:
        assert c["student_id"] in user_ids, f"Unknown student {c['student_id']}"
        assert c["room_id"] in room_ids, f"Unknown room {c['room_id']}"
        assert (c["category"], c["priority"]) in sla_pairs, "Missing SLA rule"

        created = datetime.strptime(c["created_at"], "%Y-%m-%d %H:%M")
        deadline = datetime.strptime(c["sla_deadline"], "%Y-%m-%d %H:%M")
        expected_h = sla_pairs[(c["category"], c["priority"])]
        assert int((deadline - created).total_seconds() // 3600) == expected_h

        if c["escalated"] == "true":
            assert c["complaint_id"] in escalated_cmp_ids, f"Missing escalation log for {c['complaint_id']}"
        if c["status"] == "Escalated":
            assert c["escalated"] == "true"

    print(f"All dataset checks passed ({len(complaints)} complaints, {len(escalations)} escalations verified).")


if __name__ == "__main__":
    test_datasets()
