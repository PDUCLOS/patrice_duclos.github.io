"""Purchasing analytics project, written from a business-analyst angle (anonymised: no company, supplier, site or amount). English version."""

LEVERS = [
    ("G1", "Negotiate on the <strong>volume-weighted</strong> increase, not on the advertised average", "Quantified argument, item by item"),
    ("G2", "Pay the <strong>agreed price</strong>: gap between price paid in the ERP and price due", "Separates a simple delay in applying the price from a truly unexplained gap"),
    ("G3", "Align entities on the <strong>best price in the group</strong>", "Never a €0 price when data is missing"),
    ("G4", "Enforce <strong>special prices</strong>: increase caps, volume commitments, undeclared agreements", "Negotiation sentence written out with its source"),
    ("G5", "Give <strong>time back to the buyer</strong>", "Time reinvested in negotiation, not in copying data"),
    ("G6", "<strong>Buy ahead of the increase</strong> up to the point where stock costs more than it saves", "Capped by shelf life and provisioning rules"),
]
lever_rows = "".join(f"<tr><td>{c}</td><td>{l}</td><td>{n}</td></tr>" for c, l, n in LEVERS)

STAKEHOLDERS = [
    ("Buyer", "Negotiate fast, with indisputable figures", "Negotiation file, one-page memo, review queue sorted by stake"),
    ("Procurement lead / product owner", "Decide on thresholds, rules and priorities", "Rules in configuration, decision log"),
    ("Procurement leadership", "Manage supplier performance and savings", "Quarterly scorecards, consolidated Board, realized savings"),
    ("Finance / management control", "Reliable figures", "Every amount traceable to its source; no guessed values"),
    ("IT department", "Security, operations, cost", "Read-only access to ERPs, role-based access profiles, backups, lossless updates"),
]
stake_rows = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in STAKEHOLDERS)

