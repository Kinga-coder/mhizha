# EVL Revised Development Plan v0.2

Dec 12, 2026 · @Eng Shoko

## Summary

EVL is a non-profit electrical learning lab whose rule is: **no calculation without its consequence.** Every number a learner computes is tied to something they can see happen on a realistic model — a lamp dimming, a cable warming, a motor slowing, a breaker tripping — and to the real equipment it represents.

The aim is graduates who walk onto a site and recognise what they studied: a house distribution board, a three-phase motor terminal box, a solar inverter and battery bank, a transformer nameplate. Learners who can do the sums but cannot connect them to the hardware are the problem EVL exists to fix.

Decisions in this version:

- **Non-profit for now.** No paying customers in the first phase; success is measured by learning outcomes, not revenue. Funding comes from grants, sponsors and partners.
- **AC at the centre.** Phasors, RMS, impedance, power factor and three-phase systems are the core, because they are where calculation and physical intuition separate most.
- **Real contexts throughout.** Houses, renewable energy systems, motors and electrical machines are the settings for every lesson, not later add-ons.
- **Real-world view of every model.** Each simulated component has a schematic symbol, a realistic illustration, a nameplate and real terminal markings, kept in step with the simulation.
- **The founder is the first learner** and tests every lesson as it is released.

The curriculum covers all of electrical engineering from day one through concept pages; interactive depth grows release by release. Digital twins, forensic tools and other engineering disciplines from v0.1 remain the long-range direction.

## Learners and partners

The first learners are electrical engineering and electrical-trade students in Zimbabwe and Zambia, with access free. Partners supply reviewers, real equipment examples and learners; nobody is a paying customer in this phase.

| Group | Role | What they get or give |
| --- | --- | --- |
| University and polytechnic electrical students | Primary learners | Fundamentals linked to real installations; a portfolio of completed labs |
| Apprentices and trade learners | Primary learners | Wiring and fault-finding practice on houses, motors and solar systems without live risk |
| Recent graduates starting work | Learners | A bridge from theory to site before their first job |
| Lecturers and instructors | Partners | Ready-made labs to assign; they report where students struggle |
| Practising engineers and electricians | Volunteer reviewers and mentors | Check that models and illustrations match what is seen on site |
| Installers, utilities and renewable energy companies | Partners and sponsors | Photos, nameplates and real system examples (with permission); possible sponsorship of a track |
| The founder | First learner and tester | Completes each lesson cold and logs defects |

Employers and mining houses are not treated as payers. They may still be useful later as sources of real examples and as places where graduates show whether the training worked.

## Teaching principle

Learners see the real equipment and predict what will happen before any calculation is shown. The calculation then explains what they already watched and measured, and each lesson ends by recognising the same idea in a new real situation.

&#91;embedded content: Teaching loop · 7 steps\]

The learner sees the real equipment and predicts its behaviour before any formula appears. The calculation (highlighted) sits fifth, as the explanation of what was seen and measured.

How the product enforces it:

- **Predict before reveal.** The calculated answer and the simulated reading stay hidden until the learner commits a prediction (higher, lower, trips, does not trip, or a rough value).
- **Every number has a visible effect.** Lamp brightness, motor speed and direction, cable and motor temperature, breaker and RCD trips, meter needles and scope traces all respond to the same solved values.
- **Three views, one state.** Schematic, realistic illustration and nameplate/terminal views update together, so the symbol on paper is always linked to the hardware.
- **Real-world recognition checks.** Each lesson ends with real photographs or short scenarios: identify the component, its terminals, the likely reading, or the fault.
- **Wrong actions have real consequences.** Miswiring, wrong meter range or missing earth changes the simulation and is explained, rather than being blocked by a message.
- **Calculator without the model is not allowed.** Formula tools are always opened from a model; there is no free-standing worksheet mode.

## Curriculum map

The curriculum covers electrical engineering from first principles to power systems and automation, and a learner can enter any area at any time. Every topic has a concept page from the start; the depth of its interactive labs grows release by release. Breadth is never held back to match the build order.

All areas share one set of models, so the motor met in machines is the same motor wired in a house pump circuit, fed by a solar inverter, protected by a relay and controlled by a PLC.

