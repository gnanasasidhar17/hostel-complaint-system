import csv
import os
import random
from datetime import datetime, timedelta

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")


def write_csv(filename, headers, rows):
    path = os.path.join(DATA_DIR, filename)
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(rows)


def main():
    rng = random.Random(240926)
    os.makedirs(DATA_DIR, exist_ok=True)

    blocks = ["A-Block", "B-Block", "C-Block", "D-Block"]
    room_types = [("Single", 1), ("Double", 2), ("Triple", 3)]

    rooms = []
    idx = 1
    for b in blocks:
        prefix = b[0]
        for floor in range(1, 4):
            for unit in range(1, 6):
                rtype, cap = room_types[(idx + floor) % 3]
                rooms.append([
                    f"RM{idx:03d}",
                    b,
                    floor,
                    f"{prefix}{floor}{unit:02d}",
                    rtype,
                    cap,
                ])
                idx += 1

    write_csv(
        "rooms.csv",
        ["room_id", "block", "floor", "room_number", "room_type", "capacity"],
        rooms,
    )

    student_names = [
        "Aarav Sharma", "Karthik Reddy", "Rohan Verma", "Sai Teja", "Ananya Nair",
        "Divya Krishnan", "Pranav Kulkarni", "Meghana Rao", "Nikhil Joshi", "Sneha Iyer",
        "Harsha Vardhan", "Pooja Menon", "Siddharth Gupta", "Kavya Deshmukh", "Vikramaditya Rao",
        "Tanvi Chatterjee", "Aditya Narayan", "Shruti Hegde", "Manish Tiwari", "Riya Kapoor",
        "Deepak Choudhary", "Lakshmi Prasad", "Arjun Malhotra", "Neha Bansal", "Varun Sundaram",
        "Ishita Sen", "Gaurav Mishra", "Swathi Nambiar", "Abhishek Pandey", "Keerthi Raj",
        "Tarun Agarwal", "Bhavana Shetty", "Surya Prakash", "Nandini Bose", "Kiran Kumar",
    ]
    staff_specs = [
        ("Ramesh Babu", "Electrical"),
        ("Suresh Yadav", "Electrical"),
        ("Mohan Das", "Plumbing"),
        ("Venkatesh G", "Plumbing"),
        ("Prakash M", "Carpentry"),
        ("Rajeshwar Rao", "Carpentry"),
        ("Naveen K", "Network"),
        ("Mahesh P", "Housekeeping"),
    ]
    warden_names = ["Dr. Srinivas Rao", "Prof. Kavitha M", "Dr. Anand Kumar", "Prof. Rekha V"]
    admin_names = ["S. Balaji", "P. Gayathri", "V. Sasidhar"]

    users = []
    uid = 1
    for i, name in enumerate(student_names):
        room = rooms[i % len(rooms)]
        users.append([
            f"U{uid:03d}", name, "student", room[1], room[0], "", f"+91-980000{uid:04d}"
        ])
        uid += 1

    staff_by_trade = {}
    for name, trade in staff_specs:
        u_id = f"U{uid:03d}"
        users.append([u_id, name, "staff", "All", "", trade, f"+91-970000{uid:04d}"])
        staff_by_trade.setdefault(trade, []).append(u_id)
        uid += 1

    wardens_by_block = {}
    for b, name in zip(blocks, warden_names):
        u_id = f"U{uid:03d}"
        users.append([u_id, name, "warden", b, "", "", f"+91-960000{uid:04d}"])
        wardens_by_block[b] = u_id
        uid += 1

    for name in admin_names:
        users.append([f"U{uid:03d}", name, "admin", "All", "", "", f"+91-950000{uid:04d}"])
        uid += 1

    write_csv(
        "users.csv",
        ["user_id", "name", "role", "block", "room_id", "trade", "phone_masked"],
        users,
    )

    sla_matrix = {
        ("Electrical", "Emergency"): (1, 4, "Chief Warden"),
        ("Electrical", "High"): (2, 12, "Warden"),
        ("Electrical", "Medium"): (4, 24, "Warden"),
        ("Electrical", "Low"): (8, 48, "Warden"),
        ("Plumbing", "Emergency"): (1, 4, "Chief Warden"),
        ("Plumbing", "High"): (2, 12, "Warden"),
        ("Plumbing", "Medium"): (4, 24, "Warden"),
        ("Plumbing", "Low"): (8, 48, "Warden"),
        ("Carpentry", "High"): (4, 24, "Warden"),
        ("Carpentry", "Medium"): (8, 48, "Warden"),
        ("Carpentry", "Low"): (12, 72, "Warden"),
        ("Network", "High"): (2, 12, "Warden"),
        ("Network", "Medium"): (4, 24, "Warden"),
        ("Network", "Low"): (8, 48, "Warden"),
        ("Housekeeping", "Medium"): (6, 24, "Warden"),
        ("Housekeeping", "Low"): (12, 48, "Warden"),
    }

    sla_rows = []
    for idx, ((cat, prio), (ack_h, res_h, target)) in enumerate(sla_matrix.items(), start=1):
        sla_rows.append([f"SLA{idx:02d}", cat, prio, ack_h, res_h, target])

    write_csv(
        "sla_rules.csv",
        ["rule_id", "category", "priority", "ack_hours", "resolve_hours", "escalate_to"],
        sla_rows,
    )

    summaries = {
        "Electrical": [
            "Ceiling fan regulator sparking",
            "Tube light flickering in study area",
            "Power socket near desk not working",
            "Corridor MCB tripping repeatedly",
        ],
        "Plumbing": [
            "Washroom tap leaking continuously",
            "Bathroom drain clogged",
            "Flush tank valve stuck",
            "Hot water pipeline dripping",
        ],
        "Carpentry": [
            "Room door latch loose",
            "Cupboard hinge broken",
            "Study chair leg wobbling",
            "Window mesh frame damaged",
        ],
        "Network": [
            "Wi-Fi access point dropping packets",
            "LAN port in room has no link",
            "Floor switch unreachable after power cut",
        ],
        "Housekeeping": [
            "Corridor bin overflow on floor",
            "Washroom floor cleaning overdue",
            "Water cooler tray needs cleaning",
        ],
    }

    students = [u for u in users if u[2] == "student"]
    room_map = {r[0]: r for r in rooms}
    sla_keys = list(sla_matrix.keys())

    anchor_now = datetime(2026, 12, 16, 20, 0)
    start_date = datetime(2026, 11, 1, 8, 0)

    complaints = []
    escalations = []
    esc_idx = 1

    for c_idx in range(1, 181):
        student = rng.choice(students)
        room_id = student[4]
        block = room_map[room_id][1]
        cat, prio = rng.choice(sla_keys)
        _, resolve_h, esc_target = sla_matrix[(cat, prio)]

        day_offset = rng.randint(0, 44)
        hour_offset = rng.randint(0, 14)
        created = start_date + timedelta(days=day_offset, hours=hour_offset, minutes=rng.choice([0, 15, 30, 45]))
        if created > anchor_now - timedelta(hours=2):
            created = anchor_now - timedelta(hours=rng.randint(3, 30))

        deadline = created + timedelta(hours=resolve_h)
        staff_id = rng.choice(staff_by_trade[cat])

        roll = rng.random()
        if roll < 0.55:
            # Resolved within SLA
            duration_h = max(1, int(resolve_h * rng.uniform(0.25, 0.9)))
            resolved_at = created + timedelta(hours=duration_h)
            if resolved_at > anchor_now:
                resolved_at = anchor_now - timedelta(minutes=30)
            status = "Closed" if rng.random() < 0.7 else "Resolved"
            escalated = "false"
            res_str = resolved_at.strftime("%Y-%m-%d %H:%M")
        elif roll < 0.72:
            # Resolved after SLA breach -> escalated
            over_h = rng.randint(2, 18)
            resolved_at = deadline + timedelta(hours=over_h)
            if resolved_at > anchor_now:
                status = "Escalated"
                res_str = ""
                escalated = "true"
            else:
                status = "Resolved"
                res_str = resolved_at.strftime("%Y-%m-%d %H:%M")
                escalated = "true"
            escalations.append([
                f"ESC{esc_idx:04d}",
                f"CMP{c_idx:04d}",
                staff_id,
                wardens_by_block[block] if esc_target == "Warden" else "Chief Warden",
                (deadline + timedelta(minutes=5)).strftime("%Y-%m-%d %H:%M"),
                f"Exceeded {resolve_h}h SLA for {cat} ({prio})",
            ])
            esc_idx += 1
        elif roll < 0.86:
            # Currently escalated open ticket (ensure deadline is in the past)
            if deadline >= anchor_now:
                created = anchor_now - timedelta(hours=resolve_h + rng.randint(4, 24))
                deadline = created + timedelta(hours=resolve_h)
            status = "Escalated"
            res_str = ""
            escalated = "true"
            escalations.append([
                f"ESC{esc_idx:04d}",
                f"CMP{c_idx:04d}",
                staff_id,
                wardens_by_block[block] if esc_target == "Warden" else "Chief Warden",
                (deadline + timedelta(minutes=5)).strftime("%Y-%m-%d %H:%M"),
                f"Unresolved after {resolve_h}h SLA deadline",
            ])
            esc_idx += 1
        else:
            # Active ticket within SLA
            created = anchor_now - timedelta(hours=rng.randint(1, max(2, resolve_h - 1)))
            deadline = created + timedelta(hours=resolve_h)
            status = rng.choice(["Open", "Assigned", "In Progress"])
            res_str = ""
            escalated = "false"

        complaints.append([
            f"CMP{c_idx:04d}",
            student[0],
            room_id,
            cat,
            prio,
            rng.choice(summaries[cat]),
            created.strftime("%Y-%m-%d %H:%M"),
            deadline.strftime("%Y-%m-%d %H:%M"),
            "" if status == "Open" else staff_id,
            status,
            res_str,
            escalated,
        ])

    write_csv(
        "complaints.csv",
        [
            "complaint_id", "student_id", "room_id", "category", "priority",
            "summary", "created_at", "sla_deadline", "assigned_staff_id",
            "status", "resolved_at", "escalated",
        ],
        complaints,
    )

    write_csv(
        "escalation_logs.csv",
        ["log_id", "complaint_id", "escalated_from", "escalated_to", "escalated_at", "reason"],
        escalations,
    )

    print(
        f"Written: {len(rooms)} rooms, {len(users)} users, "
        f"{len(sla_rows)} sla_rules, {len(complaints)} complaints, "
        f"{len(escalations)} escalation_logs"
    )


if __name__ == "__main__":
    main()
