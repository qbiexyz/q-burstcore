# Visual direction and design systems

## Start from the product

Name the primary action or question and what the audience should notice first. Use the product's real objects, content, rhythm of use and environment to shape the composition. A reader can take its hierarchy from text and reading position. A ledger can align dates, transaction groups and amounts so the financial history itself provides structure.

For new work and explicit redesigns, allow a strong point of view. Consider an unexpected scale relationship, an editorial grid, an asymmetric crop, a distinctive rhythm or a domain-specific interaction. Choose the move that improves recognition and reading. A quiet tool can still have character through typography and information placement. Keep exceptions purposeful and familiar controls recognizable.

For consequential choices compare genuinely different structures, such as starting with recent transactions versus showing cash flow over time. Test each against the same content and task. Use small prototypes only when useful and authorized. Recommend a direction. Involve the user when the tradeoff changes the product, audience or important preferences. No automatic approval round.

## Resolve a design-system change

Compare the approved screen, component library and implementation on the same state. Identify whether a difference belongs to content, a component variant, a semantic token or one local exception. For example, increasing a warning color's contrast may affect disabled and selected states wherever the token is shared. Inspect another consumer in each affected theme. For a one-screen fix, preserve shared defaults. For a redesign verify a second screen with different density before generalizing the rule.

## Sustain it across screens

Reuse approved examples, current components, theme and any maintained design guidance. Separate intentional conventions from incidental one-off styling. Within the existing system establish meaningful type roles, spacing, surface hierarchy, semantic colors, interactive states and recurring layout behavior. Keep focus, contrast, error and selected states legible across supported themes.

Translate choices into the artifact's native theme, styles or reusable components where appropriate. Let layouts vary with the task. Avoid a second token system or compulsory design file. On a local edit, preserve surrounding density, brand and hierarchy. On a redesign, check the primary screen and a harder adjacent state for consistency.

## Use an existing design system

Read the project's maintained component examples and design tokens, including an existing `DESIGN.md` when relevant. Trace one prominent component from its intended role to the real implementation. Check the same semantic role in two screens and one difficult state, such as a disabled action during a failed save. Explain intentional differences. Check actual rendered contrast and interaction even when token validation passes.

For example, a reading app can preserve a recognizable last-read position in its library, detail and resume views. The visual treatment can change with space while the title, position and next action stay consistent. Do not create design files or install tools for critique alone. See [Impeccable](https://github.com/pbakaus/impeccable) and [Google's design format](https://github.com/google-labs-code/design.md).
