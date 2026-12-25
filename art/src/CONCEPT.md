# Art concept: Change Requests

- **Job:** holds edits to Filament records as change requests; an approver sees each field before and after, then
  approves, rejects or rolls back (once). Nobody approves their own.
- **Concept family:** hand-drawn diagram. A railway: the held edit is a wagon waiting at a red signal ("pending")
  before the points. One line runs on to "approved → saved", one to the "rejected" buffer stop, and a dashed loop
  is the one roll-back. The wagon carries the real demo request from the screenshots: Travel mug, by Erin Editor,
  Price 120 → 95, Stock 40 → 55, with the before values struck through as the plugin's diff does.
- **Design philosophy ("Whiteboard Signalling"):** a diagram someone drew in two minutes to explain the rule to a
  colleague: marker lines that wobble and double back, one highlighter fill, one red lamp. Light is a whiteboard,
  dark is a chalkboard.
- **Icon:** the signal at red standing before the points; the approved line in mint.
- **Type:** Kalam (OFL) for everything on the board, JetBrains Mono (OFL) only for the install line and the maker's
  mark. Font files and licences in `fonts/`.
- **Palette:** whiteboard #F7F9F8 / chalkboard #1E2B24, marker #1C2B24 / chalk #F1F4EE, highlighter mint #8FE3C9,
  marker green #0E7C5A, signal red #E8203A (dark #FF5468), lamp and strokes only. Brown scan 0 on every image.
- **Human touch:** every line is drawn twice with a seeded wobble like a quick marker, the labels sit at small
  angles, the roll-back loop is dashed by hand.
- **Rebuild:** `zsh art/src/render.sh` (set PLAYWRIGHT_CORE to any playwright-core install).