ACHATS = dict(
    slug="achats-negociation",
    short="Buyvera — procurement negotiation",
    kicker="Flagship project · Personal project · MVP deployed",
    badge="PERSONAL PROJECT · MVP DEPLOYED ON VPS",
    title="Procurement negotiation support platform",
    title_html='Procurement Project Manager: turning every price increase into a <span class="highlight">quantified argument</span>',
    lead="A personal project, MVP deployed on a VPS (v0.1.117, secure access), with no client in production to date. I <strong>run the project end to end</strong>: "
         "scoping and business analysis, business case, specifications, architecture, development (Python / PostgreSQL 16 + pgvector engine, "
         "FastAPI API, React / TypeScript web app, private AI assistant), user acceptance testing with buyers, Docker VPS deployment — and its go-to-market.",
    kpis=[("v0.1.117", "live on VPS (15 Dec 2026)"), ("15M", "movements in the test database"), ("11", "access profiles + 2FA"),
          ("0", "prices sent to the language model"), ("72", "screens · 10 languages")],
    links=[("Commercial website (Buyvera)", "https://buyvera.fr/en/", True),
           ("Sales presentation (in French)", "/presentations/plateforme-tarifs.html", False),
           ("Technical presentation (in French)", "/presentations/hausses-tarifaires.html", False)],
    context=[
        "<strong>This project is real and ongoing.</strong> I manage it end to end, from requirements gathering "
        "to production rollout (<code>app.buyvera.fr</code>) and the sales presentation. <em>Anonymised presentation: no real company, supplier, site or amount; "
        "the numerical examples come from the demo dataset, which is entirely fictitious. Code not public.</em>",
        "A Procurement department receives dozens of price reviews every year, in every format (Excel, CSV, PDF). "
        "Today, the buyer spends <strong>1 to 3 days per review</strong> reformatting the file, matching items "
        "to the ERP and quantifying the impact — and often negotiates on the increase <em>advertised</em> by the supplier.",
        "The project supports two processes: analysis of <strong>supplier price lists</strong> (from receipt to negotiation file, "
        "with 360° sheets, best group price, intercompany opportunities and AI assistant) "
        "and quarterly <strong>supplier scorecards</strong> (no more re-keying; the buyer keeps only the judgment calls).",
    ],
    rh=[
        "<strong>End-to-end Project Manager</strong> on a personal project: requirements, specifications, architecture, full-stack & AI development, user acceptance testing, deployment, go-to-market.",
        "<strong>Business case</strong> in three scenarios (low / central / high), separating what is measured from what is estimated, with a documented method to replace estimates with real figures.",
        "Failure conditions spelled out in black and white: unreliable volumes, unmatched master data, unfavorable balance of power, alerts not followed up.",
        "Proposed organization: a team of 8, including <strong>two business profiles</strong> deemed essential to success.",
    ],
    tech=[
        "3-tier architecture in Docker + Caddy HTTPS: <strong>React / TypeScript</strong> (72 screens, 10 languages) → <strong>FastAPI</strong> (HttpOnly sessions, 2FA TOTP, 11 RBAC profiles) → <strong>Python 3.12+ engine</strong> → <strong>PostgreSQL 16 + pgvector</strong> (tested at 15M movements, 1M items).",
        "<strong>Matching cascade</strong> L0 exact → L1 rules → L2 fuzzy (rapidfuzz) → L3 human review, append-only versioned and reversible master data; adding a supplier is YAML configuration, not code.",
        "<strong>Disconnectable AI assistant</strong>: plain-language questions on the account's data, over several turns; private language model (<strong>vLLM</strong>) or an API hosted in the EU; meaning-based search in PostgreSQL (pgvector); question bench replayed before each release; documented AI Act / GDPR compliance; <strong>no prices sent to the model</strong>.",
        "Quality: automated tests for the engine, API and frontend (pytest, Vitest), assistant evaluation benches replayed before each release, GitHub Actions CI + ruff, IAOps / Evidently monitoring.",
        "Guiding principle: what the engine cannot read stays <strong>empty, with its reason</strong> — never zero, never guessed; the browser never sends SQL and Buyvera never writes into the ERP.",
    ],
    custom_sections=[
        ("nouveautes", "Latest releases", "Contract 3.40 → 3.50 (v0.1.117 live on VPS): full overhaul, private AI & Gold layer",
         '<p style="margin-bottom:1.5rem">The project crossed a major milestone in late 2026: full migration to PostgreSQL 16 + pgvector, '
         "a new React + FastAPI web application (DuckDB and R/Shiny retired), Docker deployment on VPS, rollout of the private AI assistant, then a nightly-computed Medallion Gold layer (December 2026).</p>"
         '<div class="three-col" style="margin-bottom:1.2rem">'
         '<div class="arg-card arg-card--tech"><span class="arg-label">PostgreSQL + React + FastAPI architecture</span><ul>'
         "<li><strong>PostgreSQL 16 + pgvector migration</strong> (schema 48): volumetric test database of 15M movements and 1M items.</li>"
         "<li><strong>New React / TypeScript / Tailwind UI</strong>: 72 screens organized into 6 business menus, <strong>10 languages</strong> (FR, EN, DE, NL, PL, IT, ES, PT, JA, ZH), interactive online help (Astro Starlight).</li>"
         "<li><strong>Hardened FastAPI API</strong>: HttpOnly sessions, 2FA TOTP, <strong>11 RBAC profiles</strong> with supplier / entity scoping, unified typed error catalog with incident IDs (B-293).</li>"
         "<li><strong>Docker + Caddy HTTPS deployment</strong> (v0.1.117 live since 15 Dec 2026) and offline installation kit (exported PostgreSQL + pgvector image).</li></ul></div>"
         '<div class="arg-card arg-card--tech"><span class="arg-label">Private AI assistant & meaning-based search</span><ul>'
         "<li><strong>Private vLLM inference</strong> (Ollama retired in December 2026) or an EU-hosted API, as chosen; API relay (engine stays isolated from external network), zero prices sent to the model, AI Act / GDPR registry.</li>"
         "<li><strong>Hybrid pgvector + tsvector search</strong>: business synonyms, multilingual search across the full master catalog, stock and suppliers by entity.</li>"
         "<li><strong>Multi-turn conversation</strong>: the assistant keeps track of the question and answers from the account's data, within its access rights.</li>"
         "<li><strong>Versioned evaluation harnesses</strong>: question bench, multi-turn conversation bench and article-type harness, replayed before each release.</li></ul></div>"
         '<div class="arg-card arg-card--ok"><span class="arg-label">Master item base, types & performance</span><ul>'
         "<li><strong>Master item base & article types</strong> (contracts 3.48–3.49): unified catalog view (<code>ui_base_articles</code>), automatic typing of items.</li>"
         "<li><strong>Medallion Gold layer</strong> (contract 3.50) and nightly precalculations (<code>calc_*</code> / <code>ui_*</code>): screens read values that are already computed.</li>"
         "<li><strong>IAOps monitoring (B-288)</strong>: CPU/RAM/disk, SQL load, Evidently reports, GDPR-anonymized access logs (<code>/24</code>, <code>/48</code>).</li>"
         "<li><strong>Expanded procurement steering</strong>: 360° supplier & item sheets, best group price, intercompany pricing, annual agreements, manufacturer equivalences, counter-proposals.</li></ul></div></div>"
         '<div class="three-col">'
         '<div class="arg-card arg-card--rh"><span class="arg-label">Governance & data quality</span><ul>'
         "<li><strong>Sourced translations</strong>: validated against IATE and Wikidata, automatic rejection of out-of-language / off-meaning entries, user correction in use.</li>"
         "<li><strong>Verified security</strong>: dated and tracked security, concurrent-write and GDPR / AI Act compliance audits.</li>"
         "<li><strong>Table-based PDF price lists</strong>, strict keys, anomaly detection and quarantine: zero silent merges.</li></ul></div>"
         '<div class="arg-card arg-card--ok"><span class="arg-label">Operations & reliability</span><ul>'
         "<li><strong>Reversible deployments</strong>: verified backup before every upgrade, one-command rollback, post-deploy <code>verifier.sh</code> check.</li>"
         "<li><strong>Release gate</strong>: no VPS release until the API test suite and the AI question bench are both green.</li>"
         "<li><strong>Automated nightly GDPR purge</strong>, monitored and verified.</li></ul></div>"
         '<div class="arg-card arg-card--rh"><span class="arg-label">Work in progress</span><ul>'
         "<li><strong>Encryption at rest</strong> (LUKS2) and signed identity before the first client production rollout.</li>"
         "<li><strong>Dynamic UX</strong>: rolling out draggable blocks to secondary screens.</li>"
         "<li><strong>New business workflows</strong>: volume drops, transfers, special price requests, supplier visits.</li>"
         "<li><em>Open workstreams and limits are named and tracked in the backlog: that is the project rule.</em></li></ul></div></div>"),
        ("presentations", "Go-to-market", "Commercial website and project presentations",
         '<p style="margin-bottom:1.5rem">The product has its own <strong>bilingual commercial website</strong> (Astro, Buyvera brand — buyvera.fr) and two decks '
         "that I designed and presented: one to <strong>sell</strong>, the other to <strong>get a decision</strong> from leadership.</p>"
         '<a class="deck-card" href="https://buyvera.fr/en/" style="margin-bottom:1.5rem"><img src="/presentations/buyvera-home.webp" alt="Home page of the Buyvera commercial website" loading="lazy" width="1600" height="900">'
         '<div><span class="project-tag" style="color:var(--accent-warm)">Commercial website · FR / EN</span>'
         "<h3>Buyvera — every acquisition brings its prices, keep the best ones</h3>"
         "<p>Static Astro site: accessible animations (pause, keyboard, no JS), no inline scripts, fictitious sample data, "
         "nothing promised that isn't delivered.</p></div></a>"
         '<div class="deck-cards">'
         '<a class="deck-card" href="/presentations/plateforme-tarifs.html"><img src="/presentations/plateforme-tarifs/01.webp" alt="First slide of the sales presentation" loading="lazy" width="1600" height="900">'
         '<div><span class="project-tag" style="color:var(--accent-warm)">Sales presentation (Oct. 2026) · 38 slides (in French)</span>'
         "<h3>Price platform — going into negotiation informed</h3><p>v1 deck (Oct. 2026): stakes, six functional chapters, differentiation, acknowledged limitations. Includes a Dec. 2026 update summary.</p></div></a>"
         '<a class="deck-card" href="/presentations/hausses-tarifaires.html"><img src="/presentations/hausses-tarifaires/01.webp" alt="First slide of the technical presentation" loading="lazy" width="1600" height="900">'
         '<div><span class="project-tag" style="color:var(--accent-warm)">Technical presentation (Oct. 2026) · 21 slides (in French)</span>'
         "<h3>Price increases — the foundation is built</h3><p>v1 decision memo (Oct. 2026): findings, pipeline, calculations, costing, risks. Includes a Dec. 2026 update summary.</p></div></a>"
         "</div>"),
        ("mon-role", "My role", "I manage the whole project",
         '<div class="three-col">'
         '<div class="arg-card arg-card--rh"><span class="arg-label">Scoping & business analysis</span><ul>'
         "<li><strong>Requirements gathering</strong> with buyers and Procurement leadership; mapping of the current and target processes.</li>"
         "<li><strong>24 business rules</strong> formalized (RG-xx), with their edge cases, followed by a full critical review of the rules.</li>"
         "<li>Versioned <strong>specifications</strong> (v3) and <strong>requirements traceability</strong> down to the tests.</li>"
         "<li><strong>Business case</strong>: 6 levers in 3 scenarios, explicit failure conditions.</li></ul></div>"
         '<div class="arg-card arg-card--ok"><span class="arg-label">Steering & follow-up</span><ul>'
         "<li><strong>Backlog</strong> of items described precisely enough to be estimated, prioritized with the business lead.</li>"
         "<li><strong>Dated, traced decisions</strong> (frozen scope, trade-offs, architecture choices).</li>"
         "<li><strong>Regular progress checks</strong> and dated code reviews: what is actually delivered, not what is announced.</li>"
         "<li><strong>User acceptance testing</strong> on replayed real files, report handed to the buyer for sign-off; go / no-go milestones.</li>"
         "<li><strong>Steering of delegated work packages</strong>: each package has its written request, acceptance criteria and review checklist.</li></ul></div>"
         '<div class="arg-card arg-card--tech"><span class="arg-label">Delivery & go-to-market</span><ul>'
         "<li><strong>Architecture and development</strong>: Python / PostgreSQL 16 + pgvector engine, FastAPI API, React / TypeScript frontend, private AI assistant, automated tests, continuous integration.</li>"
         "<li><strong>Deployment</strong>: Docker + Caddy HTTPS on VPS (<code>app.buyvera.fr</code>), verified backups, scripted rollbacks, 11 RBAC profiles + 2FA TOTP.</li>"
         "<li><strong>Sales and decision presentations</strong>, designed and delivered.</li>"
         '<li>Bilingual <strong>commercial website</strong> for the product (Astro): <a href="https://buyvera.fr/en/" style="color:var(--accent)">see it →</a></li></ul></div></div>'),
        ("parties-prenantes", "Stakeholders", "Who needs what",
         '<div class="table-wrap"><table class="stack-table"><thead><tr><th>Stakeholder</th><th>Need</th><th>Response provided</th></tr></thead>'
         f"<tbody>{stake_rows}</tbody></table></div>"),
        ("processus", "As-is / to-be process", "From the supplier file to the negotiation memo",
         '<div class="two-col">'
         '<div class="arg-card arg-card--rh"><span class="arg-label">Today (as-is)</span><ul>'
         "<li>Manual reformatting and item matching: 1 to 2 days.</li>"
         "<li>Year-over-year comparison and impact quantification: 0.5 to 1 day.</li>"
         "<li>Arguments and memo: 0.5 day.</li>"
         "<li>Checking that the price is applied in the ERP: rarely done.</li>"
         "<li>Negotiation on the average increase announced by the supplier.</li></ul></div>"
         '<div class="arg-card arg-card--ok"><span class="arg-label">Target (to-be)</span><ul>'
         "<li>File uploaded as is; template recognized and remembered: 30 min.</li>"
         "<li>Automatic matching; the buyer only reviews doubtful cases.</li>"
         "<li>Volume-weighted increase, annualized impact, Pareto: automatic.</li>"
         "<li>One-page memo and Excel support produced: 15 min.</li>"
         "<li>ERP price application gaps detected and quantified every month.</li></ul></div></div>"
         '<p style="margin-top:1.5rem">On the demo (fictitious data), the increase weighted by volumes and the discount grid is markedly lower than the announced one '
         "— and the impact comes down to a handful of items.</p>"),
        ("business-case", "Business case", "Six gain levers, bounded",
         '<div class="table-wrap"><table class="stack-table"><thead><tr><th>#</th><th>Lever</th><th>What makes it credible</th></tr></thead>'
         f"<tbody>{lever_rows}</tbody></table></div>"
         "<p style=\"margin-top:1.5rem\">Three scenarios (low / central / high) expressed as a share of tracked spend. They always separate what is <strong>measured</strong> (on the demo) from "
         "what is <strong>estimated</strong> (assumptions to be confirmed on real data), and the method for replacing estimates with "
         "actual figures from the first campaign onward is documented.</p>"
         '<p>Prerequisite for every other gain: <strong>reading prices without error</strong>. Replaying a corpus of price lists revealed ten silent '
         "reading errors (an ignored “price per 1,000” basis = a price a thousand times too low; a US-format date = a three-month gap). "
         "Each one now has its own regression test.</p>"),
        ("risques", "Risks & success conditions", "What would make these estimates wrong",
         '<div class="two-col">'
         '<div class="arg-card arg-card--rh"><span class="arg-label">Identified failure conditions</span><ul>'
         "<li><strong>Unreliable ERP volumes</strong>: the weighting collapses (the tool then refuses to quantify).</li>"
         "<li><strong>Unmatched master data</strong>: no comparison possible — the first workstream, in buyer time.</li>"
         "<li><strong>Unfavorable balance of power</strong>: the tool provides the argument, not the leverage.</li>"
         "<li><strong>Alerts not acted upon</strong>: a gap that is detected but never corrected yields nothing.</li></ul></div>"
         '<div class="arg-card arg-card--ok"><span class="arg-label">Deployment plan (6 months, 8 work packages)</span><ul>'
         "<li>L0 scoping and access → L1 ERP connection → L2 master data migration → L3 user acceptance testing on real data.</li>"
         "<li>L4 interface and access profiles → L5 savings and negotiation → L6 industrialization → L7 rollout and training.</li>"
         "<li>Go / no-go milestones: one entity connected (M2), one supplier validated end to end by the buyer (M3).</li>"
         "<li>Functional scope frozen, documentation delivered with each work package.</li></ul></div></div>"),
    ],
    stages=[
        ("Sources", "source", ["Supplier price lists (xlsx, csv, pdf)", "Entity ERPs", "ECB exchange rates"]),
        ("Ingestion", "ingest", ["Template + unique key", "Pre-read report"]),
        ("Normalization", "process", ["Currencies, units", "Item reference masks"]),
        ("Matching", "ml", ["L0 → L2 cascade", "Human review (L3)"]),
        ("Analysis", "process", ["Volume-weighted increase", "Special prices, ERP gaps"]),
        ("Warehouse", "storage", ["PostgreSQL 16 + pgvector", "ui_* views + precalc"]),
        ("Output & AI", "ui", ["FastAPI + React/TS", "AI assistant (vLLM)", "Scorecards + Excel memo"]),
    ],
    edges=[("s0n0", "s1n0", "", False), ("s0n1", "s1n0", "", False), ("s1n0", "s1n1", "", False),
           ("s1n1", "s2n0", "", False), ("s2n0", "s2n1", "", False), ("s2n1", "s3n0", "", False),
           ("s3n0", "s3n1", "doubt", True), ("s3n0", "s4n0", "", False), ("s3n1", "s4n0", "", False),
           ("s4n0", "s4n1", "", False), ("s4n1", "s5n0", "", False), ("s5n0", "s5n1", "", False),
           ("s5n1", "s6n0", "", False), ("s5n1", "s6n1", "", False),
           ("s6n0", "s6n2", "", False)],
    band=("Docker + Caddy HTTPS · 11 RBAC profiles + 2FA · pytest + Vitest tests · GitHub Actions · read-only ERP", "infra"),
    steps=[
        "<strong>Upload</strong> — the file is received as is, fingerprinted and archived; a duplicate is rejected.",
        "<strong>Understand</strong> — template recognized, unique key detected, reading report presented before any calculation.",
        "<strong>Match</strong> — each supplier item is linked to the ERP item through the cascade; the buyer only reviews doubtful cases, once.",
        "<strong>Analyze</strong> — weighted increase, annualized impact, Pareto, discounts, special price caps, ERP application gaps; outliers go to quarantine.",
        "<strong>Negotiate</strong> — one-page memo, Excel support and correction request; every figure points back to its source.",
    ],
    extra_diagrams=[("achats-arch-pipeline", "Data pipeline: from price list file to decisions (PostgreSQL 16 + pgvector)"),
                    ("achats-assistant-arbre", "Decision tree and semantic routing of the AI assistant"),
                    ("achats-arch-deploiement", "Docker deployment, continuous integration and VPS operations"),
                    ("achats-architecture", "Overall architecture and data flows"),
                    ("achats-parcours", "Journey of a price list — and what the tool refuses to do"),
                    ("achats-cascade", "Matching cascade to ERP items")],
    langs=[("Python", 68), ("TypeScript", 22), ("SQL", 7), ("YAML", 3)],
    tags=["Business Analysis", "Procurement", "PostgreSQL", "pgvector", "FastAPI", "React / TypeScript",
          "Private LLM", "vLLM", "Docker", "Python", "rapidfuzz", "pytest", "Vitest", "GitHub Actions"],
    stack=[
        ("Business analysis & steering", "Business rules, business case (6 levers), backlog, UAT, go-to-market", "Formalize and steer end to end"),
        ("Python 3.12+ & pandas", "Reading, normalization, article typing and nightly precalculation engine", "Industrialize business rules"),
        ("PostgreSQL 16 + pgvector", "Analytical warehouse (15M movements, 1M items), Gold layer and ui_* views under contract 3.50, hybrid search", "Scalability, integrity and semantic search"),
        ("FastAPI", "Hardened REST API: HttpOnly sessions, 2FA TOTP, 11 RBAC profiles, typed error catalog", "Access control and front/engine decoupling"),
        ("React · TypeScript · Tailwind", "72-screen web app, 10 languages, Astro Starlight online help", "Modern buyer workstation"),
        ("Private AI assistant (vLLM)", "Private vLLM model or EU-hosted API, isolated relay, meaning-based search, versioned harnesses, AI Act / GDPR", "Query data without exposing prices"),
        ("rapidfuzz & YAML", "L0 → L3 matching cascade, one configuration file per supplier", "Scalability without development"),
        ("Docker · Caddy · VPS", "Containerized HTTPS deployment (app.buyvera.fr), offline kit, backups & rollback", "Reliable, reversible operations"),
        ("pytest · Vitest · Evidently · CI", "Automated engine, API and frontend tests, GitHub Actions CI (ruff), IAOps monitoring (B-288)", "Reliable figures and models"),
    ],
    matrix=dict(ci="y", tests="y", docker="y", orch="y", tracking="y", monitoring="y", serving="y", deploy="y", iac="p"),
    matrix_notes=dict(ci="Python 3.12 / 3.13, ruff; Vitest + TypeScript build", tests="Engine, API, frontend and scorecard tests (pytest, Vitest) + AI benches",
                      docker="Full Docker Compose stack (PostgreSQL+pgvector, engine, API, React, Caddy) + offline kit", orch="Nightly precalculations (calc_* / ui_*), nightly GDPR purge, replayable campaigns",
                      tracking="AI model registry (AI Act / GDPR), versioned evaluation harnesses", monitoring="IAOps monitoring (B-288): CPU/RAM/SQL, Evidently reports, GDPR-anonymized access log",
                      serving="FastAPI API + React/TS app (72 screens, 10 languages) + private AI assistant (vLLM)",
                      deploy="Live on VPS (app.buyvera.fr, v0.1.117, fictitious demo data), verified backups and scripted rollback",
                      iac="Install scripts, multi-environment compose and offline kit versioned"),
    snippets=[
        ("tarifs/rattachement.py — L3 level of the cascade: fuzzy matching with stated reasons",
         '''# L3 — fuzzy matching (RG-07). `score_cutoff`: rapidfuzz drops candidates below the display
# threshold early; same result as filtering afterwards, with far less work.
choix = process.extract(refnorm, idx["cles"], scorer=fuzz.ratio, limit=int(s["nb_candidats"]) + 1,
                        score_cutoff=float(s.get("seuil_candidat_min", 0)))
cands = [{"reference_erp": par_norm[c], "score": round(sc, 1),
          "rapproche": f"{sc:.0f}% similarity on the normalized reference",
          "separe": f"{refnorm} ≠ {c}"} for c, sc, _ in choix if sc >= s.get("seuil_candidat_min", 0)]'''),
    ],
    limits=[
        "Encryption at rest (LUKS2) and signed identity planned before the first client production rollout.",
        "Rolling out draggable UX blocks to secondary screens and corporate directory integration still in the backlog.",
        "Gains remain estimates until the first campaign on real data has taken place — the measurement method is ready.",
        "Model-generated data (translations, item typing) is never marked valid without proof (IATE / Wikidata sources, < 5% error threshold, user correction).",
        "Critical review of business rules completed: critical defects identified (price tiers, discounts, encodings) and fixed one by one, each with a dedicated test.",
    ],
)
