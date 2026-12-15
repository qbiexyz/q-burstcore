# Design reference map

Consult the relevant source when needed. These are influences and checks. No third-party Skill, asset pack, script or specific UI library is required.

## Direction and critique

- [Impeccable](https://github.com/pbakaus/impeccable) and its [critique workflow](https://impeccable.style/docs/critique/) inform targeted diagnosis, hierarchy, copy and the choice to increase or reduce emphasis.
- [Taste Skill v2.5.1](https://github.com/Leonxlnx/taste-skill/releases/tag/v2.5.1) and [Anthropic frontend-design](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md) inform distinctive composition, intentional typography and concrete art direction. Avoid universal style bans or scores.
- [Interface Design](https://github.com/Dammyjay93/interface-design), [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) and [DESIGN.md](https://github.com/google-labs-code/design.md) inform domain cues, coherent roles and reuse of project decisions. No extra database or design document is required.
- [Vercel guidelines](https://vercel.com/design/guidelines) and [Emil Kowalski's skills](https://github.com/emilkowalski/skills) inform interaction details, keyboard access and restraint in frequent motion.

## Data communication

- [OpenAI web data visualization](https://github.com/openai/plugins/tree/main/plugins/build-web-data-visualization) informs strategy, dashboard states and testing marks against source values.
- [FT Visual Vocabulary](https://github.com/Financial-Times/chart-doctor/blob/main/visual-vocabulary/README.md) and [UK Analysis Function](https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-charts/) help match comparison, annotation and accessible presentation.
- [Tableau dashboard guidance](https://help.tableau.com/current/pro/desktop/en-us/dashboards_best_practices.htm) informs prioritization, filtering and layout at actual viewing size.

## Platform checks

- [WCAG 2.2](https://www.w3.org/WAI/WCAG22/quickref/), [ACT](https://www.w3.org/WAI/standards-guidelines/act/) and [Chinese layout requirements](https://www.w3.org/International/clreq/) inform accessibility evidence and typography. Isolated checks cannot establish full conformance.
- [Android accessibility](https://developer.android.com/design/ui/mobile/guides/foundations/accessibility), [Compose testing](https://developer.android.com/develop/ui/compose/accessibility/testing), [adaptive layouts](https://github.com/android/skills/blob/main/jetpack-compose/adaptive/SKILL.md) and [Material research](https://design.google/library/expressive-material-design-google-research) inform native controls, resizing and purposeful emphasis.
- Google's [Compose performance](https://github.com/android/skills/blob/main/jetpack-compose/jetpack-compose-performance/SKILL.md) and [Android Profiler](https://github.com/android/skills/blob/main/profilers/android-profiler/SKILL.md) inform runtime diagnosis. OpenAI's [Android Emulator QA](https://github.com/openai/plugins/blob/main/plugins/test-android-apps/skills/android-emulator-qa/SKILL.md) and [Android Performance](https://github.com/openai/plugins/blob/main/plugins/test-android-apps/skills/android-performance/SKILL.md) inform flow checks and comparable measurement.
- [PowerPoint](https://support.microsoft.com/en-us/accessibility/powerpoint/make-your-powerpoint-presentations-accessible-to-people-with-disabilities) and [Excel](https://support.microsoft.com/en-us/accessibility/excel/accessibility-best-practices-with-excel-spreadsheets) inform reading order and navigable structure.

When revising, use [Skill authoring guidance](https://learn.chatgpt.com/docs/build-skills) and verify behavior with representative inputs. Treat live upstream content as reference material. Check relevance, provenance and compatibility before adopting changes.
