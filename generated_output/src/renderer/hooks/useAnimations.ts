I've created the `useAnimations.ts` hook file at `src/renderer/hooks/useAnimations.ts`. The hook provides:

**Features:**
- `prefersReducedMotion` - Respects user's accessibility preferences
- **Transition presets**: instant, fast, normal, slow, spring, springBouncy
- **Variant generators**:
  - `createFadeVariants()` - Fade in/out animations
  - `createSlideVariants()` - Slide from left/right/up/down
  - `createScaleVariants()` - Scale/pop-in effects
  - `createStaggerVariants()` - Container animations for lists
  - `createGlowVariants()` - Neon glow effects
  - `createPulseVariants()` - Breathing/pulse animations

**Component-specific variants:**
- `buttonVariants` - Idle, hover (scale 1.02 + glow), tap states
- `cardVariants` - Entry animation with hover glow
- `sidebarVariants` - Expanded (240px) / collapsed (64px)
- `modalVariants` - Scale + fade entry
- `notificationVariants` - Slide in from right
- `listItemVariants` - Slide in from left (for activity logs)

**Utilities:**
- `getGlowStyle()` - Get neon glow box-shadow
- `getNeonFlicker()` - Cyberpunk flicker effect for errors

All animations respect the "Dark Neon Neolithic" theme with cyan, magenta, and green neon colors, and gracefully degrade when `prefers-reduced-motion` is enabled.