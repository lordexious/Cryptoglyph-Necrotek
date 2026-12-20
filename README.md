# Cryptoglyph-Necrotek

Cryptoglyph-Necrotek is a Necron-inspired, browser-based glyph renderer for the “Cryptic Language” script style. It supports PNG export and clean SVG export (no glow/blur filters). Runs locally via `file://` and can be hosted on GitHub Pages.

## Features (v1.1.0 candidate)
- Real-time glyph rendering with shared geometry for Canvas, PNG and SVG
- Resizable preview pane with automatic fit or actual-scale viewing
- Word wrapping into columns (enabled by default); explicit line breaks start new columns
- Repeated spaces and tabs are preserved as inter-word spacing
- Export the entire composition as PNG or SVG, even when the preview is cropped
- Black or transparent export background; clean SVG has **no glow**
- Inline warning for unsupported characters (A–Z, period and comma are currently supported)
- Local-first: no server required

## Architecture and compatibility

All glyph definitions and the bottom-half ambiguity connector are retained from v1.0.0. The layout records line, ellipse and arc primitives, computes their bounds, and passes the same geometry to the Canvas and SVG renderers. Export bounds derive from the composition, not the preview viewport.

The fit option only changes the preview scale when needed. PNG and SVG exports retain the selected scale; PNG includes glow if enabled, SVG does not. The black or transparent option applies to exports, while the preview keeps a black background. Oversized PNGs are rejected with an instruction to reduce scale or export SVG instead.

The script is a case-insensitive transliteration system, not a secure encryption method. Numerals, additional punctuation and decoding are planned separately.

## Tests

Run `node --test tests/geometry.test.cjs` with Node.js. The tests exercise the shared geometry and SVG generation without dependencies. Browser-level testing is still required for clipboard, PNG downloads, resize and mobile layout.

## Credits & Attribution
- Concept reference: **“Cryptic Language – Times Ultra-New Roman”** by **MAGEEK**  
  https://strolen.com/viewing/Cryptic_Language_-_Times_Ultra-New_Roman
- Original Java implementation (archived / non-functional): **Tim Hibal**  
  http://tim.hibal.org/strolen/times_ultra_new_roman/times_ultra_new_roman_java.zip
- Modern browser implementation: **EXIOUS**
- Additional implementation assistance: **ChatGPT (OpenAI)**

## Usage
### Run locally
1. Download `index.html`
2. Open it in a modern browser (Chrome/Edge/Firefox)

### GitHub Pages
1. Repo → **Settings** → **Pages**
2. Source: **Deploy from a branch**
3. Branch: `main` / Folder: `/ (root)`
4. Save, then open the URL GitHub provides

## License
MIT

