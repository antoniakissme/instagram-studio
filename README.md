# Studio Seven — private Instagram studio

A static browser application with seven local AI specialists, an interactive Three.js office and persistent draft queue. No Instagram login, no publishing, no outbound messages.

## Run

Extract the ZIP. In the extracted `instagram-studio` directory run `python3 -m http.server 8080` and open http://localhost:8080 in a modern desktop browser. For a phone, deploy the directory to an HTTPS static host; an insecure LAN IP will not support all required APIs. Do not open index.html with file://. No npm install is needed. First-time use needs internet for pinned Three.js and wllama CDN assets and the official Qwen Q4_K_M model (~491 MB); weights are cached through wllama (subject to storage quota/eviction). Inference happens on-device; do not use this as a fully offline app without hosting dependencies locally. Performance and model quality vary; use desktop Chrome first, particularly for initial loading. Profiles and supplied evidence are stored locally as plaintext IndexedDB records. Export JSON before clearing browser storage. Keep one browser profile and the same origin for shared tabs. Never paste secrets.

## Usage

Click an idle robot/name/desk or team card to assign a brief. Research/analytics require supplied posts or metrics. A busy robot opens its running or queued draft. New workflow collects separate Mira, Jules and Nova briefs. Earlier completed outputs in that workflow are injected at execution time; failed earlier steps mark subsequent jobs failed with phase `blocked`. Open a saved draft to see the exact evidence. Sound defaults off and begins only after a click. Room tone fades on hiding/muting; taps are triggered by streamed text. Use zoom/reset/fullscreen controls. No action sends content to Instagram.

## Tests

- `node test_logic.mjs` runs pure evidence/provenance and dependency checks. `logic-results.txt` records this run. The sample plan in that test is a fixture, not a Qwen generation.
- `?test=1` explicitly enables deterministic fixture worker and separate IndexedDB/lock namespace. The real engine is the default. In the diagnostics panel open a second tab, submit one brief, and confirm one record, one attempt, one done output (same shared database). Close the queue owner during loading or writing; the standby tab should take ownership, restart the same job ID and finish on attempt 2.
- Run Handoff test with production URL for a live Qwen test: randomly generated title appears only in Mira's brief; Jules has a different brief, both have empty profiles. The diagnostic prints actual saved plan/caption and exact Jules evidence. It reports false if Qwen does not obey the title instruction; it never injects the expected answer into Jules' brief.
- `python test_browser.py` is an automated Chromium two-tab fixture test, with Playwright route fulfillment to avoid network dependencies. It checks one saved record, handoff, dependency blocking and owner recovery. The supplied test-results.txt shows that the container browser's administrator policy prevented navigation; these checks were NOT executed successfully. Install Playwright and Chromium on your own machine, and adjust executable_path if needed.
- For visual acceptance, on the production URL click reset and confirm all seven desks fit; press + repeatedly and - repeatedly, confirming zoom clamps 2.1 and 0.65. `studio.office.cameraCheck()` checks projection matrices at limits when 3D has loaded. Drag/orbit and fullscreen. In fixture mode run any task and observe loading (green monitor, seated robot, quiet keys), writing (streamed text and taps with sound on), then completion (idle robot, blue monitor, quiet keys). The CDN and actual Three.js render were not available in the build environment, so visual/audio acceptance and real Qwen inference are unverified.

## Implementation

`roles.js` — role-specific required input guidance, instructions and output formats. `queue.js` — IndexedDB, Web Locks, owner recovery, streaming. `evidence.js` — ordered prior-draft selection and dependency guard. `worker.js` — real lazy Qwen/wllama model, cached weights, streaming chat. `test-worker.js` — isolated fixture. `office.js` — camera, room, robot rigs and state binding. `audio.js` — synthesized room tone and stereo taps. `app.js` — forms, history, diagnostics and UI. Research relies on supplied material and may still hallucinate: manually verify all claims, calculations and brand terms.

References: https://github.com/ngxson/wllama and https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF .
