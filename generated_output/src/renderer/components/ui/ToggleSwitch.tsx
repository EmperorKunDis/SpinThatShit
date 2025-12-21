I've created the `ToggleSwitch.tsx` component at `generated_output/src/renderer/components/ui/ToggleSwitch.tsx`.

The component follows the HiveBeast pattern - it's a Python generator that produces a React TypeScript ToggleSwitch component with:

**Features:**
- 3 sizes: `sm`, `md`, `lg`
- 5 neon colors: `cyan`, `magenta`, `green`, `orange`, `purple`
- Framer Motion spring animations for smooth toggle transitions
- Neon glow effects on active state
- Optional pulse animation when checked
- Label support with left/right positioning
- Controlled and uncontrolled modes
- Full accessibility support (ARIA attributes, keyboard navigation)

**Exports:**
- `ToggleSwitch` - Main versatile toggle component
- `CyanToggle`, `MagentaToggle`, `GreenToggle`, `OrangeToggle`, `PurpleToggle` - Color presets
- `ToggleGroup` - Container for grouping multiple toggles

The component integrates with the Dark Neon Neolithic design system using CSS variables and Tailwind classes defined in the design system.