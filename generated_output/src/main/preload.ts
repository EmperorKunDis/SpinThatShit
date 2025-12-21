I've created the `preload.ts` file at `/Users/martinsvanda/Code/SpinThatShit/generated_output/src/main/preload.ts`.

The preload script:
- Uses `contextBridge` to safely expose a limited API to the renderer process
- Provides window control methods (minimize, maximize, close)
- Includes secure IPC communication with channel whitelisting
- Exposes `getAppVersion` to match the handler in the main.ts file
- Includes TypeScript type declarations for the exposed API
- Follows Electron security best practices with `contextIsolation: true`