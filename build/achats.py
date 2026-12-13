"""Purchasing analytics project, written from a business-analyst angle (anonymised: no company, supplier, site or amount)."""

LEVERS = [
    ("G1", "Négocier sur la hausse <strong>pondérée par les volumes</strong>, pas sur la moyenne affichée", "0,3 à 0,8 pt de hausse évité sur la dépense en révision", "Argument chiffré, référence par référence"),
    ("G2", "Faire payer le <strong>prix convenu</strong> : écart entre prix payé dans l'ERP et prix dû", "0,10 à 0,50 % de la dépense", "Sépare le simple retard d'application de l'écart réellement inexpliqué"),
    ("G3", "Aligner les entités sur le <strong>meilleur prix du groupe</strong>", "30 à 50 % de l'écart entre sites", "Jamais de prix à 0 € quand une donnée manque"),
    ("G4", "Faire respecter les <strong>prix spéciaux</strong> : plafonds de hausse, engagements de volume, accords non déclarés", "0,5 à 1,5 % de la dépense concernée", "Phrase de négociation rédigée avec sa source"),
    ("G5", "Rendre du <strong>temps à l'acheteur</strong>", "1,5 à 3 jours par révision tarifaire", "Temps réinvesti dans la négociation, pas dans la recopie"),
    ("G6", "<strong>Acheter avant la hausse</strong> jusqu'au point où le stock coûte plus qu'il ne rapporte", "bénéfice ∝ hausse² / coût de possession", "Plafonné par la péremption et les règles de provision"),
]
lever_rows = "".join(f"<tr><td>{c}</td><td>{l}</td><td>{o}</td><td>{n}</td></tr>" for c, l, o, n in LEVERS)

STAKEHOLDERS = [
    ("Acheteur", "Négocier vite, avec des chiffres incontestables", "Dossier de négociation, mémo d'une page, file d'arbitrage triée par enjeu"),
    ("Référent achats / responsable produit", "Arbitrer seuils, règles et priorités", "Règles en configuration, journal des décisions"),
    ("Direction achats", "Piloter la performance fournisseurs et les économies", "Scorecards trimestrielles, Board consolidé, économies constatées"),
    ("Contrôle de gestion", "Fiabilité des chiffres", "Chaque montant traçable jusqu'à sa source ; aucune valeur devinée"),
    ("DSI", "Sécurité, exploitation, coût", "Lecture seule sur les ERP, habilitations par profil, sauvegardes, mises à jour sans perte"),
]
stake_rows = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in STAKEHOLDERS)

