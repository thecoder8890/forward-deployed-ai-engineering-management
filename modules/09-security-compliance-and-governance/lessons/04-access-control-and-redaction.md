# L04 — Access Control (RBAC), Tenant Isolation, Separation of Duties & Redaction

## Client Decision

Meridian's Internal Audit asks four concrete questions: *(1) Can a Retail Cards analyst view a Wealth Management case? (2) Can an analyst approve their own draft? (3) Can a Platform Admin approve business CRM notes? (4) Can an expired approval commit a write?*

## Terminology & First Principles

- **Role-Based Access Control (RBAC):** Maps each role to the minimum actions required (*Least Privilege*):
  - `analyst` → `{"analyze_case"}`
  - `senior_reviewer` → `{"analyze_case", "approve_note", "reject_note"}`
  - `platform_admin` → `{"deploy_release", "rollback_release"}` (cannot approve business CRM notes!)
- **Tenant Isolation:** Every request checks `actor.tenant_id == case_tenant_id` (`RETAIL-CARDS` vs. `WEALTH-VIP`) before any business logic runs.
- **Separation of Duties (SoD):** Even a `senior_reviewer` is blocked (`separation_of_duties_violation`) if `actor.actor_id == draft_author_id`.
- **Fail-Closed Default:** Missing approval, unknown role, or expired timestamp (`now > expires_at`) always returns `allowed: False`.

*Java / Spring Security Parallel:* Direct equivalent of Spring Security `@PreAuthorize` role guards combined with multi-tenant Hibernate filters and four-eyes banking maker-checker validation.

### Fail-Closed Authorization & Maker-Checker Gate (`enforce_access_and_approval`)

```mermaid
flowchart TD
    REQ["Access Request<br/>(ActorContext, action, case_tenant_id)"] --> T{"1. actor.tenant_id ==<br/>case_tenant_id?"}
    T -->|"No"| D1["DENY: tenant_isolation_violation"]
    T -->|"Yes"| R{"2. action in<br/>ROLE_PERMISSIONS[role]?"}
    R -->|"No"| D2["DENY: unauthorized_role"]
    R -->|"Yes"| W{"3. Is action == 'approve_note'?"}
    W -->|"No (Read-Only)"| OK["ALLOW (reason: ok)"]
    W -->|"Yes"| SOD{"4. actor_id != draft_author_id<br/>AND approval_present<br/>AND now <= expires_at?"}
    SOD -->|"No"| D3["DENY: separation_of_duties /<br/>missing_approval / approval_expired"]
    SOD -->|"Yes"| OK
```

## Worked Example — Verified Denial Paths (`tests/test_security_controls.py`)

1. `RETAIL-CARDS` actor requesting `WEALTH-VIP` case → `allowed: False` (`tenant_isolation_violation`).
2. `analyst` requesting `approve_note` → `allowed: False` (`unauthorized_role:analyst`).
3. `REV-01` approving draft authored by `REV-01` → `allowed: False` (`separation_of_duties_violation`).
4. `REV-SENIOR-01` approving another analyst's draft with unexpired token → `allowed: True` (`ok`).

## Where It Fails & Anti-Patterns

1. **God-Mode Admin Roles:** Letting `platform_admin` both deploy code *and* approve banking notes breaks maker-checker audit rules.
2. **Fail-Open Exception Handling:** Returning `allowed = True` inside a `catch` block if the auth or timestamp parser throws an error.

## Hands-On Exercise

Trace every branch of `enforce_access_and_approval()` in [`../src/security_controls.py`](../src/security_controls.py) and match each branch to `deliverables/control-evidence.csv`.
