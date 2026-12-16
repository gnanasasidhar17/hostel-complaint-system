# Experiment 1: Analysis and identification of suitable process models

**Name:** Venigalla Gnana Sasidhar  
**Reg. No:** 24BCE0926  
**Course:** BCSE301P Software Engineering Lab  
**Faculty:** Prof Anil Kumar K, SCOPE, VIT Vellore  
**Date:** 16 December 2026  

---

## Aim

To study the characteristics of the Hostel Complaint and Maintenance System project and select a suitable software process model with written justification.

## Tools used (with versions)

- **Microsoft Word** (Microsoft Office `16.0.10417.20251`) — lab record and formatting
- **Microsoft Excel** (Microsoft Office `16.0.10417.20251`) — weighted decision matrix (`SUMPRODUCT` calculation)
- **Git** (`git version 2.55.0.windows.3`) — version control and tagging
- **Python** (`Python 3.14.7`) — sample dataset generation and consistency verification
- **GitHub & GitHub Projects** (web platform) — remote repository, issue backlog, and team board

## Expected outcomes

- Compare classical, evolutionary, and agile software process models for a campus maintenance domain.
- Identify the project factors that determine process fit.
- Justify the chosen process model using a weighted decision matrix and tailor it for Experiments 2 to 10.

---

## Brief theory

A software process model defines the sequence of engineering activities, checkpoints, and outputs a team follows from problem statement to working software. Choosing a model is not about picking the most popular method; it depends on how well the requirements are understood at the start, how often rules or priorities may shift, how much technical risk exists, and how much documentation the project needs.

Classical models like Waterfall and the V-Model run phases sequentially. Requirements are frozen early, design and coding follow in order, and users see a working product only near the end. They suit fixed-scope or regulated work, where late changes are expensive. Evolutionary models such as Incremental, Prototyping, and Spiral build the system across multiple rounds. Prototyping helps clarify unclear user interfaces early, Incremental delivery ships core modules first, and Spiral puts formal risk analysis at the start of every cycle.

Agile models such as Scrum and Feature-Driven Development (FDD) break delivery into short iterations that produce working software. While Scrum relies on lightweight ceremonies and minimal upfront design, FDD begins with an overall domain object model and a structured list of client-valued features, then designs and builds each feature in short two-week iterations. A weighted decision matrix evaluates these options against fixed project criteria so the choice is transparent and grounded in project needs.

---

## Procedure followed

1. Selected **Hostel Complaint and Maintenance System** (Project No. 1 from the lab list) and wrote the project description, actors, scope, and SLA escalation rule.
2. Generated five sample CSV datasets (`rooms.csv`, `users.csv`, `sla_rules.csv`, `complaints.csv`, `escalation_logs.csv`) and verified their consistency with a Python test script.
3. Rated the project from 1 to 5 across the six project characteristics.
4. Shortlisted five models from the manual (Waterfall, Incremental, Spiral, Prototyping, Scrum) and added **Feature-Driven Development (FDD)** for comparison.
5. Assigned criteria weights summing to 100 and scored each model from 1 to 5.
6. Computed weighted scores in Microsoft Excel using `SUMPRODUCT`.
7. Selected the top-scoring model (FDD) and tailored its five processes and roles to a solo student workflow across Experiments 2 to 10.
8. Committed the datasets, spreadsheet, report, and 13 backlog user stories to GitHub and tagged the final state as `exp1-final`.

**Deviation from the manual:** Feature-Driven Development (FDD) is not listed in the manual's model comparison table. It was added as a sixth candidate alongside five models from the manual so an architecture-aware agile model could be evaluated against Scrum and classical approaches.

---

## 1. Project title, team members and roles

**Title:** Hostel Complaint and Maintenance System

| Member | Reg. No | Roles |
| :--- | :--- | :--- |
| Venigalla Gnana Sasidhar | 24BCE0926 | Chief Architect, Product Owner, Quality Lead, Repository Owner |

