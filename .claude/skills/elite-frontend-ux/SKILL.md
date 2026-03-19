---
name: elite-frontend-ux
description: "Elite frontend UX patterns for premium web experiences — Japanese restaurant websites, mobile-first layouts, full-bleed heroes, photo-heavy designs, editorial typography. Use when building restaurant sites, luxury brand pages, Japanese web design, or any task requiring premium CSS/UX patterns beyond generic templates."
user-invocable: false
---

# Elite Frontend UX — Premium Web Patterns

These patterns produce premium web experiences. Apply when building restaurant websites, luxury brand pages, or any high-end single-page site.

---

## Hero Sections: Environments, Not Banners

The hero must feel like walking through the door. Never a short banner with centered text.

```css
.hero {
  position: relative;
  height: 100svh; /* svh handles iOS Safari address bar */
  width: 100%;
  overflow: hidden;
}

.hero img {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: center 30%;
}

.hero::after {
  content: '';
  position: absolute;
  inset: 0;
  background: linear-gradient(
    to bottom,
    transparent 0%,
    transparent 30%,
    rgba(0, 0, 0, 0.3) 60%,
    rgba(0, 0, 0, 0.75) 100%
  );
}

.hero-content {
  position: absolute;
  bottom: clamp(3rem, 8vw, 5rem);
  left: 0; right: 0;
  z-index: 1;
  color: #fff;
  text-align: center;
  padding: 0 2rem;
}
```

**Rules:**
- Text CENTERED at bottom (not left-aligned)
- Gradient from transparent to 60-70% dark (not flat overlay)
- Use `100svh` not `100vh`
- One tagline maximum below the name

---

## Japanese Typography

JP characters are square and visually heavier than Latin. Different rules apply.

| Element | Mobile | Desktop |
|---------|--------|---------|
| Hero name (JP) | clamp(2.2rem, 6vw, 4.5rem) | 3.5-5rem |
| Hero name (Latin) | 1rem | 1.4rem |
| Section heading | clamp(1.5rem, 4vw, 2.5rem) | 2-2.5rem |
| Body text (JP) | 1rem (16px) minimum, 17px preferred | 16px |
| Caption / price | 0.8125-0.875rem | 0.875rem |
| Line height (body) | 1.9-2.0 | 1.85-1.9 |
| Characters per line | 15-30 | 25-35 |

**Font stacks:**
```css
--font-serif: "Shippori Mincho", "Noto Serif JP", "Yu Mincho", "Hiragino Mincho ProN", serif;
--font-sans: "Noto Sans JP", "Yu Gothic", "Hiragino Sans", sans-serif;
```

**Absolute rules:**
- Never use italics for Japanese text
- Never go below 12px for any element
- Never go below 16px for body text
- Letter-spacing: 0.1-0.15em for JP headings, 0-0.05em for body
- Reduce heading font-size 10-15% vs Latin equivalents

---

## Photo-First Layouts

60-70% of vertical scroll should be imagery. Text supports photos, not the other way around.

### Photo Grid (No Cards)
```css
.photo-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 2px; /* Tight = magazine feel. Never 8px+ */
}

.photo-grid img {
  width: 100%;
  aspect-ratio: 4/3;
  object-fit: cover;
  display: block;
}

.photo-grid .caption {
  padding: 0.75rem 0.25rem;
  font-size: 0.875rem;
  /* No background, no border, no card */
}
```

### Atmosphere Strip (Horizontal Scroll Mobile)
```css
.atmosphere-strip {
  display: flex;
  gap: 4px;
  overflow-x: auto;
  scroll-snap-type: x mandatory;
  scrollbar-width: none;
}

.atmosphere-strip img {
  flex: 0 0 85vw;
  scroll-snap-align: start;
  height: 56vw;
  object-fit: cover;
}

@media (min-width: 768px) {
  .atmosphere-strip {
    overflow: visible;
    display: grid;
    grid-template-columns: repeat(3, 1fr);
  }
  .atmosphere-strip img {
    flex: unset;
    height: 300px;
    width: 100%;
  }
}
```

### Full-Bleed Photo Stack
```css
.atmosphere-photo {
  width: 100%;
  aspect-ratio: 16/9;
}

.atmosphere-photo img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  filter: contrast(1.05) saturate(1.1) brightness(0.95);
}
```

---

## Concept Section (Editorial, Not Card)

```css
.concept {
  display: grid;
  grid-template-columns: 1fr;
  gap: 0;
}

@media (min-width: 768px) {
  .concept {
    grid-template-columns: 1fr 1fr;
    min-height: 600px;
  }
}

.concept-text {
  padding: clamp(2rem, 6vw, 5rem);
  display: flex;
  flex-direction: column;
  justify-content: center;
}

.concept-image {
  height: 50vw;
  min-height: 280px;
}

.concept-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}
```

---

## Section Spacing

```css
:root {
  --section-padding: clamp(4rem, 10vw, 8rem);
}

section {
  padding-block: var(--section-padding);
}
```

SaaS uses 40-60px. Premium uses 80-120px. This single change transforms perceived quality.

---

## Scroll Animations (CSS-Only)

```css
@keyframes fade-up {
  from { opacity: 0; transform: translateY(24px); }
  to { opacity: 1; transform: translateY(0); }
}

.reveal {
  animation: fade-up linear both;
  animation-timeline: view();
  animation-range: entry 0% entry 30%;
}

@supports not (animation-timeline: scroll()) {
  .reveal { opacity: 1; transform: none; }
}
```

No JS needed. No IntersectionObserver bugs. No Playwright screenshot issues.

---

## Anti-Patterns (Never Do)

- Cards with borders/shadows around photos
- Centered hero text on a short banner (300-400px)
- Left-aligned dish name + right-aligned price (cafeteria pattern)
- Emojis as design elements or gallery icons
- Placeholder rectangles where photos should be
- Body text at 14-15px (too small for editorial)
- `100vh` instead of `100svh` (iOS Safari bug)
- IntersectionObserver for scroll animations (Playwright bug)
- More than 3 decorative elements per section
- Purple/blue gradients