| Area | Topics | Real-world anchors |
| --- | --- | --- |
| 1. Foundations | Charge, voltage, current, resistance; Ohm's and Kirchhoff's laws; series/parallel; power and energy; Thevenin/Norton; superposition; capacitors and inductors; RC/RL transients | Batteries, torches, heaters, a car electrical system, a utility energy meter |
| 2. Electromagnetism | Magnetic fields, flux, induction, Faraday and Lenz, force on conductors, magnetic circuits, saturation, hysteresis, eddy currents | Relay and contactor coils, a generator, a clamp meter's core, transformer laminations |
| 3. AC circuits | Sine waves, RMS and peak, phasors, reactance and impedance, resonance, real/reactive/apparent power, power factor and correction | Kettle versus motor current, fluorescent ballasts, LED drivers, capacitor banks, a utility bill |
| 4. Three-phase systems | Generation, line and phase values, star and delta, balanced and unbalanced loads, neutral current, phase sequence, three-phase power measurement | Supply cables and colour codes, a three-phase meter, a motor terminal box (U1 V1 W1) |
| 5. Measurement and instruments | Multimeter, clamp meter, scope, insulation tester, earth tester, loop tester, phase rotation meter; meter loading, accuracy, safe test procedures | The meters themselves, with correct and incorrect connections |
| 6. Domestic installations | Supply intake, metering, distribution boards, MCBs, RCDs, surge protection, cable sizing, voltage drop, earthing systems, lighting and socket circuits, geysers, stoves, pumps, testing and inspection, fault-finding | A real house DB, an earth electrode, a geyser and its thermostat, a borehole pump |
| 7. Commercial and industrial installations | Sub-boards, busbars, cable trays and routes, motor circuits, power factor correction, standby generators, changeovers, lighting design basics | A factory MCC, a shop sub-board, a standby generator set |
| 8. Transformers | Ideal and real transformer, equivalent circuit, losses, efficiency, regulation, vector groups, tap changers, CTs and VTs | Pole-mounted and mini-substation transformers, nameplates, a CT in a meter cabinet |
| 9. Rotating machines | Induction motors (slip, torque–speed, starting, efficiency), synchronous machines and generators, DC machines, single-phase motors, nameplates and duty | A borehole pump motor, a fan, a diesel generator, a car alternator |
| 10. Motor control and drives | DOL, star–delta, soft starters, forward/reverse, interlocks, overloads, VFDs, braking | A starter panel, a conveyor drive, a VFD keypad |
| 11. Power electronics | Diodes, rectifiers, thyristors, transistors as switches, DC–DC converters, inverters, PWM, harmonics they create | Phone chargers, LED drivers, solar inverters, VFDs, UPS |
| 12. Renewables and storage | PV cells and arrays, irradiance and temperature, MPPT, string design, inverters (grid-tie, off-grid, hybrid), batteries and BMS, sizing for load-shedding, wind and micro-hydro basics | Rooftop PV, hybrid inverters, battery banks, a solar borehole pump |
| 13. Power systems | Generation, transmission and distribution, per-unit, load flow, voltage control, reactive power, fault levels and symmetrical components | Power stations, substations, ZESA/ZESCO network examples, overhead lines |
| 14. Protection | Fuses, MCB and MCCB curves, RCDs, relays (overcurrent, earth fault, differential, distance), discrimination and coordination, arc flash | A substation relay panel, a factory incomer, a house DB that trips the wrong breaker |
| 15. Power quality and earthing | Harmonics, THD, flicker, voltage dips and swells, unbalance, resonance; earthing systems (TN, TT, IT), bonding, lightning protection | A rectifier-heavy office, a lightning-struck farmhouse, a noisy VFD installation |
| 16. Control, PLC and instrumentation | Relay logic, PLC ladder and other IEC 61131-3 languages, sensors and transmitters, 4–20 mA, PID, HMI and SCADA basics | A pump station panel, level sensors, a tank, an HMI screen |
| 17. Safety and professional practice | Electric shock physiology, isolation and lock-out, permits, standards and regulations, inspection, reports and documentation | Lock-out kits, permit forms, test certificates |

Every lesson in every area follows the same loop (see Teaching principle) and ends with a recognition check on real photographs or equipment.

## First release scope

The first release opens the whole curriculum map at once: every one of the 17 areas has its core concept pages, real-world photo sets and a free sandbox. Interactive guided labs start where the models are validated first — foundations, AC, three-phase, measurement and the house — and spread to the other areas release by release.

Three layers, built in parallel:

| Layer | What it gives the learner | Day-90 coverage |
| --- | --- | --- |
| Concept pages | Explanation at basic, engineering and advanced depth; equations with units and assumptions; real photos, nameplates and terminal markings; misconception checks | All 17 areas, about 4–6 core pages each (roughly 80–100 pages), each reviewed |
| Sandbox | Free building with every validated model, any supply, any meter; no fixed exercise | All validated models (see below) |
| Guided labs | The full predict → simulate → measure → calculate → explain → recognise loop with scoring | About 25 labs across areas 1, 3, 4, 5 and 6, plus an introductory lab each in 8, 9 and 12 |

Validated models at day 90: DC and AC sources with source impedance, R/L/C, lamps and heaters, kettle, fridge compressor, cables with heating, fuse, MCB, RCD, earth electrode, single-phase and three-phase induction motor (steady state + start), single-phase transformer (ideal + losses), simple PV panel with irradiance, multimeter, clamp meter, two-channel scope, insulation tester.

