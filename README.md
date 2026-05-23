# 🪐 DG Planet — Gift a World

[![License: MIT](https://img.shields.io/badge/License-MIT-gold.svg)](https://opensource.org/licenses/MIT)
[![Stack: HTML5 / Canvas / Web Audio / Vanilla JS](https://img.shields.io/badge/Stack-HTML5%20%7C%20Canvas%20%7C%20Web%20Audio%20%7C%20Vanilla%20JS-blueviolet.svg)](#technology-stack)
[![Zero Backend: 100% Client-Side Compression](https://img.shields.io/badge/Backend-None%20%28Serverless%20LZ--String%29-success.svg)](#zero-database-lossless-state-compression)

**DG Planet — Gift a World** is a premium, highly interactive, client-side digital diorama builder and gift-giving web application. Built entirely with Vanilla ES6 JavaScript, HTML5 Canvas, and the low-level Web Audio API, it allows users to craft intricate, personalized miniature worlds inside a dynamically animated pseudo-3D snow globe. 

Users can decorate their globe, embed hidden secrets within placed objects, write heartfelt letters customized by emotional mood themes, and share their creations instantly. **Because it utilizes advanced URL-based state compression, it operates with absolutely zero database backend dependencies, making deployments 100% free, private, and indefinitely persistent.**

---

## 🚀 Live Demo & Showcase
* **Build Your Own Planet:** [Create a Planet](https://rajuyuvaraj.github.io/digi-plant/) *(Replace with your actual GitHub Pages URL once hosted!)*
* **Example Received Planet:** [Open Gift Globe](https://rajuyuvaraj.github.io/digi-plant/#CoYwNgpiFcIIwE4EMAuBDANghsYAbALpADICmAFgM5hQC8wA7gC4CuAngLpgqYB0YAZhB4QoAazC4kAQgAMASjD4ADgBsApgDsAfKABMwgHwAhAIIB1AAwB6R4gCMAFkcA2RwEMAggDUADAIYA7ABMABwAHAAdAExHHIgAzJxo5IiI8IggYmIo-IwsAHTCAHYQpGAADKwwyGAADGDAAEziYADMyGgAFADMoGCIAJyIIADMyJyo5IgAnHygAPwcHACC8KgAFABM8MgAdhAAdHDMABxsEADMsACMCGCIIABMIkgg-GCIIACMAFyIALwcEADMwFywAGwAbFAAvLAAzGDcsACcsADMaFwwAGxQALxwaFywAKywAMxoXLAAfLAAnHCQcGDcsAC8sADMYFyIAIz-QRDkSAAcYGCc8KgAdhAAjGBcMCBsYAB8UACscGCccGAADKwwyGCccBxsEADMsEgIAGywMPhIAGwAHLAAfLDIMAAcoDD4SAAcrDDMYDywAHywyGBccGDccADMYNywALywwFBwYGAcrDAoMBwsMGhQA) *(Try shaking the globe by clicking it or pressing the Spacebar!)*

---

## 🔖 Professional Resume Highlights
For hiring managers, engineering leads, and recruiters, this project is a practical demonstration of advanced frontend engineering principles:
* **High-Performance Procedural Graphics:** Renders 260+ star and snow particles, interactive physics, dynamic object layers, and custom lighting filters entirely on native `<canvas>` frame updates at a lock-step **60 FPS** without bulky libraries like Three.js.
* **Low-Level Web Audio Synthesis:** Implements a custom mathematical sound design architecture using native Web Audio API wave oscillators, dynamic gain envelopes, and mathematical audio decay. It bypasses massive audio asset files completely.
* **Database-free URL Compression:** Leverages `LZ-String` LZW compression algorithms to encode complex multi-object JSON payloads (positions, angles, customized scales, titles, personal notes, messages, emotional states) directly into URL hash variables. This guarantees **100% free server hosting**, zero network latency, and complete user privacy.
* **Aria-First Accessibility & Focus Traps:** Designed around modern accessibility guidelines, featuring full focus traps for editor overlays, responsive tab index hierarchies, screen-reader status announcer live-regions (`aria-live`), and descriptive state descriptions.

---

## 🎨 Application Architecture & User Flow

```mermaid
graph TD
    A[Screen 1: Hero Landing] -->|Begin Creating| B[Screen 2: Interactive Diorama Builder]
    B -->|Click Category / Select Element| C[Select Decorative Object]
    C -->|Click Canvas Dome| D[Place Object in Globe]
    D -->|Click Placed Object| E[Editor Panel: Adjust Scale / Rotation / Add Secret Notes]
    D -->|Spacebar / Mobile Shake| F[Trigger Physics Simulator: Turbulent Snow & Chime Sound]
    B -->|Draft Message| G[Screen 3: Letter & Mood Composer]
    G -->|Set Warm / Playful / Poetic Moods| H[Style Injector Engine]
    H -->|Review Card| I[Screen 4: Live Gift Preview & LZ-String Encoder]
    I -->|Copy Link| J[Generated Compression URL Hash]
    J -->|Instant Delivery| K[Received View: Interactive Shake, Custom Messages, Emotional Reactions]
```

---

## 🛠️ Detailed Engineering Breakdown

### 1. Pseudo-3D Depth Projection & Graphics Rendering
To achieve depth representation on a flat 2D HTML5 canvas, the application utilizes a custom mathematical projection sorting mechanism. Objects placed on the screen are saved with coordinates relative to the circular globe radius:

* **Relative Coordinate System:** Placed items are mapped using high-precision percentage boundaries (`px` and `py` ratios from `0.0` to `1.0`), ensuring perfect visual scale independence across mobile and desktop viewport sizes.
* **The Painter's Algorithm (Y-Depth Sorting):** Placed elements are constantly sorted in a rendering array based on their Y-depth coordinates prior to drawing:
  $$\text{depthY} = cy + (py - 0.5) \times (r \times 2)$$
  Objects with higher Y values (positioned closer to the front of the diorama) are painted *after* objects with lower Y values, producing a flawless 3D overlap perspective.
* **Dynamic Pop Scaling:** Newly placed items trigger an exponential easing pop-in animation using a sinusoidal decay equation:
  $$S(t) = 1 + \sin(t \times \pi) \times 0.38 \times (1 - t) \quad \text{where } t \in [0, 1]$$
  This results in a satisfying, smooth organic bounce when dropping elements.

### 2. Interactive Physics, Shaking & Starfields
The application runs a lock-step animation render loop that handles multiple physics simulations simultaneously:
* **Natural Wind Wobble & Sway:** Trees, flowers, and floating magic elements perform gentle background swaying using sinusoidal time phases offset procedurally on placement:
  $$\text{SwayOffset} = \sin(\text{globalTime} \times 0.8 + \text{swayPhase}) \times 1.5$$
* **Gravitational Snowflake Particle Dynamics:** Tracks a structural array of 120 snow particles inside the glass dome boundary. In standard states, particles fall with slow downward velocity combined with smooth horizontal sine-wave drift.
* **Jolt-triggered Kinetic Turbulence (Shake Physics):** When a user triggers a shake (via Spacebar, clicking the glass, or actual physical mobile accelerometer acceleration matching $\sqrt{x^2 + y^2 + z^2} > 15 \text{ m/s}^2$), standard falling velocity is overridden:
  - Particle velocity vectors are instantly scattered into randomized explosive outward directions: $v_x, v_y \in [-2.0, 2.0]$.
  - An asynchronous canvas jolt animation triggers, shaking the DOM nodes.
  - As time decays, turbulence falls back to standard gravitational drifts.

### 3. Procedural Audio Synthesis (Web Audio API)
To keep the application ultra-lightweight and dependency-free, the entire audio landscape is synthesized mathematically in real-time on the client's soundcard:
* **The Physics Chime:** Built utilizing an `OscillatorNode` combined with a `GainNode`. Shakes and placements trigger an instantaneous $880\text{Hz}$ triangle wave tone, sweeping exponentially down to $440\text{Hz}$ over $300\text{ms}$ while the volume gain fades smoothly to $0.001$.
* **Reverberating Music Box (Convolution Filter):** The Received View plays a beautiful music box arpeggio ($C_5 \rightarrow E_5 \rightarrow G_5 \rightarrow B_5$). To create a rich, dreamy space, the code procedurally synthesizes a **stereo impulse response buffer** containing 2.0 seconds of decaying white noise:
  $$\text{Impulse}(i) = (\text{rand} \times 2 - 1) \times \left(1 - \frac{i}{\text{length}}\right)^5$$
  This buffer is routed into a `ConvolverNode`, transforming simple, dry oscillator sweeps into high-end reverberating strings.

### 4. Zero-Database Lossless State Compression
Traditional digital greeting card builders require active databases to store user data and REST APIs to fetch them. **DG Planet** bypasses backend storage entirely:
* **Payload Structure:** On generation, the entire globe structure is compiled into a lightweight JSON payload:
  ```json
  {
    "v": 3,
    "elements": [{"id":"x9j3", "type":"flowers", "emoji":"🌸", "px":0.52, "py":0.74, "scale":1.2, "rotation":45, "note":"Secret text"}],
    "message": {"to":"Alex", "body":"With love!", "mood":"warm"}
  }
  ```
* **Lossless LZ-String Packing:** The payload is compressed using LZW-based string algorithms into a URL-safe Base64 variant:
  `LZString.compressToEncodedURIComponent(JSON.stringify(payload))`
* **State Recovery:** When the sharing URL is opened, the client identifies the hash component, decompresses it instantly, and updates the local state.
* **Benefits:** 100% private (data never leaves the user's browser during generation or opening), infinite longevity (the URL remains valid forever, with zero database hosting fees or risk of data wipe).

---

## 🛠️ Technology Stack
* **Markup:** Semantic HTML5, SVG (for dynamic visual filters like CSS displacement frost texturing).
* **Styles:** Custom modern Vanilla CSS utilizing cohesive HSL custom color tokens, smooth gradients, premium typography (*Cormorant Garamond* & *Jost*), glassmorphic control overlays, and adaptive media-query styling grids.
* **Logic:** Vanilla ECMAScript 6 JavaScript.
* **Libraries:** `LZ-String` (minified lightweight LZW encoder/decoder script).

---

## 📂 Project Structure
```
├── index.html         # Main application entrypoint (Diorama builder, messages & preview panels)
├── dg-planet-v3.html  # Backup development build of the primary diorama engine
├── patch.py           # Developer automation script to apply code patches and responsive fixes
├── .gitignore         # Ignores IDE and OS temporary generation artifacts
└── README.md          # Comprehensive, engineering-centric documentation (this file)
```

---

## 💻 Local Installation & Setup

Because **DG Planet** is designed without server-side dependencies, launching it locally is incredibly simple:

1. **Clone the Repository:**
   ```bash
   git clone https://github.com/rajuyuvaraj/digi-plant.git
   cd digi-plant
   ```

2. **Open Natively in Browser:**
   Simply double-click the `index.html` file in any modern browser (Chrome, Safari, Firefox, Edge).

3. **Run via Local Development Server (Recommended for audio features):**
   To avoid potential local browser security constraints regarding Web Audio and local execution, run a simple lightweight server:
   * **Node.js (npx):**
     ```bash
     npx serve .
     ```
   * **Python 3:**
     ```bash
     python -m http.server 8000
     ```
   Then open `http://localhost:8000` or `http://localhost:3000` in your web browser.

---

## 📜 License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

*Built with passion, math, and code. Gift a beautiful world to the ones you love.* ✦
