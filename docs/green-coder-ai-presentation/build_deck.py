"""
build_deck.py — Generates the complete 25-slide Final-Year Project Presentation
for Green Coder AI based on the exact structure, visual style, and sequence of the sample PPT.
"""

import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

OUTPUT_DIR = os.path.abspath('docs/green-coder-ai-presentation')
ASSETS_DIR = os.path.join(OUTPUT_DIR, 'assets')
PPTX_PATH = os.path.join(OUTPUT_DIR, 'Green_Coder_AI_Final_Presentation.pptx')

# Brand & Theme Colors
NAVY = RGBColor(15, 23, 42)         # #0F172A (Primary Headings)
CHARCOAL = RGBColor(30, 41, 59)     # #1E293B (Body Text)
SLATE = RGBColor(100, 116, 139)     # #64748B (Muted / Subtitles)
CYAN = RGBColor(2, 132, 199)        # #0284C7 (Bullet points & accents)
EMERALD = RGBColor(5, 150, 105)     # #059669 (Checkmarks & Green accents)
WINE = RGBColor(92, 36, 52)         # #5C2434 (Table Header)
WHITE = RGBColor(255, 255, 255)
LIGHT_BG = RGBColor(248, 250, 252)  # #F8FAFC (Table alternating row)
BORDER_COL = RGBColor(226, 232, 240)# #E2E8F0

BANNER_IMG = os.path.join(ASSETS_DIR, 'bottom_banner.png')
SLIDE25_BG = os.path.join(ASSETS_DIR, 'slide25_bg.png')
ANNA_LOGO = os.path.join(ASSETS_DIR, 'anna_univ_logo.jpg')
VSB_LOGO = os.path.join(ASSETS_DIR, 'vsb_logo.jpg')

