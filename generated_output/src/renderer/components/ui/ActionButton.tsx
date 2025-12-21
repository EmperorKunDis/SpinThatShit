Created the `ActionButton.tsx` component generator at `generated_output/src/renderer/components/ui/ActionButton.tsx`. 

The Python generator creates a React TypeScript ActionButton component with:

**Features:**
- 6 variants: `primary`, `secondary`, `ghost`, `danger`, `success`, `outline`
- 3 sizes: `sm`, `md`, `lg`
- Icon support (left, right, or icon-only mode)
- Loading state with animated spinner
- Neon glow effects on hover/focus
- Framer Motion animations (scale on hover/tap)
- Full width option
- Disabled state styling

**Exports:**
- `ActionButton` - Main versatile button component
- `IconButton` - Icon-only button variant
- `ButtonGroup` - Container for grouping buttons
- Preset components: `PrimaryButton`, `SecondaryButton`, `GhostButton`, `DangerButton`, `SuccessButton`, `OutlineButton`

The component follows the Dark Neon Neolithic design system with CSS variables for colors and consistent styling across all variants.