---

## 2. Project description

Hostel residents currently report electrical, plumbing, carpentry, and network faults through paper registers or informal messages, which makes it hard for students to know when work will happen and hard for wardens to spot overdue repairs. The Hostel Complaint and Maintenance System lets students log complaints linked to their block and room, automatically computes acknowledgement and resolution deadlines from service-level agreement (SLA) rules, routes tickets to trade-matched maintenance staff, and tracks work until the student verifies the fix. If a complaint crosses its SLA deadline without resolution, the system automatically escalates it to the block warden or chief warden and logs the escalation.

**Datasets:** Sample records are stored in the `data/` folder: 60 hostel rooms across four blocks, 50 users (35 students, 8 maintenance staff, 4 wardens, 3 admins), 16 SLA rules by category and priority, 180 complaints, and 58 escalation logs.

### Actors

| Actor | What they do |
| :--- | :--- |
| Student | Logs complaints with room, category and priority; tracks status; confirms closure or reopens ticket |
| Maintenance Staff | Views assigned trade queue; updates status (`In Progress`, `Resolved`) and adds repair notes |
| Warden | Monitors block queues; reviews SLA-escalated tickets; reassigns stalled complaints |
| Admin | Manages hostel blocks, rooms, user accounts, and SLA threshold rules; views monthly summaries |
| Notification Service (external) | Dispatches SMS and email alerts on ticket assignment, SLA breach escalation, and closure |

**Scope this semester:** Complaint submission with category and priority, trade-based staff assignment, status lifecycle tracking, automatic SLA timer and escalation, student verification, notification triggers, and monthly block summaries. External vendor spare-parts billing and inventory accounting are out of scope.

**SLA escalation rule:** Every new complaint starts as `Open` and receives an `sla_deadline` equal to `created_at + resolve_hours` from `sla_rules.csv`. Once picked up by a technician, it moves through `Assigned` and `In Progress`. If it is still unresolved past `sla_deadline`, its status changes to `Escalated`, `escalated` is marked `true`, an entry is written to `escalation_logs.csv`, and the block warden is alerted.

---

## 3. Project characteristics

Each factor is rated from 1 (low) to 5 (high).

| Factor | Rating | Reason |
| :--- | :--- | :--- |
| Requirement clarity | 3 | Complaint submission is clear, but SLA hours and escalation thresholds need tuning. |
| Expected requirement change | 4 | Wardens are likely to adjust escalation windows and priority rules after pilot use. |
| Technical risk | 3 | Automatic SLA timers, trade routing, and duplicate complaint checks need careful design. |
| Need for early delivery | 4 | A working complaint portal is needed before mid-semester hostel occupancy rises. |
| Availability of users for feedback | 5 | Hostel students, wardens, and maintenance supervisors are available on campus. |
| Need for documentation or compliance | 4 | No external legal audit, but Experiments 2 to 10 require WBS, ERD, DFD, and UML models. |

---

## 4. Models considered

- **Waterfall:** Sequential execution of requirements, design, coding, testing, and deployment. Easy to track milestones, but rigid when SLA rules shift.
- **Incremental:** Delivers the system in planned slices, starting with core complaint filing and adding escalation and reporting later.
- **Spiral:** Combines iterative builds with explicit risk analysis in every cycle; strong for high-risk systems, though heavy for a one-person lab project.
- **Prototyping:** Builds quick UI mockups to refine unclear screens with users before full implementation.
- **Scrum:** Fixed-length sprints with a product backlog and frequent reviews; adapts quickly to feedback, though light on upfront architecture and UML models.
- **Feature-Driven Development (FDD):** An agile, model-driven process built around five steps: Develop an Overall Model, Build a Features List, Plan by Feature, Design by Feature, and Build by Feature. It pairs short two-week iterations with upfront domain modelling and design inspections.

