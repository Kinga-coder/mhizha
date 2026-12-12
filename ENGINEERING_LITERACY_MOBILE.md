# Engineering literacy, instrumentation and mobile access — v0.19
Founder direction, 12 December 2026. Mandatory extension to PRA-01–12; pending tracker mapping and acceptance.

- LIT-01: Bidirectional recognition of actual equipment, standard symbols, terminal markings, names, functions, applications, ratings and limitations. Distinguish generic and manufacturer-specific assets. Version and verify IEC/ISO/ANSI conventions and rights; no invented symbols.
- LIT-02: Engineering language in context: abbreviations, units, prefixes, drawing tags, nameplates, datasheets, manuals, single-line, wiring, ladder, P&ID, hydraulic and mechanical drawings. Searchable glossary, pronunciation where useful, plain-language explanations, technical English and extensible local-language support.
- LIT-03: Instruments are interactive models: controls, probes/ports, mode, range, resolution, accuracy, loading, calibration, uncertainty, placement, safety limits and invalid readings. Cover electrical, mechanical, thermal, fluid and solar instruments. Solver-derived readings; distinguish ideal and realistic modes. No real live-work instructions implied by virtual training.
- LIT-04: Assess recognition both ways, drawing interpretation, terminology, instrument selection, setup, measurement, uncertainty, fault diagnosis and technical reporting. Independent tasks hide answers; safety-critical failures separately assessed. Link to supervised physical practical tasks.
- MOB-01: Mobile-first responsive web/PWA proposal; Android and iOS browser testing, touch and keyboard, tap-to-connect alternative to dragging, pinch/zoom and pan, large touch targets, portrait lessons and landscape optional workshop, accessible text equivalents. Core practical tasks must work on phones, not merely display.
- MOB-02: Low-bandwidth asset packs, offline lessons and supported local simulations, explicit download size, resumable sync, conflict handling, shared-device privacy, tenant isolation and no mandatory continuous AI connection. Advanced compute may require server or desktop; clearly disclose limits.
- MOB-03: Release evidence includes representative low-cost Android and iOS devices, small viewport, interrupted connectivity, memory/battery and responsiveness tests, accessibility and learner completion. Device targets and budgets to be measured and agreed, not claimed now.

First DC workshop gate includes symbol-to-equipment matching, terminology, virtual meter mode and probe placement, measurement interpretation, hidden fault and independent assessment, all usable on a phone. PV slice extends this to actual equipment terminals, datasheets, irradiance and DC/AC measurements. Existing 191 drafts and 295 criteria unchanged until formal mapping.

## v0.20 — Embedded contextual practical learning (founder direction)
CTX-01: Equipment libraries are supporting infrastructure, never a substitute for instruction. Every applicable lesson explicitly introduces equipment, symbols, terminology and instruments at the point of engineering need, before independent use.
CTX-02: Each introduction covers purpose, physical appearance, construction and operating principle, symbol and drawing context, terminal/port identification, ratings and datasheet interpretation, selection, compatibility, limitations, safe use, measurement, failure modes and maintenance as applicable to level. Progressive disclosure avoids overwhelming beginners; advanced aspects recur at higher levels. Justify omissions.
CTX-03: Lesson authoring must sequence explanation, recognition, prediction, guided virtual assembly/operation, instrument selection and measurement, interpretation, realistic faults, independent assessment and transfer to supervised physical practice. Embed interactive equipment inspection and terminology in the lesson; optional library lookup is supplementary. Reuse canonical assets and solver models.
CTX-04: Track exposure, guided practice and independent demonstrated competence separately for equipment, symbols, vocabulary and instruments. Revisit in increasingly complex systems; assess transfer with unfamiliar equipment variants and drawings. No credit for merely opening a library entry.
CTX-05: Audit each of 191 existing drafts for contextual introductions, prerequisites, depth, practical tasks and assessments; record gaps and evidence. First DC and PV workshop release gates require embedded introductions and mobile-accessible interactions, not links to a separate library. No new acceptance counts or implementation claims until formal mapping and verification.



## v0.21 — Contextual tools, workmanship and safety
Apply TLS-01–02 and SAF-P01–05 in TOOLS_WORKMANSHIP_SAFETY.md as controlling requirements. Embed risk-proportionate safety and tool competence in lessons and practical assessments; safety-critical failures block competency acceptance. Audit and tracker mapping pending; no implementation or independent review claimed.


## v0.22 — Physical causality
Apply CAU-01–04 in EVL-032: explain physical causes and measurement before parameter manipulation; distinguish illustrative scenarios from validated models. Audit and tracker mapping pending.
