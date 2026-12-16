# Experiment 2: Work breakdown structure and estimation

**Name:** Venigalla Gnana Sasidhar  
**Reg. No:** 24BCE0926  
**Course:** BCSE301P Software Engineering Lab  
**Faculty:** Prof Anil Kumar K, SCOPE, VIT Vellore  
**Date:** 16 December 2026  

---

## Aim

To decompose the Hostel Complaint and Maintenance System into a three-level work breakdown structure (WBS) across four perspectives (product, process, geographic, and role-based), estimate project effort, duration, staffing, and cost using Basic COCOMO and three-point PERT estimation, and generate a schedule with dependencies, milestones, and a critical path.

## Tools used (with versions)

- **Microsoft Word** (Microsoft Office `16.0.10417.20251`) — lab record and PDF export
- **Microsoft Excel** (Microsoft Office `16.0.10417.20251`) — Basic COCOMO and PERT estimation workbook (`exp2-estimation.xlsx`)
- **draw.io XML / Python Pillow** (`Python 3.14.7`, `Pillow 13.0.0`) — four WBS diagrams (`.drawio` + `.png`)
- **ProjectLibre-compatible MSPDI XML / ReportLab** (`ReportLab 5.1.0`) — schedule (`exp2-schedule.xml`), Gantt chart PDF, and network diagram
- **Git** (`git version 2.55.0.windows.3`) & **GitHub** — version control and `exp2-final` release tag

## Expected outcomes

- Build a WBS obeying the 100% rule down to estimable work packages (8–80 hours each).
- View identical project scope through product, process, geographic, and role-based WBS structures.
- Estimate macro-level effort, duration, staffing, and cost with Basic COCOMO and task-level durations with PERT.
- Identify dependencies, iteration milestones, resource assignments, and the critical path.

---

## Brief theory

A Work Breakdown Structure (WBS) is a deliverable-oriented hierarchical decomposition of all work needed to complete a project. Following the **100% rule**, the child elements at every branch must collectively cover 100% of the parent scope and nothing outside it. Leaf nodes, called **work packages**, are sized so a single owner can complete and verify each package in roughly 8 to 80 hours. Viewing the same set of work packages through four lenses — product (system modules), process (life-cycle phases), geographic (distributed locations), and role-based (team responsibilities) — helps stakeholders verify completeness and accountability from different angles.

Software effort and schedule estimation operates at two levels. At the macro level, **Basic COCOMO (Organic mode)** estimates total effort $E = 2.4 \times (\text{KLOC})^{1.05}$ person-months, calendar duration $D = 2.5 \times E^{0.38}$ months, and average staffing $E / D$ for small teams working on familiar campus applications. At the micro level, **Three-Point PERT estimation** accounts for task uncertainty using optimistic ($O$), most likely ($M$), and pessimistic ($P$) durations: $T_e = (O + 4M + P)/6$ and standard deviation $\sigma = (P - O)/6$. Linking work packages with finish-to-start dependencies and running forward and backward passes reveals each task's slack and the **critical path** — the longest dependency chain where any delay directly delays project completion.

---

## Procedure followed

1. Listed the deliverables from the Experiment 1 FDD backlog (`US01`–`US12`, excluding out-of-scope `US13`) and decomposed them into 6 modules and 15 work packages.
2. Constructed the **product-based WBS** three levels deep and verified the 100% rule at every level.
3. Re-arranged the exact same 15 work packages into **process-based**, **geographic-based** (Vellore, Chennai, Cloud/QA), and **role-based** views, saving all four as `.drawio` XML and `.png` files.
4. Wrote WBS dictionary entries for 8 key work packages covering ID, description, deliverable, owner, hours, and acceptance criterion.
5. Estimated project size (`5.2 KLOC`) and applied Basic COCOMO (Organic mode) and Three-Point PERT formulas in Microsoft Excel (`exp2-estimation.xlsx`).
6. Scheduled all 15 work packages and 5 FDD iteration milestones (`M1`–`M5`) with finish-to-start dependencies, assigned non-overlapping role resources, computed the critical path (38 working days), and exported `exp2-schedule.xml` and `exp2-gantt-chart.pdf`.