Later releases deepen labs in machines, drives, power electronics, renewables, power systems, protection, power quality and PLC, in the order learners and lecturers ask for them.

Rules carried from v0.1: missing data stays unknown, the editor never silently repairs a circuit, and a wrongly connected meter changes the circuit instead of showing a scripted message.

## Architecture decisions

Education-grade simulation runs in the browser so trainees get instant feedback on slow links and offline; the server stores projects and cohorts and independently re-checks every component model.

&#91;embedded content: MVP architecture · browser and server\]

The browser and server solvers run the same AC fixtures; any mismatch beyond tolerance blocks a release.

- **One model, three synchronised views.** Every component instance drives its schematic symbol, its realistic illustration and its nameplate/terminal view from the same state, so a change in one view is seen in all of them.
- **Wide design, staged schemas.** The typed graph is designed for every curriculum area from the start, but schemas are built only for the models validated at day 90 (DC/AC circuits, house wiring, induction motors, single-phase transformer, simple PV). Other models get reserved extension points.
- **AC solver in the browser.** Phasor solution for steady state, a time-domain pass for scope waveforms and motor starting, and lumped thermal rise. Results are deterministic and run offline.
- **Modular monolith.** Python/FastAPI and PostgreSQL on the server, React/TypeScript in the browser, kept fully separate from KINGA's stack and data.
- **Licences checked in week 1.** Confirm ngspice and any illustration or photo sources allow free public use and redistribution.
- **Accessible 2D.** Realistic 2D illustrations instead of 3D in the first year; keyboard-operable editor.

## Model and realism assurance

Every model and every concept page is checked twice before learners see it: once for physics, once for whether it looks and behaves like the real thing on site. The founder is learning through the product, so he is not the reviewer for either.

- **Physics review:** a contracted or volunteer electrical engineer signs off equations, parameters, operating limits and fidelity level for each model; golden tests compare browser results with hand calculation and server ngspice.
- **Realism review:** a practising electrician or technician checks illustrations, terminal markings, cable colours, nameplates and meter behaviour against real equipment and local practice (Zimbabwe and Zambia).
- **Photo library:** real photographs of installations, nameplates and faults, used with written permission and with people and addresses removed.
- **Component passport:** ports, parameters with units and source, operating envelope, fidelity level, limitations, reviewers and dates.
- **Release labels:** experimental, reviewed, validated-for-stated-use. Nothing ships unlabelled.
- **Safety wording:** every lab states that simulated practice does not replace isolation procedures, permits or supervised competence on live installations.
- **AI-drafted content:** concept pages may be drafted with AI help, but no page is published without both reviews; AI must not invent values or standards.

## 90-day delivery plan

Content and software run as two parallel streams from week 1: the content stream writes and reviews concept pages across all 17 areas, while the software stream builds the models and labs. Each fortnight ends with something a learner can use.

1. **Weeks 1–2 — Foundations.** Recruit physics and realism reviewers; agree with 2–3 lecturers on the curriculum map and lab list; set the page template (three depths, photos, misconception checks); freeze the model contract; licence check.
2. **Weeks 3–4 — Model and solver.** Typed graph with units; browser DC/AC phasor solver and waveform pass; golden tests. Content: areas 1–4 concept pages drafted and reviewed.
3. **Weeks 5–6 — Editor and real-world views.** Circuit editor with schematic, realistic illustration and nameplate views kept in step; multimeter and clamp meter. First guided labs in Foundations and AC. Content: areas 5–8.
4. **Weeks 7–8 — Three-phase and the house.** Three-phase supply, star/delta, motor model, MCB/RCD/earth; the house model with DB, circuits and geyser. Labs in areas 4 and 6. Content: areas 9–12.
5. **Weeks 9–10 — Instruments and recognition.** Scope and insulation tester; recognition checks on real photos; transformer and PV introductory labs. Content: areas 13–17.
6. **Weeks 11–12 — Pilot readiness.** Offline caching, class codes, lecturer view, lab report export; all pages and labs carry review labels; backups tested.
7. **Week 13 — Pilot start.** First class of learners begins; baseline recognition and calculation tests taken.

The founder completes each released lab cold every fortnight, predicting and calculating by hand first, and logs physics and usability defects.

If the plan slips, guided labs are reduced before concept-page coverage or reviews: breadth of understanding comes first, depth of interaction follows.

## Pilot and non-profit funding

The pilot is free for learners and judged on learning outcomes, especially whether students can recognise real equipment and predict real effects. Funding is sought from organisations that benefit from better-prepared electrical graduates, without making any of them a customer.

**Pilot design**