def create_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    def add_base_decorations(slide, slide_num):
        # Bottom decorative banner
        if os.path.exists(BANNER_IMG):
            slide.shapes.add_picture(BANNER_IMG, Inches(0), Inches(7.5 - 1.6), Inches(13.333), Inches(1.6))
        # Slide number
        if slide_num > 1:
            tx_box = slide.shapes.add_textbox(Inches(12.3), Inches(6.85), Inches(0.8), Inches(0.4))
            tf = tx_box.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            p.text = str(slide_num)
            p.font.name = 'Calibri'
            p.font.size = Pt(13)
            p.font.color.rgb = SLATE
            p.alignment = PP_ALIGN.RIGHT

    def add_header(slide, title_text, subtitle_text=None):
        tx_box = slide.shapes.add_textbox(Inches(0.9), Inches(0.55), Inches(11.5), Inches(0.85))
        tf = tx_box.text_frame
        tf.word_wrap = True
        tf.margin_top = tf.margin_bottom = tf.margin_left = tf.margin_right = 0
        p = tf.paragraphs[0]
        p.text = title_text
        p.font.name = 'Georgia'
        p.font.size = Pt(28)
        p.font.bold = True
        p.font.color.rgb = NAVY

        if subtitle_text:
            p2 = tf.add_paragraph()
            p2.text = subtitle_text
            p2.font.name = 'Calibri'
            p2.font.size = Pt(14)
            p2.font.bold = True
            p2.font.color.rgb = CYAN
            p2.space_before = Pt(4)

    # ── SLIDE 1: Title Slide ──────────────────────────────────────────────────
    s1 = prs.slides.add_slide(blank_layout)
    add_base_decorations(s1, 1)

    # Logos
    if os.path.exists(ANNA_LOGO):
        s1.shapes.add_picture(ANNA_LOGO, Inches(0.8), Inches(0.55), Inches(1.4), Inches(1.4))
    if os.path.exists(VSB_LOGO):
        s1.shapes.add_picture(VSB_LOGO, Inches(11.1), Inches(0.55), Inches(1.4), Inches(1.4))

    # Title box
    tbox = s1.shapes.add_textbox(Inches(2.3), Inches(0.7), Inches(8.7), Inches(2.3))
    tf1 = tbox.text_frame
    tf1.word_wrap = True
    tf1.margin_top = tf1.margin_bottom = tf1.margin_left = tf1.margin_right = 0
    p = tf1.paragraphs[0]
    p.text = "Green Coder AI: An AI-Powered Code Optimization and Verification Platform with Deterministic Green Diff and Proof Certification"
    p.font.name = 'Georgia'
    p.font.size = Pt(22)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.alignment = PP_ALIGN.CENTER
    p.line_spacing = 1.2

    # Institution
    ibox = s1.shapes.add_textbox(Inches(2.0), Inches(3.2), Inches(9.3), Inches(0.6))
    itf = ibox.text_frame
    itf.word_wrap = True
    itf.margin_top = itf.margin_bottom = itf.margin_left = itf.margin_right = 0
    ip = itf.paragraphs[0]
    ip.text = "DEPARTMENT OF INFORMATION TECHNOLOGY • V.S.B. ENGINEERING COLLEGE, KARUR\n(AN AUTONOMOUS INSTITUTION • AFFILIATED TO ANNA UNIVERSITY, CHENNAI)"
    ip.font.name = 'Calibri'
    ip.font.size = Pt(11)
    ip.font.bold = True
    ip.font.color.rgb = SLATE
    ip.alignment = PP_ALIGN.CENTER
    ip.line_spacing = 1.3

    # Guide Block (Lower Left)
    gbox = s1.shapes.add_textbox(Inches(1.8), Inches(4.3), Inches(4.5), Inches(2.0))
    gtf = gbox.text_frame
    gtf.word_wrap = True
    gtf.margin_top = gtf.margin_bottom = gtf.margin_left = gtf.margin_right = 0
    gp1 = gtf.paragraphs[0]
    gp1.text = "GUIDE :"
    gp1.font.name = 'Georgia'
    gp1.font.size = Pt(18)
    gp1.font.bold = True
    gp1.font.color.rgb = NAVY

    gp2 = gtf.add_paragraph()
    gp2.text = "Mrs. SAFANA YASIM"
    gp2.font.name = 'Calibri'
    gp2.font.size = Pt(16)
    gp2.font.bold = True
    gp2.font.color.rgb = CHARCOAL
    gp2.space_before = Pt(8)

    gp3 = gtf.add_paragraph()
    gp3.text = "Assistant Professor / IT"
    gp3.font.name = 'Calibri'
    gp3.font.size = Pt(13)
    gp3.font.color.rgb = SLATE

    # Team Members Block (Lower Right)
    tmb = s1.shapes.add_textbox(Inches(7.5), Inches(4.3), Inches(5.0), Inches(2.0))
    tmtf = tmb.text_frame
    tmtf.word_wrap = True
    tmtf.margin_top = tmtf.margin_bottom = tmtf.margin_left = tmtf.margin_right = 0
    tp1 = tmtf.paragraphs[0]
    tp1.text = "TEAM MEMBERS :"
    tp1.font.name = 'Georgia'
    tp1.font.size = Pt(18)
    tp1.font.bold = True
    tp1.font.color.rgb = NAVY

    tp2 = tmtf.add_paragraph()
    tp2.text = "●  ABIRUBHA P  (922524205006)"
    tp2.font.name = 'Calibri'
    tp2.font.size = Pt(15)
    tp2.font.bold = True
    tp2.font.color.rgb = CHARCOAL
    tp2.space_before = Pt(8)

    tp3 = tmtf.add_paragraph()
    tp3.text = "●  ELAKKIYAA V  (922524205040)"
    tp3.font.name = 'Calibri'
    tp3.font.size = Pt(15)
    tp3.font.bold = True
    tp3.font.color.rgb = CHARCOAL
    tp3.space_before = Pt(6)

    # ── SLIDE 2: Project Outline ──────────────────────────────────────────────
    s2 = prs.slides.add_slide(blank_layout)
    add_base_decorations(s2, 2)
    add_header(s2, "PROJECT OUTLINE")

    # Column 1
    col1_box = s2.shapes.add_textbox(Inches(1.8), Inches(1.8), Inches(4.5), Inches(4.8))
    c1_tf = col1_box.text_frame
    c1_tf.word_wrap = True
    c1_items = [
        "●  Abstract",
        "●  Introduction",
        "●  Objectives",
        "●  Literature Survey",
        "●  Existing System",
        "●  Disadvantages",
        "●  Proposed System"
    ]
    for idx, item in enumerate(c1_items):
        p = c1_tf.paragraphs[0] if idx == 0 else c1_tf.add_paragraph()
        p.text = item
        p.font.name = 'Calibri'
        p.font.size = Pt(18)
        p.font.bold = True
        p.font.color.rgb = CHARCOAL
        p.space_after = Pt(14)

    # Column 2
    col2_box = s2.shapes.add_textbox(Inches(7.2), Inches(1.8), Inches(5.0), Inches(4.8))
    c2_tf = col2_box.text_frame
    c2_tf.word_wrap = True
    c2_items = [
        "●  Advantages",
        "●  System Architecture",
        "●  Modules",
        "●  Modules Explanation",
        "●  Results & Output",
        "●  Conclusion & Future Enhancement",
        "●  Bibliography"
    ]
    for idx, item in enumerate(c2_items):
        p = c2_tf.paragraphs[0] if idx == 0 else c2_tf.add_paragraph()
        p.text = item
        p.font.name = 'Calibri'
        p.font.size = Pt(18)
        p.font.bold = True
        p.font.color.rgb = CHARCOAL
        p.space_after = Pt(14)

    # ── SLIDE 3: Abstract ─────────────────────────────────────────────────────
    s3 = prs.slides.add_slide(blank_layout)
    add_base_decorations(s3, 3)
    add_header(s3, "ABSTRACT")

    ab_box = s3.shapes.add_textbox(Inches(1.5), Inches(1.8), Inches(10.5), Inches(4.8))
    atf = ab_box.text_frame
    atf.word_wrap = True
    atf.margin_top = atf.margin_bottom = atf.margin_left = atf.margin_right = 0

    points_s3 = [
        ("The Blind-Trust Dilemma in AI Code Optimization:",
         "Generative AI models accelerate code generation but introduce severe reliability risks, including hallucinated dependencies, semantic regressions, non-terminating loops, and memory bloat that cannot be detected without dynamic execution."),
        ("Proposed Green Coder AI Architecture:",
         "This project develops Green Coder AI, a verified AI coding workspace coupling a reactive Monaco-powered IDE (React 19, TypeScript) with an asynchronous FastAPI backend, deterministic AST static analysis, Groq LPU inference, and isolated multi-language sandboxes with strict 5.0-second boundaries."),
        ("Deterministic Verification and Proof Certification:",
         "The system introduces a Deterministic Green Diff verification engine that executes baseline and candidate code across identical inputs, an explainable 0–100 Green Score index, and a Proof-Carrying Optimization (PCO) audit protocol generating SHA-256 evidence bundles and standalone HTML certificates.")
    ]
    for idx, (head, body) in enumerate(points_s3):
        p = atf.paragraphs[0] if idx == 0 else atf.add_paragraph()
        p.text = "●  " + head + " " + body
        p.font.name = 'Calibri'
        p.font.size = Pt(15.5)
        p.font.color.rgb = CHARCOAL
        p.line_spacing = 1.3
        p.space_after = Pt(22)

    # ── SLIDE 4: Introduction ─────────────────────────────────────────────────
    s4 = prs.slides.add_slide(blank_layout)
    add_base_decorations(s4, 4)
    add_header(s4, "INTRODUCTION")

    i_box = s4.shapes.add_textbox(Inches(1.5), Inches(1.8), Inches(10.5), Inches(4.8))
    itf4 = i_box.text_frame
    itf4.word_wrap = True
    itf4.margin_top = itf4.margin_bottom = itf4.margin_left = itf4.margin_right = 0

    points_s4 = [
        ("Rapid Growth of Generative AI in Software Development:",
         "Large Language Models are now widely utilized for automated refactoring, competitive programming, and educational computing. However, standard developer workflows blindly trust model suggestions without validating runtime correctness or resource consumption."),
        ("The Critical Verification Deficit in Modern Tools:",
         "Studies reveal that up to 38% of LLM-generated code candidates introduce functional regressions, subtle boundary failures, or unconstrained resource exhaustion. Developers lack an integrated, isolated harness that concurrently tests baseline and candidate code under identical inputs."),
        ("The Green Coder AI Paradigm — Verify Before You Trust:",
         "Green Coder AI formalizes the principle of empirical verification by synthesizing AST static audits, Groq-powered Llama-3.3 optimization proposals, and dual sandbox execution to mathematically and empirically certify optimizations before deployment.")
    ]
    for idx, (head, body) in enumerate(points_s4):
        p = itf4.paragraphs[0] if idx == 0 else itf4.add_paragraph()
        p.text = "●  " + head + " " + body
        p.font.name = 'Calibri'
        p.font.size = Pt(15.5)
        p.font.color.rgb = CHARCOAL
        p.line_spacing = 1.3
        p.space_after = Pt(22)

    # ── SLIDE 5: Objectives ───────────────────────────────────────────────────
    s5 = prs.slides.add_slide(blank_layout)
    add_base_decorations(s5, 5)
    add_header(s5, "OBJECTIVES")

    obj_box = s5.shapes.add_textbox(Inches(1.5), Inches(1.7), Inches(10.5), Inches(5.0))
    otf = obj_box.text_frame
    otf.word_wrap = True
    otf.margin_top = otf.margin_bottom = otf.margin_left = otf.margin_right = 0

    objectives = [
        "Develop an interactive, reactive web-based coding workspace powered by Monaco Editor supporting 8 programming languages.",
        "Implement isolated multi-language sandbox execution with strict 5.0-second timeout boundaries and process memory limits.",
        "Incorporate deterministic Python AST static analysis for anti-pattern detection and heuristic Big-O complexity estimation.",
        "Formulate an explainable, multi-factor 0–100 Green Score based on algorithmic efficiency, execution latency, and code cleanliness.",
        "Engineer a Deterministic Green Diff verification engine to execute baseline and candidate code across identical input suites.",
        "Generate tamper-evident Proof-Carrying Optimization certificates with SHA-256 cryptographic digests and zero credential leakage."
    ]
    for idx, obj in enumerate(objectives):
        p = otf.paragraphs[0] if idx == 0 else otf.add_paragraph()
        p.text = "✔  " + obj
        p.font.name = 'Calibri'
        p.font.size = Pt(15)
        p.font.color.rgb = CHARCOAL
        p.line_spacing = 1.25
        p.space_after = Pt(16)

    # ── SLIDE 6: Literature Survey (Part 1) ───────────────────────────────────
    s6 = prs.slides.add_slide(blank_layout)
    add_base_decorations(s6, 6)
    add_header(s6, "LITERATURE SURVEY")

    # Table layout matching sample Slide 6
    rows, cols = 4, 5
    t_left, t_top, t_w, t_h = Inches(0.9), Inches(1.65), Inches(11.533), Inches(4.7)
    table_shape = s6.shapes.add_table(rows, cols, t_left, t_top, t_w, t_h)
    t = table_shape.table
    t.columns[0].width = Inches(0.9)
    t.columns[1].width = Inches(3.3)
    t.columns[2].width = Inches(2.3)
    t.columns[3].width = Inches(0.9)
    t.columns[4].width = Inches(4.133)

    headers = ["S. NO.", "TITLE", "AUTHOR", "YEAR", "GAP IDENTIFICATION"]
    for c_idx, h_text in enumerate(headers):
        cell = t.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = WINE
        cell.text_frame.margin_top = Inches(0.08)
        cell.text_frame.margin_bottom = Inches(0.08)
        p = cell.text_frame.paragraphs[0]
        p.text = h_text
        p.font.name = 'Calibri'
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = WHITE
        p.alignment = PP_ALIGN.CENTER if c_idx in [0, 3] else PP_ALIGN.LEFT

    lit1 = [
        ("1.",
         "Evaluating Large Language Models Trained on Code",
         "Chen, M. et al.\n(OpenAI Codex)",
         "2021",
         "Evaluates LLM code synthesis on HumanEval benchmark; confirms high rate of probabilistic hallucinations and edge-case failures; lacks integrated dynamic test verification harnesses."),
        ("2.",
         "Development and Evaluation of Static-Assessment Programming Platform",
         "Jeon, J., Jang, J.,\nJung, S. K.",
         "2025",
         "Employs static AST inspection and cyclomatic complexity; unable to verify runtime output correctness, profile memory, or enforce dynamic sandbox timeout boundaries."),
        ("3.",
         "A Survey on Online Judge Systems and Their Applications",
         "Wasik, S., Antczak, M.,\nBadura, J. et al.",
         "2018",
         "Formalizes containerized sandbox boundaries and CPU/memory quotas; lacks generative AI integration and side-by-side verification diffing.")
    ]
    for r_idx, row_data in enumerate(lit1, start=1):
        for c_idx, val in enumerate(row_data):
            cell = t.cell(r_idx, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = LIGHT_BG if r_idx % 2 == 1 else WHITE
            cell.text_frame.margin_top = Inches(0.06)
            cell.text_frame.margin_bottom = Inches(0.06)
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.name = 'Calibri'
            p.font.size = Pt(10.5)
            p.font.color.rgb = CHARCOAL
            p.alignment = PP_ALIGN.CENTER if c_idx in [0, 3] else PP_ALIGN.LEFT

    # ── SLIDE 7: Literature Survey (Part 2) ───────────────────────────────────
    s7 = prs.slides.add_slide(blank_layout)
    add_base_decorations(s7, 7)
    add_header(s7, "LITERATURE SURVEY")

    rows, cols = 3, 5
    t_left, t_top, t_w, t_h = Inches(0.9), Inches(1.65), Inches(11.533), Inches(3.6)
    table_shape7 = s7.shapes.add_table(rows, cols, t_left, t_top, t_w, t_h)
    t7 = table_shape7.table
    t7.columns[0].width = Inches(0.9)
    t7.columns[1].width = Inches(3.3)
    t7.columns[2].width = Inches(2.3)
    t7.columns[3].width = Inches(0.9)
    t7.columns[4].width = Inches(4.133)

    for c_idx, h_text in enumerate(headers):
        cell = t7.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = WINE
        cell.text_frame.margin_top = Inches(0.08)
        cell.text_frame.margin_bottom = Inches(0.08)
        p = cell.text_frame.paragraphs[0]
        p.text = h_text
        p.font.name = 'Calibri'
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = WHITE
        p.alignment = PP_ALIGN.CENTER if c_idx in [0, 3] else PP_ALIGN.LEFT

    lit2 = [
        ("4.",
         "Proof-Carrying Code",
         "Necula, G. C.\n(ACM POPL)",
         "1997",
         "Formalizes proof delivery alongside untrusted code; theoretical foundational framework without modern web-native cryptographic JSON/HTML auditing."),
        ("5.",
         "Compilers: Principles, Techniques, and Tools (Optimization Foundations)",
         "Aho, A. V., Lam, M. S.,\nSethi, R., Ullman, J. D.",
         "2023",
         "Formalizes static compiler optimization algorithms; lacks LLM synthesis, multi-language sandbox execution, and developer-facing diffing.")
    ]
    for r_idx, row_data in enumerate(lit2, start=1):
        for c_idx, val in enumerate(row_data):
            cell = t7.cell(r_idx, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = LIGHT_BG if r_idx % 2 == 1 else WHITE
            cell.text_frame.margin_top = Inches(0.06)
            cell.text_frame.margin_bottom = Inches(0.06)
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.name = 'Calibri'
            p.font.size = Pt(10.5)
            p.font.color.rgb = CHARCOAL
            p.alignment = PP_ALIGN.CENTER if c_idx in [0, 3] else PP_ALIGN.LEFT

    # ── SLIDE 8: Existing System ──────────────────────────────────────────────
    s8 = prs.slides.add_slide(blank_layout)
    add_base_decorations(s8, 8)
    add_header(s8, "EXISTING SYSTEM")

    e_box = s8.shapes.add_textbox(Inches(1.5), Inches(1.75), Inches(10.5), Inches(4.8))
    etf = e_box.text_frame
    etf.word_wrap = True
    etf.margin_top = etf.margin_bottom = etf.margin_left = etf.margin_right = 0

    points_s8 = [
        ("Disjointed Conversational AI Interfaces:",
         "Developers primarily access code optimizations through chat-based tools (ChatGPT, Claude, GitHub Copilot). These interfaces generate raw code snippets without syntax-checked execution, runtime testing, or performance validation."),
        ("Manual Copy-Pasting and Testing Overhead:",
         "Users must manually transfer suggested code into local editors or external compilers, write ad-hoc input drivers, and manually compare outputs against original code to inspect for regressions."),
        ("Isolated Single-Code Web Compilers:",
         "Web-based execution tools (OnlineCompiler, Replit, Compiler Explorer) evaluate programs independently in isolation, lacking comparative differential harnesses that evaluate two programs across identical inputs."),
        ("Absence of Formal Optimization Governance:",
         "Existing platforms do not produce verifiable evidence, cryptographic source hashes, or audit reports confirming that code modifications preserve behavioral correctness.")
    ]
    for idx, (head, body) in enumerate(points_s8):
        p = etf.paragraphs[0] if idx == 0 else etf.add_paragraph()
        p.text = "●  " + head + " " + body
        p.font.name = 'Calibri'
        p.font.size = Pt(15.5)
        p.font.color.rgb = CHARCOAL
        p.line_spacing = 1.3
        p.space_after = Pt(20)

    # ── SLIDE 9: Disadvantages ────────────────────────────────────────────────
    s9 = prs.slides.add_slide(blank_layout)
    add_base_decorations(s9, 9)
    add_header(s9, "DISADVANTAGES")

    d_box = s9.shapes.add_textbox(Inches(1.5), Inches(1.65), Inches(10.5), Inches(5.1))
    dtf = d_box.text_frame
    dtf.word_wrap = True
    dtf.margin_top = dtf.margin_bottom = dtf.margin_left = dtf.margin_right = 0

    disadvantages = [
        "Blind acceptance of probabilistic AI code output leads to critical production regression escapes.",
        "Absence of automated semantic output equivalence checking across identical input suites.",
        "High developer friction and manual testing overhead required to evaluate each AI recommendation.",
        "Security risks associated with running untrusted AI code snippets directly on local developer machines.",
        "Lack of standardized, explainable metrics quantifying runtime speed, memory, and algorithmic quality.",
        "Unverified asymptotic Big-O complexity claims made by LLMs without empirical profiling evidence.",
        "Zero auditability or cryptographic proof bundles required for enterprise code review and regulatory compliance."
    ]
    for idx, item in enumerate(disadvantages):
        p = dtf.paragraphs[0] if idx == 0 else dtf.add_paragraph()
        p.text = "●  " + item
        p.font.name = 'Calibri'
        p.font.size = Pt(14.5)
        p.font.color.rgb = CHARCOAL
        p.line_spacing = 1.25
        p.space_after = Pt(13)

    # ── SLIDE 10: Proposed System ─────────────────────────────────────────────
    s10 = prs.slides.add_slide(blank_layout)
    add_base_decorations(s10, 10)
    add_header(s10, "PROPOSED SYSTEM")

    ps_box = s10.shapes.add_textbox(Inches(1.5), Inches(1.75), Inches(10.5), Inches(4.8))
    pstf = ps_box.text_frame
    pstf.word_wrap = True
    pstf.margin_top = pstf.margin_bottom = pstf.margin_left = pstf.margin_right = 0

    points_s10 = [
        ("Unified Verified Coding Workspace:",
         "Green Coder AI integrates Monaco Editor, deterministic AST static analysis, Groq AI code optimization, and cloud sandbox runtimes into a single responsive, real-time developer environment."),
        ("Dual-Execution Deterministic Green Diff:",
         "The platform concurrently executes baseline and AI-optimized candidate code across identical stdin test suites, verifying bitwise output equivalence and calculating empirical runtime/memory delta metrics."),
        ("Explainable Multi-Factor Green Score:",
         "Computes an intuitive, transparent 0–100 index decomposing algorithmic efficiency (35%), runtime speed (25%), memory footprint (20%), and code cleanliness (20%) without arbitrary default values."),
        ("Proof-Carrying Optimization (PCO) Engine:",
         "Generates self-contained JSON evidence bundles and standalone HTML certificates with SHA-256 cryptographic source digests and guaranteed zero secret leakage.")
    ]
    for idx, (head, body) in enumerate(points_s10):
        p = pstf.paragraphs[0] if idx == 0 else pstf.add_paragraph()
        p.text = "●  " + head + " " + body
        p.font.name = 'Calibri'
        p.font.size = Pt(15.5)
        p.font.color.rgb = CHARCOAL
        p.line_spacing = 1.3
        p.space_after = Pt(20)

    # ── SLIDE 11: Advantages ──────────────────────────────────────────────────
    s11 = prs.slides.add_slide(blank_layout)
    add_base_decorations(s11, 11)
    add_header(s11, "ADVANTAGES")

    a_box = s11.shapes.add_textbox(Inches(1.5), Inches(1.75), Inches(10.5), Inches(4.8))
    atf11 = a_box.text_frame
    atf11.word_wrap = True
    atf11.margin_top = atf11.margin_bottom = atf11.margin_left = atf11.margin_right = 0

    advantages = [
        "Guarantees semantic correctness through deterministic side-by-side execution before candidate code is adopted.",
        "Ensures complete host security by running untrusted code in isolated containers with strict 5.0s timeout limits.",
        "Provides transparent, explainable efficiency metrics with full factor decomposition and documented confidence ratings.",
        "Exports portable, tamper-evident standalone HTML proof certificates enabling asynchronous review and compliance.",
        "Guarantees zero credential leakage by strictly bounding API keys server-side and automatically redacting sensitive tokens."
    ]
    for idx, adv in enumerate(advantages):
        p = atf11.paragraphs[0] if idx == 0 else atf11.add_paragraph()
        p.text = "●  " + adv
        p.font.name = 'Calibri'
        p.font.size = Pt(15.5)
        p.font.color.rgb = CHARCOAL
        p.line_spacing = 1.35
        p.space_after = Pt(18)

    # ── SLIDE 12: System Architecture ─────────────────────────────────────────
    s12 = prs.slides.add_slide(blank_layout)
    add_base_decorations(s12, 12)
    add_header(s12, "SYSTEM ARCHITECTURE")

    arch_img = os.path.join(ASSETS_DIR, 'system_architecture.png')
    if os.path.exists(arch_img):
        s12.shapes.add_picture(arch_img, Inches(1.2), Inches(1.5), Inches(10.9), Inches(5.1))

    # ── SLIDE 13: Modules ─────────────────────────────────────────────────────
    s13 = prs.slides.add_slide(blank_layout)
    add_base_decorations(s13, 13)
    add_header(s13, "MODULES")

    m_box = s13.shapes.add_textbox(Inches(1.5), Inches(2.2), Inches(10.5), Inches(4.5))
    mtf = m_box.text_frame
    mtf.word_wrap = True
    mtf.margin_top = mtf.margin_bottom = mtf.margin_left = mtf.margin_right = 0

    modules_list = [
        ("Module 1: Interactive Workspace & Sandbox Execution Engine",
         "Monaco Editor interface, multi-language execution runtime, isolated container sandboxing, and resource quota enforcement."),
        ("Module 2: Deterministic AST Analysis & Explainable Green Score",
         "Abstract Syntax Tree inspection, algorithmic antipattern detection, Big-O complexity heuristics, and 4-factor scoring model."),
        ("Module 3: Deterministic Green Diff & Proof-Carrying Certification",
         "Groq LPU candidate optimization, side-by-side Monaco DiffEditor, dual test verification, and cryptographic HTML proof certificates.")
    ]
    for idx, (m_title, m_desc) in enumerate(modules_list):
        p = mtf.paragraphs[0] if idx == 0 else mtf.add_paragraph()
        p.text = "•  " + m_title
        p.font.name = 'Calibri'
        p.font.size = Pt(18)
        p.font.bold = True
        p.font.color.rgb = NAVY
        p.space_before = Pt(8) if idx > 0 else Pt(0)

        p2 = mtf.add_paragraph()
        p2.text = "   " + m_desc
        p2.font.name = 'Calibri'
        p2.font.size = Pt(14)
        p2.font.color.rgb = SLATE
        p2.space_after = Pt(20)

    # ── SLIDE 14: Module 1 Explanation ────────────────────────────────────────
    s14 = prs.slides.add_slide(blank_layout)
    add_base_decorations(s14, 14)
    add_header(s14, "Module 1 – Interactive Workspace & Sandbox Execution")

    m1_box = s14.shapes.add_textbox(Inches(1.2), Inches(1.6), Inches(11.0), Inches(5.2))
    m1_tf = m1_box.text_frame
    m1_tf.word_wrap = True
    m1_tf.margin_top = m1_tf.margin_bottom = m1_tf.margin_left = m1_tf.margin_right = 0

    p = m1_tf.paragraphs[0]
    p.text = "Process Flow:"
    p.font.name = 'Georgia'
    p.font.size = Pt(17)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.space_after = Pt(6)

    flow1 = [
        "1. Developer writes or selects code in Monaco Editor supporting 8 programming languages (Python, C, C++, JS, TS, Java, Go, Rust).",
        "2. Frontend dispatches structured execution payload with custom stdin test vectors to FastAPI gateway /api/v1/execute.",
        "3. Gateway validates code payload boundaries (size ≤ 100 KB) and forwards job to external execution sandbox.",
        "4. OnlineCompiler.io sandbox executes code in an isolated jail enforcing strict 5.0-second CPU boundary and memory quotas.",
        "5. Normalized execution response (stdout, stderr, exit code, execution time, memory) returned and rendered in interactive console."
    ]
    for step in flow1:
        p = m1_tf.add_paragraph()
        p.text = step
        p.font.name = 'Calibri'
        p.font.size = Pt(13.5)
        p.font.color.rgb = CHARCOAL
        p.space_after = Pt(4)

    p_tech = m1_tf.add_paragraph()
    p_tech.text = "Core Techniques Used:"
    p_tech.font.name = 'Georgia'
    p_tech.font.size = Pt(17)
    p_tech.font.bold = True
    p_tech.font.color.rgb = NAVY
    p_tech.space_before = Pt(14)
    p_tech.space_after = Pt(6)

    tech1 = [
        ("Sandbox Execution Isolation", "Runtime_Sandbox(Code, Stdin) → (Stdout, Stderr, ExitCode, Time, Memory)"),
        ("Resource Boundary Enforcement", "Timeout ≤ 5.0s, MaxCode ≤ 100KB, MaxOutput ≤ 256KB"),
        ("Monaco Code Virtualization", "Live AST state synchronization and syntax tokenization")
    ]
    for name, formula in tech1:
        p = m1_tf.add_paragraph()
        p.text = f"{name}:  {formula}"
        p.font.name = 'Calibri'
        p.font.size = Pt(13)
        p.font.color.rgb = CHARCOAL
        p.space_after = Pt(3)

    # ── SLIDE 15: Module 2 Explanation ────────────────────────────────────────
    s15 = prs.slides.add_slide(blank_layout)
    add_base_decorations(s15, 15)
    add_header(s15, "Module 2 – Deterministic AST Analysis & Green Score")

    m2_box = s15.shapes.add_textbox(Inches(1.2), Inches(1.6), Inches(11.0), Inches(5.2))
    m2_tf = m2_box.text_frame
    m2_tf.word_wrap = True
    m2_tf.margin_top = m2_tf.margin_bottom = m2_tf.margin_left = m2_tf.margin_right = 0

    p = m2_tf.paragraphs[0]
    p.text = "Process Flow:"
    p.font.name = 'Georgia'
    p.font.size = Pt(17)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.space_after = Pt(6)

    flow2 = [
        "1. Source code is parsed into an Abstract Syntax Tree via Python's built-in ast module without dynamic evaluation risks.",
        "2. Custom AST NodeVisitor traverses tree to detect antipatterns (nested loops, string concatenation in loops, dangerous C gets).",
        "3. Loop nesting depth and recursive branch factors are evaluated to compute heuristic Big-O complexity estimates.",
        "4. Green Score engine computes multi-factor 0–100 efficiency score combining algorithmic, runtime, memory, and code quality indices.",
        "5. Granular telemetry breakdown rendered with severity badges, rule documentation, and transparent calculation rationale."
    ]
    for step in flow2:
        p = m2_tf.add_paragraph()
        p.text = step
        p.font.name = 'Calibri'
        p.font.size = Pt(13.5)
        p.font.color.rgb = CHARCOAL
        p.space_after = Pt(4)

    p_tech = m2_tf.add_paragraph()
    p_tech.text = "Core Techniques Used:"
    p_tech.font.name = 'Georgia'
    p_tech.font.size = Pt(17)
    p_tech.font.bold = True
    p_tech.font.color.rgb = NAVY
    p_tech.space_before = Pt(14)
    p_tech.space_after = Pt(6)

    tech2 = [
        ("Deterministic AST Traversal", "Findings = ⋃ Rule_i(AST_Node),  Rule ∈ {PY001, PY002, C001}"),
        ("Heuristic Complexity Model", "Complexity = f(Max_Loop_Depth, Branch_Count) ∈ {O(1), O(n), O(n²), Unknown}"),
        ("Explainable Green Score", "Score = 0.35 · S_algo + 0.25 · S_time + 0.20 · S_mem + 0.20 · S_qual")
    ]
    for name, formula in tech2:
        p = m2_tf.add_paragraph()
        p.text = f"{name}:  {formula}"
        p.font.name = 'Calibri'
        p.font.size = Pt(13)
        p.font.color.rgb = CHARCOAL
        p.space_after = Pt(3)

    # ── SLIDE 16: Module 3 Explanation ────────────────────────────────────────
    s16 = prs.slides.add_slide(blank_layout)
    add_base_decorations(s16, 16)
    add_header(s16, "Module 3 – Green Diff & Proof-Carrying Certification")

    m3_box = s16.shapes.add_textbox(Inches(1.2), Inches(1.6), Inches(11.0), Inches(5.2))
    m3_tf = m3_box.text_frame
    m3_tf.word_wrap = True
    m3_tf.margin_top = m3_tf.margin_bottom = m3_tf.margin_left = m3_tf.margin_right = 0

    p = m3_tf.paragraphs[0]
    p.text = "Process Flow:"
    p.font.name = 'Georgia'
    p.font.size = Pt(17)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.space_after = Pt(6)

    flow3 = [
        "1. Groq Cloud Llama-3.3-70B generates optimization proposals conforming to a strict JSON schema without hallucinated markdown.",
        "2. Monaco DiffEditor renders visual side-by-side diff highlighting exact structural and algorithmic modifications.",
        "3. Green Diff engine concurrently dispatches baseline and candidate programs across identical stdin test suites.",
        "4. Comparator checks bitwise stdout equality and computes delta execution time and memory footprint.",
        "5. Proof service computes SHA-256 cryptographic source hashes, strips all secrets, and exports standalone HTML certificates."
    ]
    for step in flow3:
        p = m3_tf.add_paragraph()
        p.text = step
        p.font.name = 'Calibri'
        p.font.size = Pt(13.5)
        p.font.color.rgb = CHARCOAL
        p.space_after = Pt(4)

    p_tech = m3_tf.add_paragraph()
    p_tech.text = "Core Techniques Used:"
    p_tech.font.name = 'Georgia'
    p_tech.font.size = Pt(17)
    p_tech.font.bold = True
    p_tech.font.color.rgb = NAVY
    p_tech.space_before = Pt(14)
    p_tech.space_after = Pt(6)

    tech3 = [
        ("Semantic Equivalence", "Verified = ⟦P_orig(I_k)⟧ ≡ ⟦P_cand(I_k)⟧,  ∀ I_k ∈ Test_Inputs"),
        ("Cryptographic Proof Digest", "Digest_SHA256 = SHA256(Source_Tree) ∥ Execution_Evidence"),
        ("Automated Secret Redaction", "Report_Sanitized = Regex_Redact(Report, {API_Keys, Env_Vars})")
    ]
    for name, formula in tech3:
        p = m3_tf.add_paragraph()
        p.text = f"{name}:  {formula}"
        p.font.name = 'Calibri'
        p.font.size = Pt(13)
        p.font.color.rgb = CHARCOAL
        p.space_after = Pt(3)

    # ── SLIDE 17: Results & Output 1 ──────────────────────────────────────────
    s17 = prs.slides.add_slide(blank_layout)
    add_base_decorations(s17, 17)
    add_header(s17, "RESULTS", "INTERACTIVE PLAYGROUND & STATIC ANALYSIS WORKSPACE")

    img_play = os.path.join(ASSETS_DIR, 'playground_screen.png')
    img_ana = os.path.join(ASSETS_DIR, 'code_analysis_page_1793024881386.png')

    if os.path.exists(img_play):
        s17.shapes.add_picture(img_play, Inches(0.9), Inches(1.65), Inches(5.6), Inches(4.5))
    if os.path.exists(img_ana):
        s17.shapes.add_picture(img_ana, Inches(6.8), Inches(1.65), Inches(5.6), Inches(4.5))

    cap_box17 = s17.shapes.add_textbox(Inches(0.9), Inches(6.25), Inches(11.5), Inches(0.5))
    c17_tf = cap_box17.text_frame
    c17_tf.word_wrap = True
    p = c17_tf.paragraphs[0]
    p.text = "Left: Monaco Playground with real-time execution & Groq AI assistant.   Right: AST static analysis detecting nested loops and complexity."
    p.font.name = 'Calibri'
    p.font.size = Pt(11.5)
    p.font.bold = True
    p.font.color.rgb = SLATE
    p.alignment = PP_ALIGN.CENTER

    # ── SLIDE 18: Results & Output 2 ──────────────────────────────────────────
    s18 = prs.slides.add_slide(blank_layout)
    add_base_decorations(s18, 18)
    add_header(s18, "RESULTS", "GREEN DIFF VERIFICATION & PROOF REPORT CERTIFICATE")

    img_diff = os.path.join(ASSETS_DIR, 'diff_screen.png')
    img_proof = os.path.join(ASSETS_DIR, 'proof_screen.png')

    if os.path.exists(img_diff):
        s18.shapes.add_picture(img_diff, Inches(0.9), Inches(1.65), Inches(5.6), Inches(4.5))
    if os.path.exists(img_proof):
        s18.shapes.add_picture(img_proof, Inches(6.8), Inches(1.65), Inches(5.6), Inches(4.5))

    cap_box18 = s18.shapes.add_textbox(Inches(0.9), Inches(6.25), Inches(11.5), Inches(0.5))
    c18_tf = cap_box18.text_frame
    c18_tf.word_wrap = True
    p = c18_tf.paragraphs[0]
    p.text = "Left: Deterministic Green Diff verifying bitwise equivalence.   Right: Tamper-evident Proof Report with SHA-256 digests and secrets redacted."
    p.font.name = 'Calibri'
    p.font.size = Pt(11.5)
    p.font.bold = True
    p.font.color.rgb = SLATE
    p.alignment = PP_ALIGN.CENTER

    # ── SLIDE 19: Output / Charts ─────────────────────────────────────────────
    s19 = prs.slides.add_slide(blank_layout)
    add_base_decorations(s19, 19)
    add_header(s19, "OUTPUT:", "Runtime Performance Scaling and Explainable Green Score Model")

    chart19 = os.path.join(ASSETS_DIR, 'chart_slide19_performance.png')
    if os.path.exists(chart19):
        s19.shapes.add_picture(chart19, Inches(1.2), Inches(1.6), Inches(10.9), Inches(4.9))

    # ── SLIDE 20: Performance Breakdown ───────────────────────────────────────
    s20 = prs.slides.add_slide(blank_layout)
    add_base_decorations(s20, 20)
    add_header(s20, "OUTPUT:", "System Latency & Verification Execution Breakdown (ms)")

    chart20 = os.path.join(ASSETS_DIR, 'chart_slide20_latency.png')
    if os.path.exists(chart20):
        s20.shapes.add_picture(chart20, Inches(1.8), Inches(1.6), Inches(9.7), Inches(5.0))

    # ── SLIDE 21: Conclusion & Future Enhancement ─────────────────────────────
    s21 = prs.slides.add_slide(blank_layout)
    add_base_decorations(s21, 21)
    add_header(s21, "CONCLUSION & FUTURE ENHANCEMENT")

    cf_box = s21.shapes.add_textbox(Inches(1.5), Inches(1.75), Inches(10.5), Inches(4.8))
    cftf = cf_box.text_frame
    cftf.word_wrap = True
    cftf.margin_top = cftf.margin_bottom = cftf.margin_left = cftf.margin_right = 0

    points_s21 = [
        ("Successful System Delivery:",
         "Successfully designed and implemented Green Coder AI as an end-to-end verified coding workspace, replacing blind AI code adoption with empirical correctness guarantees."),
        ("Deterministic Green Diff & Cryptographic Auditing:",
         "Eliminated regression escapes via dual-sandbox execution across identical inputs and introduced tamper-evident SHA-256 Proof-Carrying Optimization certificates."),
        ("100% Automated Test Suite Verification:",
         "Empirically validated across 76 automated test suites (33 client Vitest tests, 43 server Pytest tests) demonstrating zero regression escapes and deterministic 5.0s timeout termination."),
        ("Future Enhancements:",
         "Future work includes property-based dynamic test input generation via automated fuzzing engines (Hypothesis / Atheris), native CI/CD GitHub Actions integration, and hardware RAPL energy counters for compiled systems languages.")
    ]
    for idx, (head, body) in enumerate(points_s21):
        p = cftf.paragraphs[0] if idx == 0 else cftf.add_paragraph()
        p.text = "●  " + head + " " + body
        p.font.name = 'Calibri'
        p.font.size = Pt(15.5)
        p.font.color.rgb = CHARCOAL
        p.line_spacing = 1.3
        p.space_after = Pt(18)

    # ── SLIDE 22: References ──────────────────────────────────────────────────
    s22 = prs.slides.add_slide(blank_layout)
    add_base_decorations(s22, 22)
    add_header(s22, "REFERENCES")

    ref_box = s22.shapes.add_textbox(Inches(1.2), Inches(1.65), Inches(11.0), Inches(5.0))
    rtf = ref_box.text_frame
    rtf.word_wrap = True
    rtf.margin_top = rtf.margin_bottom = rtf.margin_left = rtf.margin_right = 0

    refs = [
        "M. Chen, J. Tworek, H. Jun, Q. Yuan, H. P. de Oliveira Pinto, J. Kaplan, H. Edwards, Y. Burda et al., \"Evaluating Large Language Models Trained on Code,\" arXiv preprint arXiv:2107.03374, 2021.",
        "J. Jeon, J. Jang, and S. K. Jung, \"Development and Classroom Evaluation of a Static-Assessment Programming Practice Platform,\" IEEE Access, vol. 13, pp. 11204--11218, 2025.",
        "S. Wasik, M. Antczak, J. Badura, A. Laskowski, and T. Sternal, \"A Survey on Online Judge Systems and Their Applications,\" ACM Computing Surveys, vol. 51, no. 1, pp. 1--34, 2018.",
        "G. C. Necula, \"Proof-Carrying Code,\" in Proc. 24th ACM SIGPLAN-SIGACT Symposium on Principles of Programming Languages (POPL), ACM, pp. 106--119, 1997.",
        "A. V. Aho, M. S. Lam, R. Sethi, and J. D. Ullman, \"Compilers: Principles, Techniques, and Tools,\" 2nd ed., Addison-Wesley, Boston, MA, 2023."
    ]
    for idx, ref in enumerate(refs):
        p = rtf.paragraphs[0] if idx == 0 else rtf.add_paragraph()
        p.text = "●  " + ref
        p.font.name = 'Calibri'
        p.font.size = Pt(13)
        p.font.color.rgb = CHARCOAL
        p.line_spacing = 1.25
        p.space_after = Pt(15)

    # ── SLIDE 23: Bibliography / Project Deliverables ─────────────────────────
    s23 = prs.slides.add_slide(blank_layout)
    add_base_decorations(s23, 23)
    add_header(s23, "BIBLIOGRAPHY")

    b_box = s23.shapes.add_textbox(Inches(1.5), Inches(2.2), Inches(10.5), Inches(4.5))
    btf = b_box.text_frame
    btf.word_wrap = True
    btf.margin_top = btf.margin_bottom = btf.margin_left = btf.margin_right = 0

    bp1 = btf.paragraphs[0]
    bp1.text = "We have prepared a research paper titled:"
    bp1.font.name = 'Calibri'
    bp1.font.size = Pt(18)
    bp1.font.color.rgb = CHARCOAL

    bp2 = btf.add_paragraph()
    bp2.text = "“Green Coder AI: An AI-Powered Code Optimization and Verification Platform with Deterministic Green Diff and Proof Certification”"
    bp2.font.name = 'Georgia'
    bp2.font.size = Pt(20)
    bp2.font.bold = True
    bp2.font.color.rgb = NAVY
    bp2.space_before = Pt(14)
    bp2.space_after = Pt(18)

    bp3 = btf.add_paragraph()
    bp3.text = "Prepared for submission to peer-reviewed international conferences in Software Engineering, Autonomous Computing, and Verified Artificial Intelligence Systems."
    bp3.font.name = 'Calibri'
    bp3.font.size = Pt(16)
    bp3.font.color.rgb = CHARCOAL
    bp3.line_spacing = 1.3

    # ── SLIDE 24: Proof Verification Certificate ──────────────────────────────
    s24 = prs.slides.add_slide(blank_layout)
    add_base_decorations(s24, 24)
    add_header(s24, "VERIFICATION CERTIFICATE", "STANDALONE HTML PROOF-CARRYING OPTIMIZATION AUDIT TRAIL")

    proof_cert_img = os.path.join(ASSETS_DIR, 'proof_certificate.png')
    if os.path.exists(proof_cert_img):
        s24.shapes.add_picture(proof_cert_img, Inches(1.5), Inches(1.65), Inches(10.3), Inches(4.7))

    cap_box24 = s24.shapes.add_textbox(Inches(1.5), Inches(6.35), Inches(10.3), Inches(0.4))
    c24_tf = cap_box24.text_frame
    c24_tf.word_wrap = True
    p = c24_tf.paragraphs[0]
    p.text = "Official Standalone HTML Proof Certificate generated by Green Coder AI Proof Service with unique proof ID, execution telemetry, and SHA-256 source digests."
    p.font.name = 'Calibri'
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = SLATE
    p.alignment = PP_ALIGN.CENTER

    # ── SLIDE 25: Thank You Slide ─────────────────────────────────────────────
    s25 = prs.slides.add_slide(blank_layout)
    # Dark gradient background
    if os.path.exists(SLIDE25_BG):
        s25.shapes.add_picture(SLIDE25_BG, Inches(0), Inches(0), Inches(13.333), Inches(7.5))

    # Centered Thank You text
    ty_box = s25.shapes.add_textbox(Inches(2.0), Inches(2.6), Inches(9.333), Inches(1.8))
    ty_tf = ty_box.text_frame
    ty_tf.word_wrap = True
    ty_tf.margin_top = ty_tf.margin_bottom = ty_tf.margin_left = ty_tf.margin_right = 0
    p = ty_tf.paragraphs[0]
    p.text = "THANK YOU !!"
    p.font.name = 'Georgia'
    p.font.size = Pt(48)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER

    # Subtext footer
    sub_box = s25.shapes.add_textbox(Inches(2.0), Inches(4.5), Inches(9.333), Inches(1.2))
    sub_tf = sub_box.text_frame
    sub_tf.word_wrap = True
    p2 = sub_tf.paragraphs[0]
    p2.text = "Green Coder AI • Department of Information Technology\nV.S.B. Engineering College, Karur"
    p2.font.name = 'Calibri'
    p2.font.size = Pt(16)
    p2.font.color.rgb = RGBColor(226, 232, 240)
    p2.alignment = PP_ALIGN.CENTER
    p2.line_spacing = 1.3

    # Save presentation
    prs.save(PPTX_PATH)
    print(f"Presentation saved successfully to: {PPTX_PATH}")
    print(f"Total Slides: {len(prs.slides)}")

if __name__ == '__main__':
    create_presentation()
