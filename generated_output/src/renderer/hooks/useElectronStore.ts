I've created the `useElectronStore.ts` hook file at `src/renderer/hooks/useElectronStore.ts`. The file includes:

**Main Features:**
- `useElectronStore<T>` - Primary hook for reactive key-value storage with:
  - Automatic value synchronization with Electron's persistent store
  - Loading and error states
  - Cross-window change detection via `onDidChange` subscription
  - Fallback to localStorage for web/development environments

- `useElectronStoreBatch` - Utility hook for batch operations:
  - `getMultiple` - Fetch multiple keys at once
  - `setMultiple` - Set multiple key-value pairs atomically
  - `clearAll` - Clear entire store

**Design Choices:**
- TypeScript generics for type-safe storage
- Global type declarations for the `window.electronStore` API
- Graceful degradation to localStorage when not in Electron
- Proper cleanup of subscriptions on unmount
- Error handling with exposed error state