**Deviation from the manual:** Desktop installations of ProjectLibre and draw.io were not available in the lab environment. To keep deliverables fully compatible, all four WBS trees were authored in valid `.drawio` XML and rendered as PNGs, and the project schedule was generated as a ProjectLibre-compatible MS Project XML file (`exp2-schedule.xml`) alongside the Excel estimation workbook and exported Gantt PDF.

---

## 1. Four WBS views (100% rule)

All four views decompose the exact same 15 work packages (`1.1` through `6.3`), ensuring 100% scope parity with Experiment 1 (`US01`–`US12` + FDD management/QA; `US13` excluded).

| WBS Type | Level-1 Categories |
| :--- | :--- |
| **Product-based** | 1 Student Intake & Auth · 2 SLA & Trade Routing Engine · 3 Staff & Warden Operations · 4 Notifications & Alerts · 5 Administration & Reporting · 6 Project Management & Quality |
| **Process-based** | 1 Initiation & Planning · 2 Modelling & Design · 3 Core Backend Build · 4 Portal & Alert Build · 5 Testing & Inspection · 6 Deployment & Handover |
| **Geographic-based** | 1 Vellore Campus Team (Backend, SLA & DB) · 2 Chennai Team (UI & Notifications) · 3 Cloud & QA Hub (Testing & Release) |
| **Role-based** | 1 Product Owner · 2 Chief Architect · 3 Backend Developer · 4 Frontend Developer · 5 Quality Lead & Release |

---

## 2. WBS dictionary (selected work packages)

| WBS ID | Work Package | Description | Deliverable | Owner | Est. Hours | Acceptance Criterion |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- |
| `1.1` | Student login & room binding | Authenticate students via VIT reg. no. and link profile to `rooms.csv` block/room | Auth API & login screen | Backend Dev | 24h | Valid student resolves correct block and room; invalid ID rejected |
| `1.2` | Complaint form & photo upload | Lodge complaint with trade category, priority, description, and optional image | Complaint intake form & endpoint | Frontend Dev | 24h | Ticket persists with status `Open` and valid room reference |
| `2.1` | SLA policy deadline calculator | Compute `sla_deadline = created_at + resolve_hours` from `sla_rules.csv` | SLA calculator module | Chief Architect | 32h | All 16 category-priority rules produce exact deadline timestamps |
| `2.2` | Trade-matched staff assignment | Route incoming tickets to available staff matching required trade | Routing service | Backend Dev | 24h | Assigned staff trade matches complaint category 100% of the time |
| `2.3` | Auto-escalation job & audit logs | Detect overdue tickets past `sla_deadline`, flip status to `Escalated`, log to `escalation_logs.csv` | Scheduler job & audit writer | Chief Architect | 40h | Overdue tickets escalate automatically with matching log record |
| `3.2` | Warden escalation & reassign view | Block-level dashboard listing escalated complaints with reassignment action | Warden queue UI | Frontend Dev | 32h | Warden sees only their block's escalated tickets and can reassign |
| `4.2` | SLA breach escalation alerts | Trigger SMS/email alerts via external notification service upon escalation | Notification adapter | Backend Dev | 24h | Alert payload dispatched with complaint ID, room, and warden target |
| `6.2` | Design inspections & tests | Verify ERD/UML consistency and run automated dataset and unit test suite | Inspection checklist & test report | Quality Lead | 32h | All assertions in `tests/` pass with zero critical defects |

---

## 3. Basic COCOMO estimation (Organic mode)

- **Estimated Size:** `5.2 KLOC` (covers student/staff/warden/admin views, SLA engine, scheduler, notification adapter, and test suite)
- **Effort ($E$):** $2.4 \times (5.2)^{1.05} = \mathbf{13.55\text{ person-months}}$
- **Duration ($D$):** $2.5 \times (13.55)^{0.38} = \mathbf{6.73\text{ months}}$
- **Average Staff:** $13.55 \div 6.73 = \mathbf{2.01\text{ full-time persons}}$
- **Cost Assumption & Estimate:** Assuming **₹55,000 per person-month**, total estimated project cost $= 13.55 \times 55,000 = \mathbf{₹7,45,379}$ (~₹7.45 lakh).

---

## 4. Three-point PERT & schedule summary

Formulas: $T_e = (O + 4M + P)/6$ and $\sigma = (P - O)/6$. Start date: **17 December 2026** (working days Mon–Fri).