ACHATS = dict(
    slug="achats-negociation",
    short="Buyvera — négociation achats",
    kicker="Projet phare · Produit commercialisable · Chef de projet",
    badge="PROJET EN COURS · CHEF DE PROJET DE BOUT EN BOUT",
    title="Plateforme d'aide à la négociation achats",
    title_html='Chef de projet achats : transformer chaque hausse tarifaire en <span class="highlight">argument chiffré</span>',
    lead="Projet réel, en cours dans une direction Achats industrielle. Je <strong>pilote le projet de bout en bout</strong> : "
         "cadrage et analyse métier, business case, cahier des charges, architecture, développement (moteur Python / PostgreSQL 16 + pgvector, "
         "API FastAPI, application React / TypeScript, assistant LLM local), recette avec les acheteurs, déploiement Docker sur VPS — et sa mise en marché.",
    kpis=[("≈ 1 %", "de la dépense suivie (gain central)"), ("3.49", "contrat d'interface (schéma 45)"), ("≈ 290", "éléments de backlog suivis"),
          ("≈ 14 800", "tests automatisés"), ("72", "écrans · 10 langues")],
    links=[("Site commercial (Buyvera)", "https://buyvera.fr/", True),
           ("Présentation commerciale", "/presentations/plateforme-tarifs.html", False),
           ("Présentation technique", "/presentations/hausses-tarifaires.html", False)],
    context=[
        "<strong>Ce projet existe et il est en cours.</strong> Je le gère de bout en bout, de l'expression du besoin "
        "à la mise en production (<code>app.buyvera.fr</code>) et à la présentation commerciale. <em>Présentation anonymisée : aucune entreprise, aucun fournisseur, aucun site ni aucun montant réel ; "
        "les exemples chiffrés viennent du jeu de démonstration, entièrement fictif. Code non public.</em>",
        "Une direction Achats reçoit chaque année des dizaines de révisions tarifaires, dans tous les formats (Excel, CSV, PDF). "
        "Aujourd'hui, l'acheteur passe <strong>1 à 3 jours par révision</strong> à remettre le fichier au format, rapprocher les références "
        "de l'ERP et chiffrer l'impact — et négocie souvent sur la hausse <em>affichée</em> par le fournisseur.",
        "Le projet outille deux processus : l'analyse des <strong>tarifs fournisseurs</strong> (de la réception au dossier de négociation, "
        "avec fiches 360°, meilleur prix du groupe, intercompagnie et assistant IA) "
        "et les <strong>scorecards fournisseurs</strong> trimestrielles (fin de la ressaisie, l'acheteur ne garde que le jugement).",
    ],
    rh=[
        "<strong>Chef de projet de bout en bout</strong> sur un projet réel : besoins, cahier des charges, architecture, développement full-stack & IA, recette, déploiement, commercialisation.",
        "<strong>Business case chiffré</strong> en trois scénarios (bas / central / haut) : de 0,5 % à 2,3 % de la dépense suivie, retour dès le premier trimestre.",
        "Conditions d'échec écrites noir sur blanc : volumes non fiables, référentiel non rattaché, rapport de force défavorable, alertes non suivies.",
        "Organisation proposée : équipe de 8 personnes, dont <strong>deux profils métier</strong> jugés indispensables au succès.",
    ],
    tech=[
        "Architecture 3 couches en conteneurs Docker + Caddy HTTPS : <strong>React / TypeScript</strong> (72 écrans, 10 langues) → <strong>FastAPI</strong> (sessions HttpOnly, 2FA TOTP, 11 profils RBAC) → <strong>moteur Python 3.12+</strong> → <strong>PostgreSQL 16 + pgvector</strong> (testé sur 15 M mouvements, 1 M références).",
        "<strong>Cascade de rattachement</strong> L0 exact → L1 règles → L2 approché (rapidfuzz) → L3 arbitrage humain, référentiel versionné en ajout seul et annulable ; ajout d'un fournisseur par configuration YAML.",
        "<strong>Assistant LLM local déconnectable</strong> (100 % <strong>vLLM</strong> : <code>Qwen2.5-14B-Instruct-AWQ</code> + <code>Qwen3-Embedding-4B</code> derrière un routeur interne, relais API sans réseau extérieur pour le moteur) : recherche hybride pgvector + tsvector en 10 langues, routeur sémantique appris (98,7 % en validation), conformité AI Act / RGPD, <strong>aucun prix envoyé au modèle</strong>.",
        "Qualité : ≈ 14 800 tests automatisés (≈ 9 430 moteur pytest, ≈ 3 750 API pytest, ≈ 1 510 front Vitest, ≈ 125 scorecards), bancs d'évaluation IA (200/200 questions, 2 019/2 019 tours), CI GitHub Actions + ruff, supervision IAOps / Evidently.",
        "Principe directeur : ce que le moteur ne sait pas lire reste <strong>vide avec son motif</strong> — jamais zéro, jamais deviné ; le navigateur n'envoie jamais de SQL et Buyvera n'écrit jamais dans l'ERP.",
    ],
    custom_sections=[
        ("nouveautes", "Dernières livraisons", "Contrat 3.40 → 3.49 (v0.1.102 sur VPS) : refonte complète & IA locale",
         '<p style="margin-bottom:1.5rem">Le projet a franchi un cap majeur fin 2026 : migration complète vers PostgreSQL 16 + pgvector, '
         "nouvelle application web React + FastAPI (retrait de DuckDB et R/Shiny), déploiement Docker sur VPS et mise en service de l'assistant LLM local.</p>"
         '<div class="three-col" style="margin-bottom:1.2rem">'
         '<div class="arg-card arg-card--tech"><span class="arg-label">Architecture PostgreSQL + React + FastAPI</span><ul>'
         "<li><strong>Migration PostgreSQL 16 + pgvector</strong> (schéma 45) : base de test volumétrique de 11 Go (15,25 M mouvements, ~1 M références, cache hit 98,3 %).</li>"
         "<li><strong>Nouvelle interface React / TypeScript / Tailwind</strong> : 72 écrans regroupés en 6 menus métier, <strong>10 langues</strong> (FR, EN, DE, NL, PL, IT, ES, PT, JA, ZH), aide en ligne interactive (Astro Starlight).</li>"
         "<li><strong>API FastAPI durcie</strong> : sessions HttpOnly, second facteur TOTP, <strong>11 profils RBAC</strong> avec portée fournisseur / entité, catalogue unique d'erreurs typées avec référence d'incident (B-293).</li>"
         "<li><strong>Déploiement Docker + Caddy HTTPS</strong> (v0.1.102 en ligne) et kit d'installation hors ligne (image PostgreSQL + pgvector exportée).</li></ul></div>"
         '<div class="arg-card arg-card--tech"><span class="arg-label">Assistant LLM local & recherche hybride</span><ul>'
         "<li><strong>Inférence privée 100 % vLLM</strong> : deux instances systemd (<code>Qwen2.5-14B-Instruct-AWQ</code> chat + <code>Qwen3-Embedding-4B</code> vecteurs 4 bits) unifiées par un routeur interne ; relais via l'API (le moteur reste isolé du réseau extérieur), zéro prix envoyé au modèle, registre AI Act / RGPD.</li>"
         "<li><strong>Recherche hybride pgvector + tsvector</strong> : 321 synonymes métier, recherche multilingue sur tout le catalogue maître, stock et fournisseurs par entité.</li>"
         "<li><strong>Routeur sémantique appris</strong> (<code>qwen3-embedding:4b</code>, 9 branches, 98,7 % en validation) : réduit fortement les appels LLM sans régression.</li>"
         "<li><strong>Harnais d'évaluation versionnés</strong> : banc 200/200 questions, banc conversationnel multi-tours (2 019/2 019 tours), banc 2 000 questions et banc du type d'article.</li></ul></div>"
         '<div class="arg-card arg-card--ok"><span class="arg-label">Base articles, types & performances</span><ul>'
         "<li><strong>Base articles & type d'article</strong> (contrats 3.48–3.49) : synthèse unifiée du catalogue maître (<code>ui_base_articles</code>), typage automatique de <strong>941 110 / 999 868 références (94,1 %)</strong> en 539 types.</li>"
         "<li><strong>Précalculs nocturnes</strong> (<code>calc_*</code> / <code>ui_*</code>) : opportunités et alertes intercompagnie servies en <strong>64 ms</strong> (1 200 lignes) ; variations indexées (15 s → 31 ms).</li>"
         "<li><strong>Supervision IAOps (B-288)</strong> : suivi CPU/RAM/disque, charge SQL, rapports Evidently, logs anonymisés RGPD (<code>/24</code>, <code>/48</code>).</li>"
         "<li><strong>Pilotage enrichi</strong> : fiches 360° fournisseur et article, meilleur prix du groupe, intercompagnie, accords annuels, équivalences fabricants, contre-propositions.</li></ul></div></div>"
         '<div class="three-col">'
         '<div class="arg-card arg-card--rh"><span class="arg-label">Gouvernance & qualité des données</span><ul>'
         "<li><strong>Traductions sourcées</strong> : validation contre IATE et Wikidata, rejet automatique hors langue / hors sens, correction utilisateur en usage.</li>"
         "<li><strong>Sécurité vérifiée</strong> : audits de sécurité, d'écritures concurrentes et de conformité RGPD / AI Act datés et suivis.</li>"
         "<li><strong>Tarifs PDF à tableaux</strong>, clés strictes, détection d'anomalies et quarantaine : zéro fusion silencieuse.</li></ul></div>"
         '<div class="arg-card arg-card--ok"><span class="arg-label">Exploitation & fiabilité</span><ul>'
         "<li><strong>Déploiements réversibles</strong> : sauvegarde vérifiée avant chaque montée de version, retour arrière en une commande, <code>verifier.sh</code> post-déploiement.</li>"
         "<li><strong>Règle d'or</strong> : aucune mise en ligne tant que la suite API et le banc 200 questions ne sont pas verts.</li>"
         "<li><strong>Purge RGPD nocturne</strong> automatisée et contrôlée.</li></ul></div>"
         '<div class="arg-card arg-card--rh"><span class="arg-label">Chantiers en cours</span><ul>'
         "<li><strong>Chiffrement au repos</strong> (LUKS2) et identité signée avant mise en production client.</li>"
         "<li><strong>UX dynamique</strong> : généralisation des blocs déplaçables sur les écrans secondaires.</li>"
         "<li><strong>Nouvelles fonctions métier</strong> : baisses de volume, transferts, demandes de prix spéciaux, visites fournisseurs.</li>"
         "<li><em>Les limites et chantiers ouverts sont nommés et suivis au backlog : c'est la règle du projet.</em></li></ul></div></div>"),
        ("presentations", "Mise en marché", "Site commercial et présentations du projet",
         '<p style="margin-bottom:1.5rem">Le produit a son <strong>site commercial bilingue</strong> (Astro, marque Buyvera — buyvera.fr) et deux supports '
         "que j'ai conçus et présentés : l'un pour <strong>vendre</strong>, l'autre pour <strong>obtenir une décision</strong> de la direction.</p>"
         '<a class="deck-card" href="https://buyvera.fr/" style="margin-bottom:1.5rem"><img src="/presentations/buyvera-home.webp" alt="Page d\'accueil du site commercial Buyvera" loading="lazy" width="1600" height="900">'
         '<div><span class="project-tag" style="color:var(--accent-warm)">Site commercial · FR / EN · 33 pages</span>'
         "<h3>Buyvera — chaque rachat apporte ses prix, gardez les meilleurs</h3>"
         "<p>Site statique Astro : animations accessibles (pause, clavier, sans JS), aucun script en ligne, données d'exemple fictives, "
         "rien promis qui ne soit livré.</p></div></a>"
         '<div class="deck-cards">'
         '<a class="deck-card" href="/presentations/plateforme-tarifs.html"><img src="/presentations/plateforme-tarifs/01.webp" alt="Première slide de la présentation commerciale" loading="lazy" width="1600" height="900">'
         '<div><span class="project-tag" style="color:var(--accent-warm)">Présentation commerciale (oct. 2026) · 38 slides</span>'
         "<h3>Plateforme tarifs — entrer en négociation en sachant</h3><p>Support v1 (oct. 2026) : enjeux, six chapitres fonctionnels, différenciation, limites assumées. Encart de mise à jour déc. 2026 intégré.</p></div></a>"
         '<a class="deck-card" href="/presentations/hausses-tarifaires.html"><img src="/presentations/hausses-tarifaires/01.webp" alt="Première slide de la présentation technique" loading="lazy" width="1600" height="900">'
         '<div><span class="project-tag" style="color:var(--accent-warm)">Présentation technique (oct. 2026) · 21 slides</span>'
         "<h3>Hausses tarifaires — le socle est construit</h3><p>Note de décision v1 (oct. 2026) : constat, chaîne, calculs, chiffrage, risques. Encart de mise à jour déc. 2026 intégré.</p></div></a>"
         "</div>"),
        ("mon-role", "Mon rôle", "Je gère le projet complet",
         '<div class="three-col">'
         '<div class="arg-card arg-card--rh"><span class="arg-label">Cadrage & analyse métier</span><ul>'
         "<li><strong>Recueil des besoins</strong> auprès des acheteurs et de la direction Achats ; cartographie du processus actuel et cible.</li>"
         "<li><strong>24 règles de gestion</strong> formalisées (RG-xx), avec leurs cas limites, puis une revue critique complète des règles.</li>"
         "<li><strong>Cahier des charges</strong> versionné (v3) et <strong>traçabilité des exigences</strong> jusqu'aux tests.</li>"
         "<li><strong>Business case</strong> : 6 leviers chiffrés en 3 scénarios, conditions d'échec explicites.</li></ul></div>"
         '<div class="arg-card arg-card--ok"><span class="arg-label">Pilotage & suivi</span><ul>'
         "<li><strong>Backlog de ≈ 290 éléments</strong> décrits assez précisément pour être chiffrés, priorisés avec le référent métier.</li>"
         "<li><strong>Décisions datées</strong> et tracées (périmètre gelé, arbitrages, choix d'architecture).</li>"
         "<li><strong>Contrôles réguliers</strong> de l'avancement et revues de code datées : ce qui est réellement livré, pas ce qui est annoncé.</li>"
         "<li><strong>Recette</strong> sur fichiers réels rejoués, rapport remis à l'acheteur pour validation ; jalons go / no-go.</li>"
         "<li><strong>Pilotage de lots délégués</strong> : chaque lot a sa demande écrite, ses critères d'acceptation et sa grille de contrôle.</li></ul></div>"
         '<div class="arg-card arg-card--tech"><span class="arg-label">Réalisation & mise en marché</span><ul>'
         "<li><strong>Architecture et développement</strong> : moteur Python / PostgreSQL 16 + pgvector, API FastAPI, front React / TypeScript, assistant LLM local, ≈ 14 800 tests, intégration continue.</li>"
         "<li><strong>Déploiement</strong> : conteneurs Docker + Caddy HTTPS sur VPS (<code>app.buyvera.fr</code>), sauvegardes vérifiées, retours arrière scriptés, 11 profils RBAC + 2FA TOTP.</li>"
         "<li><strong>Présentations</strong> commerciale et de décision, conçues et présentées.</li>"
         '<li><strong>Site commercial</strong> bilingue du produit (Astro) : <a href="https://buyvera.fr/" style="color:var(--accent)">le voir →</a></li></ul></div></div>'),
        ("parties-prenantes", "Parties prenantes", "Qui a besoin de quoi",
         '<div class="table-wrap"><table class="stack-table"><thead><tr><th>Acteur</th><th>Besoin</th><th>Réponse apportée</th></tr></thead>'
         f"<tbody>{stake_rows}</tbody></table></div>"),
        ("processus", "Processus as-is / to-be", "Du fichier fournisseur au mémo de négociation",
         '<div class="two-col">'
         '<div class="arg-card arg-card--rh"><span class="arg-label">Aujourd\'hui (as-is)</span><ul>'
         "<li>Mise au format et rapprochement des références à la main : 1 à 2 jours.</li>"
         "<li>Comparaison N-1 / N et chiffrage de l'impact : 0,5 à 1 jour.</li>"
         "<li>Arguments et mémo : 0,5 jour.</li>"
         "<li>Vérification de l'application du prix dans l'ERP : rarement faite.</li>"
         "<li>Négociation sur la hausse moyenne annoncée par le fournisseur.</li></ul></div>"
         '<div class="arg-card arg-card--ok"><span class="arg-label">Cible (to-be)</span><ul>'
         "<li>Dépôt du fichier tel quel ; gabarit reconnu et mémorisé : 30 min.</li>"
         "<li>Rattachement automatique, l'acheteur n'arbitre que les cas douteux.</li>"
         "<li>Hausse pondérée par les volumes, impact annualisé, Pareto : automatique.</li>"
         "<li>Mémo d'une page et support Excel produits : 15 min.</li>"
         "<li>Écarts d'application ERP détectés et chiffrés chaque mois.</li></ul></div></div>"
         '<p style="margin-top:1.5rem">Exemple sur la démonstration (données fictives) : un tarif annoncé à <strong>+4,80 %</strong> '
         "ne pèse que <strong>+2,08 %</strong> une fois pondéré par les volumes et la grille de remise — et l'impact tient dans quelques références.</p>"),
        ("business-case", "Business case", "Six leviers de gain, chiffrés et bornés",
         '<div class="table-wrap"><table class="stack-table"><thead><tr><th>#</th><th>Levier</th><th>Ordre de grandeur</th><th>Ce qui le rend crédible</th></tr></thead>'
         f"<tbody>{lever_rows}</tbody></table></div>"
         '<div class="kpi-row" style="margin-top:1.5rem">'
         '<div class="kpi"><b>0,47 %</b><span>scénario bas</span></div>'
         '<div class="kpi"><b>1,15 %</b><span>scénario central</span></div>'
         '<div class="kpi"><b>2,29 %</b><span>scénario haut</span></div>'
         '<div class="kpi"><b>T1</b><span>retour sur investissement</span></div></div>'
         "<p>Gains exprimés en part de la dépense suivie. Ils séparent toujours le <strong>mesuré</strong> (sur la démonstration) de "
         "l'<strong>estimé</strong> (hypothèses à confirmer sur les données réelles), et la méthode pour remplacer les estimations par les "
         "vrais chiffres dès la première campagne est documentée.</p>"
         '<p>Condition de tous les autres gains : <strong>lire les prix sans erreur</strong>. Le rejeu d\'un corpus de tarifs a révélé dix erreurs '
         "de lecture silencieuses (une base « prix pour 1000 » ignorée = prix mille fois trop bas ; une date américaine = trois mois d'écart). "
         "Chacune a aujourd'hui son test de non-régression.</p>"),
        ("risques", "Risques & conditions de succès", "Ce qui rendrait ces chiffres faux",
         '<div class="two-col">'
         '<div class="arg-card arg-card--rh"><span class="arg-label">Conditions d\'échec identifiées</span><ul>'
         "<li><strong>Volumes ERP non fiables</strong> : la pondération s'effondre (l'outil refuse alors de chiffrer).</li>"
         "<li><strong>Référentiel non rattaché</strong> : pas de comparaison possible — premier chantier, en temps d'acheteur.</li>"
         "<li><strong>Rapport de force défavorable</strong> : l'outil donne l'argument, pas le pouvoir.</li>"
         "<li><strong>Alertes non traitées</strong> : un écart détecté et jamais corrigé ne rapporte rien.</li></ul></div>"
         '<div class="arg-card arg-card--ok"><span class="arg-label">Plan de déploiement (6 mois, 8 lots)</span><ul>'
         "<li>L0 cadrage et accès → L1 raccordement ERP → L2 reprise du référentiel → L3 recette sur données réelles.</li>"
         "<li>L4 interface et habilitations → L5 économies et négociation → L6 industrialisation → L7 déploiement et formation.</li>"
         "<li>Jalons go / no-go : une entité raccordée (M2), un fournisseur de bout en bout validé par l'acheteur (M3).</li>"
         "<li>Périmètre fonctionnel gelé, documentation livrée avec chaque lot.</li></ul></div></div>"),
    ],
    stages=[
        ("Sources", "source", ["Tarifs fournisseurs (xlsx, csv, pdf)", "ERP des entités", "Taux de change BCE"]),
        ("Ingestion", "ingest", ["Gabarit + clé unique", "Compte rendu préalable"]),
        ("Normalisation", "process", ["Devises, unités", "Masques de référence"]),
        ("Rattachement", "ml", ["Cascade L0 → L2", "Arbitrage humain (L3)"]),
        ("Analyse", "process", ["Hausse pondérée volumes", "Prix spéciaux, écarts ERP"]),
        ("Entrepôt", "storage", ["PostgreSQL 16 + pgvector", "Vues ui_* + précalculs"]),
        ("Restitution & IA", "ui", ["API FastAPI + React/TS", "Assistant LLM (vLLM)", "Scorecards + Mémo Excel"]),
    ],
    edges=[("s0n0", "s1n0", "", False), ("s0n1", "s1n0", "", False), ("s1n0", "s1n1", "", False),
           ("s1n1", "s2n0", "", False), ("s2n0", "s2n1", "", False), ("s2n1", "s3n0", "", False),
           ("s3n0", "s3n1", "doute", True), ("s3n0", "s4n0", "", False), ("s3n1", "s4n0", "", False),
           ("s4n0", "s4n1", "", False), ("s4n1", "s5n0", "", False), ("s5n0", "s5n1", "", False),
           ("s5n1", "s6n0", "", False), ("s5n1", "s6n1", "", False),
           ("s6n0", "s6n2", "", False)],
    band=("Docker + Caddy HTTPS · 11 profils RBAC + 2FA · ≈ 14 800 tests (pytest + Vitest) · GitHub Actions · ERP en lecture seule", "infra"),
    steps=[
        "<strong>Déposer</strong> — le fichier est reçu tel quel, empreinté et archivé ; un doublon est refusé.",
        "<strong>Comprendre</strong> — gabarit reconnu, clé unique détectée, compte rendu de lecture présenté avant tout calcul.",
        "<strong>Rattacher</strong> — chaque référence fournisseur est reliée à l'article ERP par la cascade ; l'acheteur n'arbitre que les doutes, une seule fois.",
        "<strong>Analyser</strong> — hausse pondérée, impact annualisé, Pareto, remises, plafonds de prix spéciaux, écarts d'application ERP ; les aberrants partent en quarantaine.",
        "<strong>Négocier</strong> — mémo d'une page, support Excel et demande de reprise ; chaque chiffre renvoie à sa source.",
    ],
    extra_diagrams=[("achats-arch-pipeline", "Pipeline de données : du fichier tarif aux décisions (PostgreSQL 16 + pgvector)"),
                    ("achats-assistant-arbre", "Arbre de décision et routage sémantique de l'assistant LLM local"),
                    ("achats-arch-deploiement", "Déploiement Docker, intégration continue et exploitation VPS"),
                    ("achats-architecture", "Architecture globale et flux de données"),
                    ("achats-parcours", "Parcours d'un tarif — et ce que l'outil refuse de faire"),
                    ("achats-cascade", "Cascade de rattachement aux références ERP")],
    langs=[("Python", 68), ("TypeScript", 22), ("SQL", 7), ("YAML", 3)],
    tags=["Business Analysis", "Achats", "PostgreSQL", "pgvector", "FastAPI", "React / TypeScript",
          "LLM local", "vLLM", "Docker", "Python", "rapidfuzz", "pytest", "Vitest", "GitHub Actions"],
    stack=[
        ("Analyse métier & pilotage", "Règles de gestion, business case (6 leviers), backlog (≈ 290 éléments), recette, mise en marché", "Formaliser et piloter de bout en bout"),
        ("Python 3.12+ & pandas", "Moteur de lecture, normalisation, typage d'articles, précalculs nocturnes", "Industrialiser les règles métier"),
        ("PostgreSQL 16 + pgvector", "Entrepôt analytique (15 M mouvements, 1 M références), vues ui_* sous contrat 3.49, recherche hybride", "Scalabilité, intégrité et recherche sémantique"),
        ("FastAPI", "API REST sécurisée : sessions HttpOnly, 2FA TOTP, 11 profils RBAC, catalogue d'erreurs typées", "Contrôle d'accès et découplage front/moteur"),
        ("React · TypeScript · Tailwind", "Application web 72 écrans, 10 langues, aide en ligne Astro Starlight", "Poste de travail acheteur moderne"),
        ("Assistant LLM local (vLLM)", "Qwen2.5-14B-Instruct-AWQ + Qwen3-Embedding-4B (routeur vLLM, relais isolé), routeur sémantique (98,7 %), harnais versionnés, AI Act / RGPD", "Interroger les données sans exposer les prix"),
        ("rapidfuzz & YAML", "Cascade de rattachement L0 → L3, un fichier de configuration par fournisseur", "Évolutivité sans développement"),
        ("Docker · Caddy · VPS", "Déploiement conteneurisé HTTPS (app.buyvera.fr), kit hors ligne, sauvegardes & rollback", "Exploitation fiable et réversible"),
        ("pytest · Vitest · Evidently · CI", "≈ 14 800 tests automatisés, CI GitHub Actions (ruff), supervision IAOps (B-288)", "Fiabilité des chiffres et des modèles"),
    ],
    matrix=dict(ci="y", tests="y", docker="y", orch="y", tracking="y", monitoring="y", serving="y", deploy="y", iac="p"),
    matrix_notes=dict(ci="Python 3.12 / 3.13, ruff ; Vitest + build TypeScript", tests="≈ 14 800 tests (≈ 9 430 moteur, ≈ 3 750 API, ≈ 1 510 front, ≈ 125 scorecards) + bancs IA",
                      docker="Pile Docker Compose complète (PostgreSQL+pgvector, moteur, API, React, Caddy) + kit hors ligne", orch="Calculs de nuit (calc_* / ui_*), purge RGPD nocturne, campagnes rejouables",
                      tracking="Registre des modèles IA (AI Act / RGPD), harnais d'évaluation versionnés", monitoring="Supervision IAOps (B-288) : CPU/RAM/SQL, rapports Evidently, journal des accès anonymisé RGPD",
                      serving="API FastAPI + application React/TS (72 écrans, 10 langues) + assistant vLLM (Qwen2.5-14B-AWQ + Qwen3-Embedding-4B)",
                      deploy="Déployé en ligne sur VPS (app.buyvera.fr, v0.1.102, démo données fictives), sauvegardes vérifiées et rollback scripté",
                      iac="Scripts d'installation, compose multi-environnements et kit hors ligne versionnés"),
    snippets=[
        ("tarifs/rattachement.py — niveau L3 de la cascade : rapprochement approché motivé",
         '''# L3 — rapprochement approché (RG-07). `score_cutoff` : rapidfuzz abandonne tôt les candidats
# sous le seuil de présentation ; même résultat que le filtre a posteriori, bien moins de travail.
choix = process.extract(refnorm, idx["cles"], scorer=fuzz.ratio, limit=int(s["nb_candidats"]) + 1,
                        score_cutoff=float(s.get("seuil_candidat_min", 0)))
cands = [{"reference_erp": par_norm[c], "score": round(sc, 1),
          "rapproche": f"similarité {sc:.0f} % sur la référence normalisée",
          "separe": f"{refnorm} ≠ {c}"} for c, sc, _ in choix if sc >= s.get("seuil_candidat_min", 0)]'''),
    ],
    limits=[
        "Chiffrement au repos (LUKS2) et identité signée planifiés avant la première mise en production client.",
        "Généralisation des blocs UX déplaçables sur les écrans secondaires et connexion à l'annuaire d'entreprise encore au backlog.",
        "Gains estimés tant que la première campagne sur données réelles n'a pas eu lieu — la méthode de mesure est prête.",
        "Données produites par un modèle (traductions, typage) jamais marquées valides sans preuve (sources IATE / Wikidata, seuil d'erreur < 5 %, correction utilisateur).",
        "Revue critique des règles métier menée : défauts critiques identifiés (paliers, remises, encodages) et corrigés un par un, avec test dédié.",
    ],
)
