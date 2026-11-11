# Design Guidelines — {Product name}

> Template. Replace every `{placeholder}`, delete guidance lines in `>` blockquotes, and remove sections that truly don't apply (say why in **Out of scope**).

| Field | Value |
| ----- | ----- |
| Version | {0.1.0} |
| Status | {Draft / In review / Approved} |
| Owner | Design Lead |
| Last updated | {YYYY-MM-DD} |
| Related docs | [Feature index](../product/feature-index.md) · [Components](components.md) · [Architecture](../architecture/) |

## 1. Overview

{One short paragraph: what the product is, who uses it, and what the design must achieve for them.}

### 1.1 Audience and context

| Item | Decision |
| ---- | -------- |
| Primary users | {e.g. small-business owners, non-technical} |
| Devices / platforms | {e.g. desktop web first, mobile web second} |
| Usage conditions | {e.g. at a desk, short sessions on the go, low bandwidth} |
| Languages / locales | {e.g. en-US, pt-BR; RTL: no} |
| Accessibility target | {WCAG 2.2 AA} |

### 1.2 Assumptions

> Things not confirmed by stakeholders. Each one states its impact if wrong.

| # | Assumption | Impact if wrong |
| - | ---------- | --------------- |
| A1 | {e.g. No existing brand assets} | {Palette and type would need to be redone} |

### 1.3 Out of scope

- {e.g. Dark theme — tokens prepared, not designed yet}

## 2. Design principles

> 3–5 principles specific to this product. Each one must help settle a real design argument. "Simple" or "modern" alone doesn't count.

1. **{Principle}:** {what it means in practice}. *Example:* {a concrete decision it drives}.
2. **{Principle}:** {…}
3. **{Principle}:** {…}

## 3. Style direction

| Item | Decision |
| ---- | -------- |
| Personality | {e.g. calm, trustworthy, quietly confident} |
| Density | {Compact / Comfortable / Spacious} |
| Visual references | {Products or sites used as reference, and what is taken from each} |
| Anti-references | {What we deliberately avoid, and why} |

**Rationale:** {Why this direction fits the audience and the goals.}

## 4. Design tokens

> Tokens are the single source of truth. The prototype and the production code use these names, never raw values. Naming: `{category}-{role}-{variant}` (e.g. `color-text-muted`).

Tokens file: `{docs/design/tokens.json or tokens.css}`

### 4.1 Color

#### Palette (primitives)

| Token | Value | Swatch / note |
| ----- | ----- | ------------- |
| `color-brand-500` | `{#2F6FEB}` | {Main brand hue} |
| `color-brand-600` | `{#…}` | {Hover / pressed} |
| `color-neutral-0` | `{#FFFFFF}` | |
| `color-neutral-50` … `color-neutral-900` | `{…}` | {Neutral scale} |
| `color-green-500` / `color-amber-500` / `color-red-500` / `color-blue-500` | `{…}` | {Status hues} |

#### Semantic roles

> Components use semantic tokens only, never primitives.

| Token | Light | Dark | Usage |
| ----- | ----- | ---- | ----- |
| `color-bg-canvas` | `{neutral-0}` | `{neutral-900}` | Page background |
| `color-bg-surface` | `{neutral-50}` | `{neutral-800}` | Cards, panels |
| `color-bg-surface-raised` | `{…}` | `{…}` | Menus, popovers, modals |
| `color-text-primary` | `{neutral-900}` | `{neutral-50}` | Body text, headings |
| `color-text-muted` | `{neutral-600}` | `{neutral-400}` | Secondary text, hints |
| `color-text-on-action` | `{neutral-0}` | `{neutral-0}` | Text on primary buttons |
| `color-border-default` | `{neutral-200}` | `{neutral-700}` | Dividers, input borders |
| `color-border-focus` | `{brand-500}` | `{brand-400}` | Focus rings |
| `color-action-primary` | `{brand-500}` | `{brand-400}` | Primary buttons, links |
| `color-action-primary-hover` | `{brand-600}` | `{brand-300}` | |
| `color-status-success` | `{green-500}` | `{…}` | Success messages, badges |
| `color-status-warning` | `{amber-500}` | `{…}` | |
| `color-status-danger` | `{red-500}` | `{…}` | Errors, destructive actions |
| `color-status-info` | `{blue-500}` | `{…}` | |