| Model | Suits this project because | Falls short because |
| :--- | :--- | :--- |
| Waterfall | Produces clear milestone documents for every phase | Escalation and priority rules are not final, and nothing runs until the end |
| Incremental | Complaint filing can ship before reporting and analytics | Cross-cutting rule changes between increments require rework |
| Spiral | SLA breach and notification failures can be studied as formal risks | Full spiral risk cycles add overhead for a single developer |
| Prototyping | Student complaint form and warden dashboard can be tested early | Does not guide backend architecture or systematic testing |
| Scrum | Short iterations and quick feedback from students and wardens | Minimal upfront modelling and assumes multiple dedicated team roles |
| FDD | Combines an upfront domain model with two-week feature iterations and design reviews | Defines multiple specialist roles that must be consolidated for a one-student team |

---

## 5. Weighted decision matrix

| Criterion | Weight | Waterfall | Incremental | Spiral | Prototyping | Scrum | FDD |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Handles changing requirements | 20 | 1 | 3 | 4 | 4 | 5 | 4 |
| Early working release | 20 | 1 | 4 | 2 | 3 | 5 | 5 |
| Frequent user feedback | 15 | 1 | 3 | 3 | 5 | 5 | 4 |
| Risk and SLA rule control | 15 | 2 | 3 | 5 | 3 | 3 | 4 |
| Fits a one-person student team | 10 | 4 | 4 | 2 | 3 | 3 | 4 |
| Modelling, documentation and traceability | 20 | 5 | 3 | 4 | 2 | 2 | 5 |
| **Weighted score (out of 5)** | **100** | **2.25** | **3.30** | **3.40** | **3.30** | **3.90** | **4.40** |

**Formula:** `Weighted score = sum(weight * score) / 100`

**Worked calculation for FDD:**  
`(20*4 + 20*5 + 15*4 + 15*4 + 10*4 + 20*5) / 100 = (80 + 100 + 60 + 60 + 40 + 100) / 100 = 440 / 100 = 4.40`

**Why these weights:** Changing requirements, early delivery, and upfront modelling each receive weight 20 because SLA rules may change after warden feedback, a working build is needed early, and Experiments 2 to 8 depend on clean domain and UML models. User feedback and risk control receive 15 each, while single-student team fit receives 10 since roles can be tailored across models.

---

## 6. Selected model and justification

**Feature-Driven Development (FDD)** is selected with the highest weighted score of **4.40 out of 5.00**.

1. **Upfront domain modelling matches the lab sequence:** FDD starts with *Develop an Overall Model* and *Build a Features List*. This aligns directly with Experiments 2 to 6 (WBS, ERD, DFD, State/Activity, and Class models) instead of treating diagrams as an afterthought.
2. **Short feature iterations deliver early value:** FDD's *Design by Feature* and *Build by Feature* cycles run every two weeks, allowing core complaint logging and SLA escalation to work early while leaving dashboards for later iterations.
3. **Design inspections catch SLA edge cases:** FDD includes a brief design inspection before coding each feature set, helping verify state transitions (`Open` -> `Assigned` -> `In Progress` -> `Escalated` -> `Resolved` -> `Closed`) before bugs reach the build.
4. **Adaptable feature list:** When wardens or students request adjustments to SLA hours or priority categories, individual features in the list can be reprioritized without discarding the domain model.

**Why not Scrum:** Scrum scored second at **3.90**. While it matches FDD on fast releases and user feedback, it scores lower on formal modelling and documentation (2 vs 5) and risk/design control (3 vs 4). Because BCSE301P evaluates architectural, data, and behavioural diagrams across seven consecutive experiments, FDD fits the course deliverables better than plain Scrum.

### FDD processes applied to this project

