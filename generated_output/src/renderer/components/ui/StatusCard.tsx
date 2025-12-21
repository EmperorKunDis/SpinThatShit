I've created the `StatusCard.tsx` component at `src/renderer/components/ui/StatusCard.tsx`. The component includes:

**Features:**
- **StatusCard** - Main card component for displaying status information
- **StatusCardGrid** - Grid container for laying out multiple status cards with staggered animations
- **StatusIndicator** - Animated status dot with pulse effect

**Props (StatusCard):**
- `title` - Card title (required)
- `subtitle` - Optional description text
- `status` - Status type: 'success' | 'warning' | 'error' | 'info' | 'idle'
- `variant` - Card style: 'default' | 'elevated' | 'outlined' | 'minimal'
- `size` - Card size: 'sm' | 'md' | 'lg'
- `value` - Primary value display (e.g., "98%", "42")
- `valueLabel` - Label for the value (e.g., "uptime", "tasks")
- `icon` - Optional icon ReactNode
- `glowOnHover` - Enable neon cyan glow on hover
- `statusPulse` - Enable pulsing animation on status indicator
- `children` - Additional body content
- `footer` - Footer content (actions, links)
- `onClick` - Click handler
- `disabled` - Disable interactions

**Design System Integration:**
- Uses CSS variables from the Dark Neon Neolithic theme
- Framer Motion animations for smooth transitions
- Status-specific colors with glow effects
- Responsive sizing with sm/md/lg options
- Gradient overlay for depth effect