#### Contrast checks

> Every text/background pair used in the product. AA: 4.5:1 for normal text, 3:1 for large text (≥ 24px, or ≥ 18.66px bold) and UI elements.

| Foreground | Background | Ratio | Passes |
| ---------- | ---------- | ----- | ------ |
| `color-text-primary` | `color-bg-canvas` | {15.2:1} | AA ✅ |
| `color-text-muted` | `color-bg-surface` | {…} | {…} |
| `color-text-on-action` | `color-action-primary` | {…} | {…} |

#### Color rules

- Color is never the only signal: pair status colors with an icon or text.
- {e.g. Brand color is reserved for primary actions and the current selection.}

### 4.2 Typography

| Role | Font family | License | Fallback stack |
| ---- | ----------- | ------- | -------------- |
| Headings | {e.g. Inter} | {SIL OFL} | {system-ui, sans-serif} |
| Body | {…} | {…} | {…} |
| Monospace | {…} | {…} | {ui-monospace, monospace} |

#### Type scale

| Token | Size / line height | Weight | Usage |
| ----- | ------------------ | ------ | ----- |
| `font-display` | {40 / 48} | {700} | Hero titles, rare |
| `font-heading-1` | {32 / 40} | {700} | Page titles |
| `font-heading-2` | {24 / 32} | {600} | Section titles |
| `font-heading-3` | {20 / 28} | {600} | Card titles |
| `font-body-lg` | {18 / 28} | {400} | Lead paragraphs |
| `font-body` | {16 / 24} | {400} | Default text |
| `font-body-sm` | {14 / 20} | {400} | Secondary text, tables |
| `font-caption` | {12 / 16} | {500} | Labels, metadata |

#### Typography rules

- Line length: {45–75} characters for body text.
- {e.g. Sentence case for all UI text, no ALL CAPS except badges.}
- Numbers in tables use tabular figures.

### 4.3 Spacing and layout

**Base unit:** {4px}

| Token | Value | Typical usage |
| ----- | ----- | ------------- |
| `space-1` | {4px} | Icon-to-text gap |
| `space-2` | {8px} | Inside compact components |
| `space-3` | {12px} | |
| `space-4` | {16px} | Default component padding |
| `space-6` | {24px} | Between related groups |
| `space-8` | {32px} | Between sections |
| `space-12` | {48px} | Page-level separation |

#### Breakpoints and grid

| Name | Min width | Columns | Gutter | Margin |
| ---- | --------- | ------- | ------ | ------ |
| `sm` | {0} | {4} | {16px} | {16px} |
| `md` | {768px} | {8} | {24px} | {24px} |
| `lg` | {1024px} | {12} | {24px} | {32px} |
| `xl` | {1440px} | {12} | {32px} | {auto, max content {1280px}} |

### 4.4 Shape and elevation

| Token | Value | Usage |
| ----- | ----- | ----- |
| `radius-sm` | {4px} | Badges, small inputs |
| `radius-md` | {8px} | Buttons, inputs, cards |
| `radius-lg` | {16px} | Modals, large panels |
| `radius-full` | {9999px} | Pills, avatars |
| `shadow-sm` | `{0 1px 2px rgba(0,0,0,.06)}` | Cards |
| `shadow-md` | `{…}` | Dropdowns, popovers |
| `shadow-lg` | `{…}` | Modals |

### 4.5 Motion

