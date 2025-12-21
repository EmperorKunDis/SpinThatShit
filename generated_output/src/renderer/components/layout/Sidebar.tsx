I've created the `Sidebar.tsx` component at `src/renderer/components/layout/Sidebar.tsx`. The component includes:

**Features:**
- **Collapsible sidebar** - Smooth animation between expanded (240px) and collapsed (64px) states
- **Sectioned navigation** - Support for grouped nav items with optional section titles
- **Active state highlighting** - Neon cyan accent with glow effect for active items
- **Badge support** - Notification badges that adapt to collapsed/expanded states
- **Dark Neon Neolithic theme** - Uses CSS variables for consistent theming
- **Framer Motion animations** - Smooth transitions for all interactive elements

**Props:**
- `isCollapsed` - Controls sidebar width state
- `onCollapsedChange` - Optional callback for toggle button
- `sections` - Customizable navigation sections
- `activeItemId` - Controlled active state
- `onItemClick` - Navigation callback
- `logo` - Custom logo slot
- `footer` - Custom footer slot
- `children` - Full custom content override