| WBS | Task / Milestone | Owner | O (d) | M (d) | P (d) | Te (d) | $\sigma$ (d) | Dur (d) | Predecessors | ES–EF | Slack (d) |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: | :---: |
| `6.1` | FDD domain model & backlog plan | Product Owner | 2 | 3 | 5 | 3.2 | 0.50 | 3 | — | 0–3 | 0 (Crit) |
| `5.1` | Rooms, staff & SLA rules setup | Chief Architect | 2 | 3 | 4 | 3.0 | 0.33 | 3 | `6.1` | 3–6 | 0 (Crit) |
| `1.1` | Student login & room binding | Backend Dev | 2 | 3 | 5 | 3.2 | 0.50 | 3 | `5.1` | 6–9 | 1 |
| `2.1` | SLA policy deadline calculator | Chief Architect | 2 | 4 | 6 | 4.0 | 0.67 | 4 | `5.1` | 6–10 | 0 (Crit) |
| `M1` | **Iteration 1 Review Milestone** | Product Owner | 0 | 0 | 0 | 0.0 | 0.00 | 0 | `1.1`, `2.1` | 10–10 | 0 (Crit) |
| `1.2` | Complaint form & photo upload | Frontend Dev | 2 | 3 | 5 | 3.2 | 0.50 | 3 | `M1` | 10–13 | 0 (Crit) |
| `2.2` | Trade-matched staff assignment | Backend Dev | 2 | 3 | 5 | 3.2 | 0.50 | 3 | `2.1`, `M1` | 10–13 | 0 (Crit) |
| `3.1` | Technician queue & work updates | Frontend Dev | 2 | 4 | 6 | 4.0 | 0.67 | 4 | `1.2`, `2.2` | 13–17 | 0 (Crit) |
| `M2` | **Iteration 2 Review Milestone** | Product Owner | 0 | 0 | 0 | 0.0 | 0.00 | 0 | `1.2`, `3.1` | 17–17 | 0 (Crit) |
| `2.3` | Auto-escalation job & audit logs | Chief Architect | 3 | 5 | 9 | 5.3 | 1.00 | 5 | `2.2`, `M2` | 17–22 | 0 (Crit) |
| `3.2` | Warden escalation & reassign view | Frontend Dev | 2 | 4 | 6 | 4.0 | 0.67 | 4 | `2.3` | 22–26 | 0 (Crit) |
| `1.3` | Status tracker & closure check | Frontend Dev | 2 | 3 | 4 | 3.0 | 0.33 | 3 | `3.1`, `M2` | 17–20 | 6 |
| `M3` | **Iteration 3 Review Milestone** | Product Owner | 0 | 0 | 0 | 0.0 | 0.00 | 0 | `3.2`, `1.3` | 26–26 | 0 (Crit) |
| `4.1` | Assignment & closure SMS/email | Backend Dev | 1 | 2 | 4 | 2.2 | 0.50 | 2 | `M3` | 26–28 | 0 (Crit) |
| `4.2` | SLA breach escalation alerts | Backend Dev | 2 | 3 | 5 | 3.2 | 0.50 | 3 | `2.3`, `4.1` | 28–31 | 0 (Crit) |
| `5.2` | Monthly block SLA report | Product Owner | 2 | 3 | 5 | 3.2 | 0.50 | 3 | `M3` | 26–29 | 2 |
| `M4` | **Iteration 4 Review Milestone** | Product Owner | 0 | 0 | 0 | 0.0 | 0.00 | 0 | `4.2`, `5.2` | 31–31 | 0 (Crit) |
| `6.2` | Design inspections & tests | Quality Lead | 3 | 4 | 7 | 4.3 | 0.67 | 4 | `M4` | 31–35 | 0 (Crit) |
| `6.3` | UI integration & deployment | Quality Lead | 2 | 3 | 5 | 3.2 | 0.50 | 3 | `6.2` | 35–38 | 0 (Crit) |
| `M5` | **Final Release & Exp 10 Milestone** | Product Owner | 0 | 0 | 0 | 0.0 | 0.00 | 0 | `6.3` | 38–38 | 0 (Crit) |