| FDD Process | How it is applied |
| :--- | :--- |
| 1. Develop an Overall Model | Build the domain schema, ER diagram, DFDs, and class structure in Experiments 3–6 |
| 2. Build a Features List | Group the 13 user stories (`US01`–`US13`) into subject areas (Intake, SLA Engine, Resolution, Admin) |
| 3. Plan by Feature | Map feature sets to two-week iterations using the WBS and Gantt plan in Experiment 2 |
| 4. Design by Feature | Produce sequence and state models and run a self-inspection checklist before implementation |
| 5. Build by Feature | Implement, run dataset/unit tests (`tests/`), update documentation, and tag releases on GitHub |

---

## 7. Tailoring

- **Iteration length:** 2 weeks per feature iteration.
- **FDD phase mapping:** Scope & Feature List (Experiment 1), Planning & Overall Domain Model (Experiments 2–4), Design by Feature (Experiments 5–8), Build & Test by Feature (Experiments 9–10).

### Iteration plan

| Iteration | Stories | Feature Area & Goal |
| :---: | :--- | :--- |
| 1 | US01 to US03 | Student login, complaint intake, and SLA deadline computation |
| 2 | US04 to US05 | Trade-based staff assignment and technician queue updates |
| 3 | US06 to US08 | Automated SLA escalation job, warden escalated view, and student closure/reopen |
| 4 | US09 to US11 | Notification alerts, photo upload, and admin room/SLA configuration |
| 5 | US12 | Monthly block-wise SLA compliance summary report |

**Priorities (MoSCoW):** 8 stories are `Must`, 3 are `Should`, 1 is `Could`, and 1 (`US13`) is `Wont`.

**Definition of done:** The feature works against the CSV datasets, automated checks in `tests/` pass, the corresponding diagram in `docs/` is updated and consistent, and the commit is pushed to GitHub.

### Checkpoints and reviews

| Activity | Frequency | Purpose |
| :--- | :--- | :--- |
| Feature planning | Start of each iteration | Select feature set from backlog and confirm SLA rules |
| Progress check | Twice a week (10 mins) | Track open issues on the GitHub board and clear blockers |
| Design inspection | Before coding a feature set | Verify ERD, state, and sequence consistency |
| User walkthrough | End of each iteration | Demo working features to hostel students and warden |
| Retrospective | After walkthrough | Adjust estimates and documentation checklist for next cycle |

### Artefacts across Experiments 2 to 10

| Experiment | Artefact |
| :---: | :--- |
| 2 | Work breakdown structure and Gantt chart (`docs/exp2-wbs/`) |
| 3 | ER diagram and SQL schema (`docs/exp3-erd/`) |
| 4 | Data flow diagrams and data dictionary (`docs/exp4-dfd/`) |
| 5 | State and activity diagrams (`docs/exp5-behaviour/`) |
| 6 | Use case and class diagrams (`docs/exp6-usecase-class/`) |
| 7 | Interaction diagrams (`docs/exp7-interaction/`) |
| 8 | Architecture diagrams (`docs/exp8-architecture/`) |
| 9 | Test cases and test results (`docs/exp9-testing/`) |
| 10 | User interface design (`docs/exp10-ui/`) |

---

## 8. Risks of the chosen model and mitigation

| Risk | How it will be reduced |
| :--- | :--- |
| FDD assumes separate Chief Architect, Chief Programmer, and Domain Expert roles | Consolidate all technical roles under one student and use structured peer/faculty reviews as domain checks |
| Spending too long on the initial overall model could delay coding | Time-box domain modelling to Experiments 3–6 and keep each diagram scoped to the 12 active stories |
| Design inspections by a solo developer can miss edge cases | Use a fixed verification checklist (actor consistency, SLA state transitions, foreign keys) and automated Python tests |
| Warden availability for end-of-iteration walkthroughs may be limited | Schedule short walkthroughs in advance and collect asynchronous feedback from hostel peers |

---

## Data used