- One or two classes (30–80 learners) at a university, polytechnic or trade college, with a named lecturer.
- Baseline and end tests: a calculation test, a recognition test on real photographs (identify the component, its terminals and what a reading means) and a predict-the-effect test.
- Measures: labs completed, prediction accuracy, recognition score change, lecturer feedback, learner feedback, time spent per lab.
- Output: a short public pilot report used for funding applications.

**Funding sources to approach**

| Source | What to ask for | Why they might give |
| --- | --- | --- |
| Education and energy-access grant makers | Development costs for a defined set of areas | Skills for the energy transition and electrification |
| Renewable energy installers and equipment suppliers | Sponsorship of an area (for example renewables), equipment photos and data | Better-trained installers and technicians in their market |
| Utilities and power producers | Sponsorship of power systems and protection areas; real network examples | Graduates who understand their networks |
| Professional bodies (for example ZIE in Zimbabwe, EIZ in Zambia) | Volunteer reviewers, mentors, CPD recognition for contributors | Member engagement and graduate quality |
| Universities and colleges | Learners, lecturers' time, feedback, and possibly hosting | Better lab provision without buying rigs |
| Individual donors and engineers | Small donations, photos, review time | Giving back to the profession |

The legal form (trust, NPO or a non-profit programme hosted by a partner institution) is an open decision. EVL stays separate from KINGA and Noohra; any field material from Noohra needs written permission and anonymisation.

## Team, budget and founder hours

The 90 days need one contracted developer, a part-time content editor, two reviewers and about 15 founder hours a week (an assumption to confirm). With the wider curriculum, content and review are the main constraint, not code.

| Role | Commitment | Responsible for |
| --- | --- | --- |
| Founder | \~15 h/week (assumed) | Curriculum ownership, partner and funder relationships, first learner and tester |
| Full-stack developer (contract) | Full time, 13 weeks | Solver, editor, real-world views, labs, lecturer view |
| Content editor (part-time) | \~20 h/week | Drafting concept pages to the template, sourcing photos, managing reviews |
| Physics reviewer (honorarium or volunteer) | 4–6 h/week | Equations, parameters, model limits |
| Realism reviewer (honorarium or volunteer) | 3–4 h/week | Photos, terminal markings, local practice, meter behaviour |

Budget hypothesis for 90 days: USD 15–30k cash, mostly the developer and content editor, excluding founder time. Get quotations before committing; apply for the first grant in parallel so the second phase is funded before the first ends.

## Learning-outcome gates

Three gates decide whether EVL continues, changes approach or pauses. Each is judged on evidence agreed beforehand.

| Gate | When | Continue if | Change approach if | Pause if |
| --- | --- | --- | --- | --- |
| Partners | End of week 4 | 2+ lecturers commit a class; both reviewers in place | Only individual learners interested: adjust to self-study first | No lecturer and no reviewer |
| Pilot start | Week 13 | All 17 areas have reviewed concept pages; \~25 labs live; 30+ learners enrolled | Coverage below half: extend content stream before adding labs | No pilot class |
| Pilot result | About month 6 | Recognition and predict-the-effect scores improve clearly from baseline; lecturers want to continue; first grant or sponsor secured | Learners finish labs but scores do not move: rework the teaching loop | Low use and no improvement |

Pause means stopping spend and keeping all content and code, not deleting the work.

## Roadmap after day 90

After day 90 the concept pages are complete; each phase deepens the interactive labs and models in more areas. The order follows lecturer and learner demand, and durations assume the team continues.

1. **Months 4–6 — Pilot and harden.** Run pilots; fix what lecturers and learners report; expand house and three-phase labs; add more real photo sets.
2. **Months 6–12 — Machines, drives and renewables.** Full transformer and induction-motor labs, synchronous generators, motor starters and VFDs, PV with MPPT, hybrid inverters, batteries and load-shedding backup design.
3. **Months 12–18 — Industrial and control.** Commercial and industrial installations, power electronics, PLC and instrumentation, power factor correction, standby generators.
4. **Months 18–30 — Power systems and protection.** Load flow, fault levels, protection coordination, power quality and earthing studies, using server solvers (pandapower, OpenDSS).
5. **Year 3 onwards — Professional tools and other disciplines.** Installation twins, forensic investigation workflow, and mechanical, hydraulic and thermal areas linked to the founder's CFD and FEA learning.

## Open decisions

- [ ] Confirm the 17-area curriculum map and its order of lab deepening.
- [ ] Choose the legal form: trust, NPO, or a programme hosted by a partner institution.
- [ ] Name 2–3 lecturers and institutions to co-design labs and run the pilot.
- [ ] Recruit the physics and realism reviewers (paid honorarium or volunteer).
- [ ] Confirm realistic founder hours per week for the next six months.
- [ ] Confirm the 90-day budget ceiling and the first grant or sponsor to approach.
- [ ] Decide which national standards and practices to follow first (Zimbabwe, Zambia, or both, with IEC as the base).
- [ ] Decide the working name and domain.