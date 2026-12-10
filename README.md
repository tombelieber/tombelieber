<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./docs/assets/logo-light.svg">
    <img alt="Tom Tang" src="./docs/assets/logo-dark.svg" width="420">
  </picture>
</p>

<h3 align="center">Senior engineer building AI agent control planes, visual dev tools, and low-latency Rust systems.</h3>
<p align="center">Live agent dashboards &middot; visual UI canvases &middot; canonical skills &middot; local-first RAG &middot; systems benchmarks.</p>

<p align="center">
  <a href="https://tomtang3.ai"><img alt="Blog & Newsletter at tomtang3.ai" src="https://img.shields.io/badge/tomtang3.ai-Blog%20%26%20Newsletter-111827?style=for-the-badge&logo=rss&logoColor=D4FF00"></a>
  <a href="https://x.com/Tangwingho"><img alt="Follow @Tangwingho on X" src="https://img.shields.io/badge/X%20%40Tangwingho-000000?style=for-the-badge&logo=x&logoColor=white"></a>
  <a href="https://www.threads.com/@tomtang3.ai"><img alt="Follow @tomtang3.ai on Threads" src="https://img.shields.io/badge/Threads%20%40tomtang3.ai-101010?style=for-the-badge&logo=threads&logoColor=white"></a>
</p>

---

## Flagship Open-Source Projects (2025&ndash;2026)

| Project | What It Does | Stack | Stars |
| --- | --- | --- | --- |
| **[claude-view](https://github.com/tombelieber/claude-view)** | Mission control for Claude Code: live session monitor, token cost, full-text grep search, sub-agent trees, and 85 MCP tools in a ~10 MB binary | `Rust · React · MCP` | [![claude-view stars](https://img.shields.io/github/stars/tombelieber/claude-view?style=flat-square&color=D97757&logo=github&label=)](https://github.com/tombelieber/claude-view/stargazers) |
| **[app-canvas](https://github.com/tombelieber/app-canvas)** | Live visual workspace for AI coding agents &mdash; render every real screen, state, and flow on one canvas and point directly to UI changes | `TypeScript · React Flow` | [![app-canvas stars](https://img.shields.io/github/stars/tombelieber/app-canvas?style=flat-square&color=0F6B75&logo=github&label=)](https://github.com/tombelieber/app-canvas/stargazers) |
| **[ai-code-wrap](https://github.com/tombelieber/ai-code-wrap)** | Brutally honest Spotify Wrapped for your Git, GitHub, and AI coding history &mdash; zero fork padding, 1 command to a 1080&times;1920 104 BPM Roast Reel | `Bun · TypeScript · FFmpeg` | [![ai-code-wrap stars](https://img.shields.io/github/stars/tombelieber/ai-code-wrap?style=flat-square&color=D4FF00&logo=github&logoColor=white&label=)](https://github.com/tombelieber/ai-code-wrap/stargazers) |
| **[tomstack](https://github.com/tombelieber/tomstack)** | Canonical monorepo &amp; public marketplace for 11 reusable Claude Code / Codex skills and standalone agent CLIs | `Node · Claude Plugin · Skills` | [![tomstack stars](https://img.shields.io/github/stars/tombelieber/tomstack?style=flat-square&color=4F46E5&logo=github&label=)](https://github.com/tombelieber/tomstack/stargazers) |
| **[py-rs-quant](https://github.com/tombelieber/py-rs-quant)** | Sub-microsecond Rust limit order book &amp; trading simulator with Python PyO3 API (up to 1.91M ops/s, 9.75&times; faster than pure Python) | `Rust · PyO3 · Python` | [![py-rs-quant stars](https://img.shields.io/github/stars/tombelieber/py-rs-quant?style=flat-square&color=F97316&logo=github&label=)](https://github.com/tombelieber/py-rs-quant/stargazers) |
| **[FreeDocGPT](https://github.com/tombelieber/FreeDocGPT)** | 100% on-device RAG: chat with your docs via Ollama + Rust Tantivy BM25 + LanceDB vector hybrid search &mdash; zero cloud, zero API keys | `Python · Rust · Ollama` | [![FreeDocGPT stars](https://img.shields.io/github/stars/tombelieber/FreeDocGPT?style=flat-square&color=2563EB&logo=github&label=)](https://github.com/tombelieber/FreeDocGPT/stargazers) |
| **[gomoku](https://github.com/tombelieber/gomoku)** | Unbeatable Five-in-a-Row with a Rust + WebAssembly minimax alpha-beta AI engine, React 19 PWA, and 11 languages | `Rust · WASM · React 19` | [![gomoku stars](https://img.shields.io/github/stars/tombelieber/gomoku?style=flat-square&color=D97706&logo=github&label=)](https://github.com/tombelieber/gomoku/stargazers) |

---

## Agent Utilities, Apps &amp; Systems Benchmarks

- **Agent Workflow Utilities:** [chatgpt-share-dump](https://github.com/tombelieber/chatgpt-share-dump) (ChatGPT share links &rarr; replayable local archives) &middot; [pain-point-mining-agent](https://github.com/tombelieber/pain-point-mining-agent) (transcripts &amp; tickets &rarr; ranked pain points &amp; PRD updates)
- **Web Apps &amp; Prototypes:** [savings-goal-calculator](https://github.com/tombelieber/savings-goal-calculator) (local-first offline Cantonese savings &amp; payday planner) &middot; [delta-ai-cup-2026](https://github.com/tombelieber/delta-ai-cup-2026) (source-linked YouTube learning &amp; PPTX export) &middot; [firstpick](https://firstpick.tomtang3.ai)
- **Low-Latency &amp; Systems Benchmarks:** [rust_mmap_sync_latency](https://github.com/tombelieber/rust_mmap_sync_latency) (1-writer / 12-reader `mmap-sync` HDR latency study) &middot; [go-false-sharing-bench](https://github.com/tombelieber/go-false-sharing-bench) (cache-line padding vs. false sharing in Go) &middot; [Proto-DoD-Bench](https://github.com/tombelieber/Proto-DoD-Bench) (Protobuf vs. Data-Oriented Design in browser) &middot; [my-wasm-rs-react-vite](https://github.com/tombelieber/my-wasm-rs-react-vite) (Rust WASM shared memory + AG Grid)

---

## Writing &amp; Newsletter

Build logs with real numbers: AI-agent workflows, Rust build &amp; runtime performance, local inference, and developer tools.

- **Blog:** [tomtang3.ai](https://tomtang3.ai)
- **Monthly Dispatch:** One email/month &mdash; what I shipped, what failed, what's next &rarr; [Subscribe at tomtang3.ai](https://tomtang3.ai)