| File | Main fields | Records | Use |
| :--- | :--- | :---: | :--- |
| `data/rooms.csv` | `room_id`, `block`, `floor`, `room_number`, `room_type`, `capacity` | 60 | Hostel block and room lookup |
| `data/users.csv` | `user_id`, `name`, `role`, `block`, `room_id`, `trade`, `phone_masked` | 50 | Students, staff, wardens, admins |
| `data/sla_rules.csv` | `rule_id`, `category`, `priority`, `ack_hours`, `resolve_hours`, `escalate_to` | 16 | SLA deadline calculation |
| `data/complaints.csv` | `complaint_id`, `student_id`, `room_id`, `category`, `priority`, `created_at`, `sla_deadline`, `status`, `escalated` | 180 | Complaint lifecycle tracking |
| `data/escalation_logs.csv` | `log_id`, `complaint_id`, `escalated_from`, `escalated_to`, `escalated_at`, `reason` | 58 | SLA breach audit trail |

---

## Consistency check

This is Experiment 1, so there are no earlier lab outputs to compare against. The five actors, scope boundaries, SLA escalation rule, dataset schemas, and user story IDs (`US01`–`US13`) defined here form the baseline for Experiments 2 to 10.

---

## Result

The characteristics of the Hostel Complaint and Maintenance System were analysed and six software process models were evaluated using a weighted decision matrix in Microsoft Excel. Feature-Driven Development (FDD) achieved the highest score of 4.40 out of 5.00 and was selected over Scrum (3.90) due to its stronger alignment with upfront domain modelling and design inspections required across Experiments 2 to 10. The model was tailored into five two-week feature iterations, five sample CSV datasets were generated and validated, and a 13-story product backlog was published to GitHub.

---

## Repository

- **Repository:** https://github.com/gnanasasidhar17/hostel-complaint-system
- **Tag:** `exp1-final`
- **Issues / Backlog:** https://github.com/gnanasasidhar17/hostel-complaint-system/issues
- **Team Board:** https://github.com/users/gnanasasidhar17/projects/1

---

## Viva Questions and Answers

1. **Why is the waterfall model a poor fit for most web applications today?**  
   Web applications evolve quickly based on user feedback, changing policies, and browser or API updates. Waterfall freezes requirements upfront and shows working software only at the end, making late changes expensive.

2. **How does the V-Model link each development phase to a test level?**  
   Every development stage on the left branch of the V pairs with a matching verification stage on the right branch: Requirements Engineering maps to Acceptance Testing, System Design to System Testing, Architecture Design to Integration Testing, and Module Design to Unit Testing.

3. **What is the difference between incremental and iterative development?**  
   Incremental development delivers the system in planned pieces, adding complete new features in each release. Iterative development refines an existing version across repeated cycles based on feedback until the design and features converge.

4. **Why is risk analysis central to the spiral model?**  
   In the spiral model, each cycle starts by identifying technical, schedule, or requirement risks and building prototypes or simulations to resolve the highest risks before committing full engineering effort.

5. **When should a prototype be thrown away rather than evolved?**  
   A throwaway prototype should be discarded when it is built hastily just to clarify UI layout or check feasibility, without proper architecture, security, or error handling—evolving such code creates long-term technical debt.

6. **Name the three Scrum roles, the five events and the three artefacts.**  
   Roles: Product Owner, Scrum Master, Developers. Events: Sprint, Sprint Planning, Daily Scrum, Sprint Review, Sprint Retrospective. Artefacts: Product Backlog, Sprint Backlog, Increment.

7. **Which XP practices support quality, and how?**  
   Test-Driven Development (catches defects early), Pair Programming (continuous peer review), Continuous Integration (detects integration breaks immediately), Refactoring (keeps code clean), and Coding Standards (improves readability).

8. **Can a team combine two process models? Give an example.**  
   Yes. Teams often blend models to cover weak spots—for example, using Scrum with an upfront Prototyping sprint (Sprint 0) to settle UI flows, or combining Feature-Driven Development with Kanban WIP limits for continuous delivery.
