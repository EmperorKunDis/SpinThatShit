I've created the `Header.tsx` component at `src/renderer/components/layout/Header.tsx`. The component includes:

**Features:**
- **Responsive sidebar toggle** - Adjusts position based on sidebar collapsed state
- **Breadcrumb navigation** - Optional breadcrumbs with click handlers
- **Status indicator** - Animated status display (online/offline/processing/error) with pulsing effects
- **Notification button** - With animated notification badge
- **Settings button** - Standard settings access
- **Dark Neon Neolithic theme** - Uses the design system's CSS variables

**Props:**
- `isSidebarCollapsed` - Controls header positioning
- `onToggleSidebar` - Callback for sidebar toggle
- `children` - Custom right-side content (replaces default buttons)
- `title` - Header title (default: "HiveBeast Control Center")
- `breadcrumbs` - Optional breadcrumb navigation items
- `showStatus` - Toggle status indicator visibility
- `status` - Current system status ('online' | 'offline' | 'processing' | 'error')

The component uses Framer Motion for smooth animations and follows the existing patterns from `AppLayout.tsx`.