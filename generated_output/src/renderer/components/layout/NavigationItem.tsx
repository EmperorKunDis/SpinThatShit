I've created the `NavigationItem.tsx` component at `src/renderer/components/layout/NavigationItem.tsx`. The component includes:

**Features:**
- **NavigationItem** - Individual navigation item with icon, label, and optional badge
- **NavigationSection** - Groups navigation items with optional section title
- **Collapse support** - Smoothly animates labels in/out when sidebar collapses
- **Active state** - Neon cyan accent with glow effect for active items
- **Badge support** - Notification badges that adapt to collapsed/expanded states (moves to top-right corner when collapsed)
- **Accessibility** - Keyboard navigation, ARIA attributes, disabled state support
- **Link support** - Optional href prop wraps content in anchor tag
- **Dark Neon Neolithic theme** - Uses CSS variables consistent with the design system
- **Framer Motion animations** - Smooth transitions for all interactive elements

**Props (NavigationItem):**
- `id` - Unique identifier
- `label` - Display text
- `icon` - Icon ReactNode
- `isActive` - Active state highlighting
- `isCollapsed` - Hide label when sidebar collapsed
- `badge` - Optional notification badge
- `href` - Optional link destination
- `onClick` - Click handler
- `disabled` - Disable interaction
- `tooltip` - Custom tooltip text