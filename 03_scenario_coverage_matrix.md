# 3. Scenario Coverage Matrix — Code0 (`frigga.code0@2.3.9`)

## 3.1 Functional Scenario Coverage (All 8 Required Areas)

| # | Required Functional Scenario | Mapped Test Case IDs | Pass | Fail | Blocked | Overall Status |
| :- | :--- | :--- | :-: | :-: | :-: | :--- |
| 1 | Installation & onboarding | `TC-001`, `TC-002`, `TC-003`, `TC-004`, `TC-005`, `TC-006` | 4 | 2 | 0 | Completed (2 Defects Found) |
| 2 | Repository understanding | `TC-007`, `TC-008`, `TC-009` | 2 | 1 | 0 | Completed (`RT-004` Passed; `BUG-003` logged) |
| 3 | File & function investigation | `TC-010`, `TC-011`, `TC-029` | 0 | 1 | 2 | Completed (Fail — `BUG-005`/`BUG-006`) |
| 4 | Cross-file & module investigation | `TC-012`, `TC-013`, `TC-029` | 0 | 0 | 3 | Blocked (`BUG-005`/`BUG-006` & quota) |
| 5 | Dependency & relationship investigation | `TC-014`, `TC-015`, `TC-016`, `TC-030` | 2 | 1 | 1 | Completed (**Graph & Git Tree Pass!**) |
| 6 | Repeated & follow-up questions | `TC-021`, `TC-022`, `TC-023` | 0 | 2 | 1 | Completed (Fail — `BUG-005` 2/2) |
| 7 | Response consistency & accuracy vs. source code | `TC-008`–`TC-014`, `TC-021`–`TC-023`, `TC-025` | 2 | 3 | 6 | Completed (Real Ground-Truth Audit) |
| 8 | Error handling & recovery | `TC-006`, `TC-025`, `TC-026`, `TC-027`, `TC-028`, `TC-030` | 0 | 3 | 3 | Completed (3 Defects Found) |

---

## 3.2 Test Category Coverage Summary (Unique Test Cases)

| Test Category | Test Case IDs | Count | Pass | Fail | Blocked |
| :--- | :--- | :-: | :-: | :-: | :-: |
| Installation & Configuration | `TC-001` – `TC-006` | 6 | 4 | 2 | 0 |
| Core Functionality | `TC-007` – `TC-016` | 10 | 4 | 2 | 4 |
| Usability | `TC-017` – `TC-020` | 4 | 3 | 1 | 0 |
| Reliability & Consistency | `TC-021` – `TC-024` | 4 | 0 | 3 | 1 |
| Error Handling & Recovery | `TC-025` – `TC-028` | 4 | 0 | 1 | 3 |
| Different User Workflows | `TC-029` – `TC-030` | 2 | 0 | 1 | 1 |
| **Total Unique Test Cases** | **`TC-001` – `TC-030`** | **30** | **11** | **10** | **9** |

- **Pass (11):** `TC-001`, `TC-002`, `TC-003`, `TC-004`, `TC-008`, `TC-009`, `TC-015`, `TC-016`, `TC-018`, `TC-019`, `TC-020`
- **Fail (10):** `TC-005`, `TC-006`, `TC-007`, `TC-010`, `TC-017`, `TC-021`, `TC-023`, `TC-024`, `TC-026`, `TC-030`
- **Blocked (9):** `TC-011`, `TC-012`, `TC-013`, `TC-014`, `TC-022`, `TC-025`, `TC-027`, `TC-028`, `TC-029`