- **Total Effort (sum of PERT work packages):** `52.1 person-days` (`50 rounded work-days`)
- **Total Project Calendar Duration:** **38 working days**
- **Critical Path:** `6.1 -> 5.1 -> 2.1 -> M1 -> (1.2, 2.2) -> 3.1 -> M2 -> 2.3 -> 3.2 -> M3 -> 4.1 -> 4.2 -> M4 -> 6.2 -> 6.3 -> M5`
- **Resource Leveling:** Frontend Developer tasks (`1.2` days 10–13, `3.1` days 13–17, `1.3` days 17–20, `3.2` days 22–26) and Backend Developer tasks (`4.1` days 26–28, `4.2` days 28–31) run without overlap so peak allocation never exceeds 100%.

---

## Consistency check

Every work package (`1.1`–`6.3`) traces directly to Experiment 1's five actors (Student, Maintenance Staff, Warden, Admin, Notification Service), the SLA escalation rule, and user stories `US01`–`US12`. Out-of-scope item `US13` (vendor spare-parts billing) remains excluded in accordance with the 100% rule, and the five milestones (`M1`–`M5`) match the five two-week FDD iterations planned in Experiment 1.

---

## Result

The Hostel Complaint and Maintenance System was decomposed into 6 deliverables and 15 work packages across product, process, geographic, and role-based WBS views obeying the 100% rule, accompanied by a WBS dictionary. Using Basic COCOMO (Organic mode) for 5.2 KLOC, total effort was estimated at 13.55 person-months, duration at 6.73 months, staffing at 2.01 persons, and cost at ₹7,45,379 (at ₹55,000/person-month). Task-level PERT calculations produced a leveled 38-working-day schedule with five iteration milestones and an explicit 16-node critical path exported to XML, Excel, and PDF.

---

## Repository

- **Repository:** https://github.com/gnanasasidhar17/hostel-complaint-system
- **Folder:** `docs/exp2-wbs/`
- **Tag:** `exp2-final`

---

## Outputs and Diagrams

- [Product-based WBS](wbs-product.png) ([draw.io source](wbs-product.drawio))
- [Process-based WBS](wbs-process.png) ([draw.io source](wbs-process.drawio))
- [Geographic-based WBS](wbs-geographic.png) ([draw.io source](wbs-geographic.drawio))
- [Role-based WBS](wbs-role.png) ([draw.io source](wbs-role.drawio))
- [COCOMO & PERT Excel Workbook](exp2-estimation.xlsx) | [Excel Screenshot](fig_excel.png)
- [Project Schedule XML](exp2-schedule.xml) | [Gantt Chart PDF](exp2-gantt-chart.pdf) | [Gantt Screenshot](fig_gantt.png)
- [Network Diagram](fig_network.png) | [Resource Histogram](fig_resource_histogram.png) | [Terminal Output](fig_exp2_terminal.png)

---

## Viva Questions and Answers

1. **State the 100% rule. Why does it matter?**  
   The 100% rule states that the child elements of every WBS node must together cover 100% of the work defined by the parent node, with nothing omitted and nothing extra added. It prevents scope gaps, duplicate work, and hidden effort in estimates.

2. **What makes a good work package?**  
   A good work package produces a concrete, verifiable deliverable, has a single clear owner, fits roughly within 8 to 80 hours of effort, and has well-defined acceptance criteria.

3. **When would a geographic WBS be more useful than a product WBS?**  
   When a project is executed across distributed sites or time zones (such as backend in Vellore and UI in Chennai), a geographic WBS clarifies site-level budgets, local staffing, and cross-site handoffs.

4. **What are the three modes of COCOMO and how do they differ?**  
   *Organic* (small, experienced teams on familiar software), *Semi-detached* (medium teams with mixed experience and moderate constraints), and *Embedded* (tight hardware, real-time, or regulatory constraints). Each mode uses progressively higher effort and schedule constants.

5. **Why does PERT weight the most likely value by 4?**  
   PERT approximates a Beta probability distribution where the most likely duration ($M$) occurs much more frequently than the extreme optimistic ($O$) or pessimistic ($P$) bounds, so weighting $M$ by 4 keeps the expected value realistic while still accounting for skew.

6. **What is the critical path, and what happens if a task on it slips?**  
   The critical path is the longest chain of dependent tasks with zero slack (float). If any task on the critical path slips by $k$ days, the entire project finish date slips by $k$ days unless later tasks are compressed.

7. **What is the difference between effort and duration?**  
   Effort is the total work required across people (measured in person-hours or person-months), whereas duration is the calendar time elapsed from start to finish (measured in working days or months).
