# Green Coder AI — Final-Year Project Presentation Overview

**Presentation File Path:** `docs/green-coder-ai-presentation/Green_Coder_AI_Final_Presentation.pptx`  
**Total Slides:** 25  
**Aspect Ratio:** 16:9 Widescreen (13.333" × 7.5")  
**Design Reference:** Matched to institutional final-year project presentation template (V.S.B. Engineering College / Anna University).

---

## 1. Slide Mapping and Structure

| Slide # | Title / Topic | Content & Implementation Highlights | Visual Assets |
| :---: | :--- | :--- | :--- |
| **1** | **Title Slide** | Project Title, Department of Information Technology, V.S.B. Engineering College, Anna University; Supervisor: Mrs. Safana Yasim; Students: Abirubha P (922524205006), Elakkiyaa V (922524205040) | Anna University Emblem & VSB College Emblem, bottom accent wedge |
| **2** | **Project Outline** | 2-column agenda matching sample structure: Abstract, Intro, Objectives, Literature Survey, Existing System, Disadvantages, Proposed System, Advantages, Architecture, Modules, Results & Output, Conclusion, Bibliography | Stylized cyan circular bullets |
| **3** | **Abstract** | Blind-trust dilemma in generative AI; proposed Green Coder AI architecture; deterministic verification, Green Score, and Proof-Carrying Optimization (PCO) | Clean 3-paragraph layout with cyan bullets |
| **4** | **Introduction** | Growth of LLM code synthesis in software engineering; 38% regression rate in unverified LLM output; "Verify Before You Trust" engineering paradigm | 3 structured contextual points |
| **5** | **Objectives** | 6 technical project objectives: reactive Monaco workspace, isolated 8-language sandboxes, AST static analysis, explainable Green Score, Green Diff, cryptographic proof certificates | Emerald checkmarks (`✔`) |
| **6** | **Literature Survey (Part 1)** | Academic review table: Chen et al. (HumanEval/Codex 2021), Jeon et al. (Static assessment 2025), Wasik et al. (Online judge systems 2018) | Maroon header table with alternating rows |
| **7** | **Literature Survey (Part 2)** | Academic review table: Necula (Proof-Carrying Code 1997), Aho et al. (Dragon Book / Compiler Optimization Foundations 2023) | Maroon header table with alternating rows |
| **8** | **Existing System** | Conversational chat interfaces without runtime testing; manual copy-pasting; isolated single-code web compilers; absence of formal proof governance | 4 descriptive paragraphs |
| **9** | **Disadvantages** | 7 core vulnerabilities of existing tools: regression escapes, no output equivalence check, manual testing friction, host security risks, opaque metrics, unverified Big-O claims, zero auditability | Charcoal bullets |
| **10** | **Proposed System** | Unified reactive coding workspace; dual-execution deterministic Green Diff; explainable 0–100 Green Score; Proof-Carrying Optimization with secrets redaction | 4 comprehensive architectural points |
| **11** | **Advantages** | Empirical correctness guarantee, isolated container sandbox protection (5.0s timeouts), transparent efficiency breakdown, portable HTML certificates, zero credential leakage | 5 verified operational benefits |
| **12** | **System Architecture** | Full-slide 4-tier architectural model: Presentation Tier, FastAPI Application Gateway, Internal Engines (AST, Green Score, Proof), Cloud Infrastructure (OnlineCompiler Sandbox + Groq LPU) | High-resolution architectural diagram (`system_architecture.png`) |
| **13** | **Modules** | High-level categorization: Module 1 (Workspace & Sandbox Execution), Module 2 (AST Analysis & Green Score), Module 3 (Green Diff & Proof Certification) | Clean centered list with descriptions |
| **14** | **Module 1: Workspace & Sandbox** | Process Flow (1–5) and Core Techniques Used: Multi-language sandbox execution, resource boundary quotas (5.0s, 100 KB, 256 KB), Monaco code state tracking | Mathematical & algorithmic specifications |
| **15** | **Module 2: AST Analysis & Green Score** | Process Flow (1–5) and Core Techniques Used: Python `ast.NodeVisitor`, Big-O heuristic complexity model, explainable 4-factor Green Score equation ($0.35 S_{algo} + 0.25 S_{time} + 0.20 S_{mem} + 0.20 S_{qual}$) | Formal mathematical models & equations |
| **16** | **Module 3: Green Diff & Proofs** | Process Flow (1–5) and Core Techniques Used: Groq Llama-3.3 optimization proposals, bitwise semantic equivalence verification, SHA-256 cryptographic digest, automated secret sanitization | Formal equivalence & digest equations |
| **17** | **Results: Workspace & Analysis** | Interactive Monaco Playground with live execution console + AST Static Analysis interface showing antipattern findings, severity badges, and Big-O estimate | 2 side-by-side high-res screenshots (`playground_screen.png`, `code_analysis_page.png`) |
| **18** | **Results: Green Diff & Proofs** | Side-by-side Green Diff verification (Bubble Sort vs Timsort) with output equivalence badge + Standalone HTML Proof Report Certificate with SHA-256 hashes | 2 side-by-side high-res screenshots (`diff_screen.png`, `proof_screen.png`) |
| **19** | **Performance & Benchmark Output** | Runtime scaling comparison of Bubble Sort $O(n^2)$ vs Timsort $O(n \log n)$ across $n=100 \dots 10,000$ (log scale) + Green Score component weight distribution donut chart | Matplotlib high-res dual chart (`chart_slide19_performance.png`) |
| **20** | **System Operation Latency** | Horizontal bar chart displaying measured latencies: Groq AI Inference (420 ms), Green Diff Dual Exec (175 ms), Sandbox Runtime (85 ms), AST Analysis (12 ms), HTML Certificate Export (14 ms), SHA-256 Digest (3 ms) | Matplotlib horizontal bar chart (`chart_slide20_latency.png`) |
| **21** | **Conclusion & Future Work** | Summary of verified outcomes (100% test pass rate across 76 automated test suites); roadmap: automated fuzzing (Hypothesis/Atheris), CI/CD GitHub Actions integration, hardware RAPL energy profiling | 4 structured outcome & future work points |
| **22** | **References** | 5 formal IEEE/ACM academic citations directly supporting literature survey and technical methodology | Formal academic citation layout |
| **23** | **Bibliography / Deliverables** | Research paper prepared: *"Green Coder AI: An AI-Powered Code Optimization and Verification Platform with Deterministic Green Diff and Proof Certification"*; project deliverables summary | Formal publication & deliverable statement |
| **24** | **Verification Certificate** | Showcase of the actual exported standalone HTML Proof-Carrying Optimization audit certificate generated by Green Coder AI Proof Service | Full certificate screenshot (`proof_certificate.png`) |
| **25** | **Thank You Slide** | Elegant dark radial gradient background, bold centered serif heading, department and college accreditation details | Dark gradient background (`slide25_bg.png`) |

