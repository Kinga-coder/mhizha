# Mhizha v0.18 — Practical engineering access charter
Founder direction, 12 December 2026. Controlling amendment to v0.17; supersedes conflicting product framing and first-release scope. Existing IDs remain stable. No implementation or acceptance claimed.

## Mission
Bridge the gap between engineering education and practical competence, especially where African institutions lack adequately equipped laboratories. Provide affordable, accessible virtual workshops, laboratories and professional design environments, from beginner to researcher. Complement rather than replace supervised physical practice, licensing and safety training.

## Mandatory product requirements
- PRA-01: Five integrated environments: classroom, physical-equipment workshop, experimental laboratory, professional design studio, research laboratory. One project and canonical model across all.
- PRA-02: Equipment library contains recognisable physical representations, schematic symbols, terminal IDs, pin/port types, ratings, operating limits, manuals, source/version provenance and model fidelity. Generic equipment clearly labelled; manufacturer-specific data verified and rights cleared.
- PRA-03: Physical terminal connections, cable routing and schematic connectivity are synchronised through canonical ports/nets. Physical layout is distinct from electrical topology; connection errors may be represented safely for training. No silent topology repair.
- PRA-04: Virtual instruments have measurement modes, ranges, loading, placement, units and limitations; measurements derive from the solver, not AI or decorative animation.
- PRA-05: Every practical lesson links theory, equipment recognition, drawing interpretation, prediction, assembly, measurement, calculation, explanation, fault diagnosis, independent assessment and real-world transfer. Use justified exceptions for purely mathematical topics.
- PRA-06: Guided practice explains errors and consequences; independent assessment withholds solutions until submission, captures evidence and scores method, safety, interpretation and result separately. Virtual proficiency is not a licence or physical competence certificate.
- PRA-07: Professional projects include requirements, equipment selection, drawings, protection, commissioning plans, troubleshooting, documentation and limitations. Standards edition/jurisdiction/source must be verified; no unsupported compliance claims.
- PRA-08: Safety: virtual-only hazardous scenarios; no live plant control. Teach isolation, verification and supervision; unsafe actions flagged and safety-critical assessment failures cannot be compensated by other marks.
- PRA-09: Low-bandwidth 2D-first, keyboard/touch accessible, offline-capable learning where feasible, low-spec device testing, downloadable text alternatives, local units/grid/jurisdiction profiles. No mandatory 3D or continuous AI connection. Institutional shared-device privacy and tenant isolation.
- PRA-10: Engineering assurance: analytical references, independent numerical comparisons, conservation and convergence where applicable, model passports and documented limitations. AI explains; deterministic engines calculate. Independent review before release.
- PRA-11: Research extends same canonical models with versioned equations, reproducible experiments, uncertainty, validation and export. Physical fidelity must be stated; no claims beyond evidence.
- PRA-12: Curriculum depth audit across all 191 drafts; retain IDs, map overlaps and prerequisites; dedicated solar pathway proposed with 24 topics (see PRACTICAL_CURRICULUM.md). Expand other disciplines by demonstrated needs, not arbitrary counts.

## First release gate: virtual DC workshop
A learner recognises a source, resistor, switch, fuse, wires and meter; reads ratings and schematic; assembles a safe virtual low-voltage circuit via terminals; observes open/closed states; measures voltage and current with correctly placed virtual instruments; predicts and explains results; diagnoses a hidden open connection; submits independent practical task and receives rubric-based feedback. Physical and schematic views share one netlist and deterministic solver. Save/reopen, accessible non-drag alternative, offline fixture and model limitations. Verify against hand calculations and independent reference solver; record learner observation and specialist review. No mains installation instructions or live control. Next vertical slice: PV workshop with real equipment recognition, strings, inverter/battery compatibility, protection, measurement and fault diagnosis.

## Governance
All PRA requirements are proposed mandatory gates, not accepted criteria. Reconcile into EVL-014 and FEATURE_REGISTER before implementation; preserve existing 74 packages/295 criteria until formally mapped. Review all 36 specs and 191 drafts against this charter, log gaps, and verify uploaded source integrity. No new lesson counts or approvals until evidence exists.


## v0.19 — engineering literacy and mobile access
ENGINEERING_LITERACY_MOBILE.md adds mandatory LIT-01–04 and MOB-01–03 requirements; first workshop must demonstrate mobile practical competence.


## v0.20 — Contextual learning amendment
Apply CTX-01–05 in ENGINEERING_LITERACY_MOBILE.md as controlling requirements. Embed equipment, symbols, language and instruments within sequenced lessons; library access alone does not satisfy learning or acceptance. Audit and tracker mapping pending; no implementation claimed.


## v0.21 — Contextual tools, workmanship and safety
Apply TLS-01–02 and SAF-P01–05 in TOOLS_WORKMANSHIP_SAFETY.md as controlling requirements. Embed risk-proportionate safety and tool competence in lessons and practical assessments; safety-critical failures block competency acceptance. Audit and tracker mapping pending; no implementation or independent review claimed.


## v0.22 — Physical causality
Apply CAU-01–04 in EVL-032: explain physical causes and measurement before parameter manipulation; distinguish illustrative scenarios from validated models. Audit and tracker mapping pending.


## v0.23 — Universal real-world fidelity
Apply RWF-01–08 in REAL_WORLD_FIDELITY.md to every module and lesson. Require recognisable equipment and authentic engineering context, linked representations, realistic actions and evidence of transfer; abstractions require justification. Mobile and independent review gates apply. Audit and tracker mapping pending; no implementation claimed.


## v0.24 — Curriculum balance
Apply BAL-01–07 in CURRICULUM_BALANCE.md. Require finite pathways, progressive depth, reusable knowledge, realistic workload and measured completion without compromising essential competence or safety. Audit and tracker mapping pending; no implementation claimed.
