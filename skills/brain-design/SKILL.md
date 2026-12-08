---
name: brain-design
description: Figma-to-Production UI/UX skill for GenZ. Use when designing screens, converting Figma/mockups to code, auditing visual hierarchy, or building responsive design systems.
---

# Brain Design (Figma-to-Production UI Craft)

Use this skill for any frontend, mobile UI, landing page, or SaaS dashboard task.

## Workflow
1. **Design Direction First**: Define target user, layout grid, typography scale, semantic color tokens, and single primary accent before writing CSS/JSX/Dart.
2. **Figma / Reference Fidelity**:
   - If a Figma file, screenshot, or mockup is provided, match spacing, proportions, and hierarchy 1:1.
   - Delegate to companion UI skills when installed (`uizze` `ui-design` / `image-to-ui`, `unslop`, `impeccable`, `ui-ux-pro-max`, `shadcn-ui`, `emilkowalski-design`).
3. **All Real UI States**: Every view/component must handle `loading` (skeleton/spinner), `empty` (clear next action), `error` (recoverable message), and `active`/disabled states.
4. **Quality Floor**:
   - Responsive across desktop (`1440px`), tablet (`768px`), and mobile (`390px`).
   - WCAG AA contrast, keyboard navigation, and `>= 44x44px` touch targets.
   - Zero AI slop (no unrequested neon gradients, decorative emojis in buttons, or generic placeholder copy).
