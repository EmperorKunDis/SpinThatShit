I've created the `Blackboard.tsx` component at `src/renderer/components/icons/Blackboard.tsx`. The component features:

- **Props**: `size`, `color`, `strokeWidth`, `className`, `animated`, and `aria-label`
- **Design**: A blackboard with frame, content lines (representing shared state), chalk, and eraser
- **Animation**: Optional CSS animations for content writing effect and chalk movement when `animated` prop is enabled
- **TypeScript**: Full type definitions with `forwardRef` support for ref forwarding
- **Accessibility**: Proper `aria-label` and `role="img"` attributes
- **Styling**: Follows the Dark Neon Neolithic aesthetic with 1.5px stroke weight default