---
name: implementation
description: Stack-neutral implementation procedure for features, fixes, and tests.
---
# Implementation

Load after requirements and architecture are approved. Follow the chosen stack annex and inward dependency rules. Define contracts first, implement against stubs or fakes, validate boundaries, map errors safely, add tests, then wire real persistence and integrations behind adapters. Run formatter/linter/build/tests and record exact evidence. Do not introduce a framework, datastore, or dependency without the required decision record.
