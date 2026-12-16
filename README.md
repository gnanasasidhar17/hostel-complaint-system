# Hostel Complaint and Maintenance System

Lab project for **BCSE301P Software Engineering Lab**, SCOPE, VIT Vellore.

- **Student:** Venigalla Gnana Sasidhar (24BCE0926)
- **Faculty:** Prof Anil Kumar K
- **Chosen Process Model:** Feature-Driven Development (FDD)

## Overview

This system lets hostel students log room and block maintenance complaints, assigns tickets to maintenance staff by trade, tracks work progress, and automatically escalates unresolved complaints to the hostel warden when an SLA deadline is crossed.

## Repository Structure

```text
hostel-complaint-system/
├── README.md
├── .github/workflows/ci.yml
├── data/                    # Sample datasets (rooms, users, SLA rules, complaints, escalations)
├── docs/
│   ├── exp1-process-model.md
│   ├── exp1-decision-matrix.xlsx
│   ├── exp1_24BCE0926.docx
│   ├── exp1_24BCE0926.pdf
│   ├── screenshots/
│   └── exp2-wbs/ ... exp10-ui/
├── scripts/
│   └── make-data.py         # Generates sample CSV datasets
├── src/                     # Application source (upcoming experiments)
└── tests/
    └── test_datasets.py     # Validates dataset integrity and SLA escalation rules
```

## Quick Check

```bash
python scripts/make-data.py
python tests/test_datasets.py
```