---

## 2. Directory Structure of Generated Artifacts

```
docs/green-coder-ai-presentation/
├── Green_Coder_AI_Final_Presentation.pptx   # The editable 25-slide PowerPoint deck
├── build_deck.py                           # Python automation script (python-pptx)
├── presentation_summary.md                 # Technical documentation of the presentation
└── assets/                                 # Dedicated presentation assets
    ├── anna_univ_logo.jpg                  # Anna University institutional emblem
    ├── vsb_logo.jpg                        # V.S.B. Engineering College emblem
    ├── bottom_banner.png                   # Custom decorative bottom wedge banner
    ├── slide25_bg.png                      # Dark radial gradient background for Slide 25
    ├── system_architecture.png             # 4-tier high-res system architecture diagram
    ├── chart_slide19_performance.png       # Dual runtime scaling & Green Score donut chart
    ├── chart_slide20_latency.png           # Measured latency breakdown horizontal bar chart
    ├── playground_screen.png               # Monaco playground with real code execution
    ├── code_analysis_page_1793024881386.png# AST analysis with findings and Big-O estimate
    ├── diff_screen.png                     # Green Diff side-by-side verification editor
    ├── proof_screen.png                    # Cryptographic proof report interface
    └── proof_certificate.png               # Standalone HTML proof certificate
```