| Token | Value | Usage |
| ----- | ----- | ----- |
| `duration-fast` | {120ms} | Hover, small state changes |
| `duration-base` | {200ms} | Dropdowns, toggles |
| `duration-slow` | {320ms} | Modals, page transitions |
| `easing-standard` | `{cubic-bezier(.2,0,0,1)}` | Most transitions |
| `easing-exit` | `{cubic-bezier(.3,0,1,1)}` | Elements leaving |

**Rules:** motion explains a change, never decorates. With `prefers-reduced-motion`, replace movement with fades or no animation.

### 4.6 Z-index layers

| Token | Value | Usage |
| ----- | ----- | ----- |
| `z-dropdown` | {100} | |
| `z-sticky` | {200} | |
| `z-modal` | {300} | |
| `z-toast` | {400} | |
| `z-tooltip` | {500} | |

## 5. Iconography and imagery

| Item | Decision |
| ---- | -------- |
| Icon set | {e.g. Lucide, MIT license} |
| Sizes | {16 / 20 / 24px} |
| Stroke / style | {1.5px outline, rounded joins} |
| Illustrations | {Style, or "none"} |
| Photography | {Style, crop rules, or "none"} |

**Rules:** icon-only buttons always have an accessible label and a tooltip. {…}

## 6. Content and voice

| Item | Decision |
| ---- | -------- |
| Tone | {e.g. friendly, plain, never cute in errors} |
| Capitalization | {Sentence case} |
| Dates / times | {e.g. "Oct 27, 2026", relative under 7 days} |
| Numbers / currency | {Locale-aware, e.g. "R$ 1.234,56" for pt-BR} |

**Writing rules:**
- Buttons say what happens: "Save changes", not "OK".
- Error messages say what went wrong and how to fix it.
- {…}

## 7. Patterns

> How recurring situations are handled across the product. Link to the components used.

### 7.1 Navigation
{Primary navigation model (sidebar, top bar, tab bar on mobile), how the current location is shown, back behavior.}

### 7.2 Forms and validation
- Labels always visible above the field, never placeholder-only.
- Validate on blur, re-validate on change after the first error; validate everything on submit.
- {Required vs optional marking convention.}

### 7.3 Empty states
{What a first-time user sees: explanation + one clear primary action. What a "no results" state shows.}

### 7.4 Loading states
{Skeletons for content areas, spinners only for actions under {2s}, progress for longer tasks.}

### 7.5 Error states
{Inline errors for fields, banner for page-level errors, full-page state for unrecoverable errors. Always offer a retry or a way out.}

### 7.6 Feedback and notifications
{When to use toasts vs inline messages vs banners. Toast duration. Never put critical info only in a toast.}

### 7.7 Destructive actions
{Confirmation dialog for irreversible actions, naming the thing being deleted; undo for reversible ones.}

### 7.8 Data display
{Tables vs lists vs cards, pagination vs infinite scroll, sorting and filtering placement, truncation of long text.}

## 8. Accessibility

- Target: **{WCAG 2.2 AA}**.
- All interactive elements reachable and usable by keyboard, in a logical order.
- Visible focus ring on every focusable element: `{2px color-border-focus, 2px offset}`.
- Minimum touch target: {24×24px (AA), 44×44px preferred on touch devices}.
- Every image has alt text or is marked decorative; every form field has a label.
- Text can be zoomed to 200% without loss of content.
- {Product-specific needs.}

## 9. Themes

| Theme | Status | Notes |
| ----- | ------ | ----- |
| Light | {Designed} | Default |
| Dark | {Tokens only / Designed / Out of scope} | {…} |

## 10. Open questions

| # | Question | Raised by | Status |
| - | -------- | --------- | ------ |
| Q1 | {…} | {Design Lead} | {Open / Answered: …} |

## 11. Changelog

| Version | Date | Change |
| ------- | ---- | ------ |
| {0.1.0} | {YYYY-MM-DD} | Initial version |