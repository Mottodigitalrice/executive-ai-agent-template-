---
name: frontend-design
description: "Frontend design principles for building visually distinctive, high-quality web interfaces. Use when building any frontend — HTML, CSS, React, landing pages, or web applications. Prevents generic 'AI-slop' design by enforcing intentional typography, color, motion, and layout choices."
user-invocable: false
---

# Frontend Design Principles

Apply these principles whenever generating frontend code. Generic is the enemy.

## Core Philosophy

Bold maximalism and refined minimalism both work — the key is **intentionality, not intensity**. Every design choice must be deliberate. Default output (Inter font, purple gradient, centered cards) is never acceptable.

---

## 1. Typography

**Never use generic fonts.** Ban Inter, Roboto, Arial, system-ui as primary choices.

- Pair a **distinctive display font** with a **refined body font**
- Create dramatic size contrast between headings and body (minimum 2:1 ratio)
- Use `clamp()` for fluid type scaling: `font-size: clamp(min, preferred, max)`
- Heading letter-spacing: 0.02-0.05em for gravitas
- Body line-height: 1.7-2.0 (higher for CJK text)

**Font pairing examples:**
- Editorial: Fraunces (display) + Source Serif Pro (body)
- Modern: Instrument Serif (display) + IBM Plex Sans (body)
- Japanese: Shippori Mincho (display) + Noto Sans JP (body)

## 2. Color & Theme

- Define colors as **CSS custom properties** on `:root`
- Use a **dominant + accent** system (not evenly distributed)
- Dark themes: use warm dark (#1a1a1a, #0a0908) not pure black (#000)
- Draw inspiration from the content domain, not tech aesthetics
- Test contrast ratios: 4.5:1 minimum for body text, 3:1 for large text

## 3. Motion & Animation

- **CSS-only for HTML pages** (no JS animation libraries for static sites)
- Prefer `transform` and `opacity` only (GPU-accelerated properties)
- Use CSS scroll-driven animations (`animation-timeline: view()`) over IntersectionObserver
- High-impact moments only: page load reveals, section entrances
- Duration: 150ms for micro-interactions, 500-700ms for reveals
- Always include `@supports not` fallback showing content without animation

## 4. Layout

- **Mobile-first** — design for 393px width, enhance for desktop
- Use CSS Grid and Flexbox, not float or absolute positioning for layout
- Section padding: `clamp(4rem, 10vw, 8rem)` — generous breathing room
- Full-bleed elements: zero padding, zero max-width containers on photos
- 8px spacing increment system for consistency

## 5. Backgrounds & Depth

- Layer gradients and subtle textures for depth
- Never default to flat solid white (#fff) — use warm off-whites (#faf7f2, #f5f0e8)
- Noise textures via CSS: `background-image: url("data:image/svg+xml,...")`
- Gradient overlays on images: transparent → 60-70% dark (not flat dark)

## Anti-Patterns (Never Do)

- Purple/blue gradients (AI-slop signature)
- Cards with border + shadow + border-radius around photos
- Centered hero text on a short banner
- 14-15px body text (too small for editorial)
- Inconsistent border-radius mixing
- More than 3 font weights on a page
- Emojis as design elements
- Stock placeholder rectangles
