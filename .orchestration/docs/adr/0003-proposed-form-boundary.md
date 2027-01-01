# ADR-0003 — Proposed Form and Clinical Upload Boundary

- **Status:** Proposed / implementation blocked
- **Date:** 2027-01-01
- **Owners/approvers:** `{{OWNER}}` / privacy and security approver pending
- **Evidence status:** Proposed

## Context

Public forms include contact details, PRC/business information, patient names, Rx files, scan files, and case photos. Public HTML exposes fields but not approved destinations, processing, storage, retention, or access controls.

## Decision

All forms will use an owned, validated API boundary rather than direct frontend calls to storage, email, CRM, or upload vendors. Marketing forms and clinical case submissions must be separate data paths. No provider or storage service is selected by this ADR.

## Required controls before implementation

Schema validation, authentication/authorization for operator access, rate limiting, abuse controls, file-type/size limits, malware scanning, encryption, audit logging, retention/deletion, data-subject handling, safe error messages, and redacted logs. Real patient data is prohibited in development/testing.

## Consequences

The project must do additional privacy/security design before case submission can launch. Contact/newsletter workflows may be implemented earlier only with approved synthetic/test destinations and data handling.

## Open decisions

Provider, region, storage, notification routing, access roles, retention, deletion workflow, legal basis/consent, and breach response remain Unknown-TODO. A threat model and risk acceptance are required before any clinical upload implementation.
