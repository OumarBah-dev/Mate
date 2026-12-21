# Mate — Cahier des charges

> **Mate** : l'assistant IA qui suit le dossier des étudiants étrangers en France.
> Version du document : 1.0 — décembre 2026 · Auteur : Oumar Bah

---

## 1. Contexte

Un étudiant étranger qui arrive en France doit gérer en même temps de nombreuses démarches :
titre de séjour, logement, aide au logement (CAF), CROUS, job étudiant, stage, puis recherche
d'emploi après le diplôme.

Les problèmes rencontrés :

- les informations sont **éparpillées** entre plusieurs sites (service-public.fr, ANEF, préfecture, CAF, CROUS, Campus France, université) ;
- les **délais sont stricts**, et une date oubliée peut bloquer un dossier ;
- un **détail sur un document** (date, signature, nom) suffit à faire refuser une demande ;
- les règles **changent selon la situation** de l'étudiant et parfois selon le **département**.

Une IA généraliste (ChatGPT, Claude…) peut répondre à une question, mais elle ne suit pas le
dossier de l'étudiant, ne connaît pas les pratiques locales, ne vérifie pas les documents selon
les exigences de la démarche et ne garantit pas que ses réponses sont à jour.

## 2. Objectifs

1. **Suivre le dossier** de chaque étudiant et répondre selon **sa** situation.
2. **Prévenir avant** les échéances, sans que l'étudiant ait à demander.
3. **Vérifier les documents** selon la liste exacte de chaque démarche.
4. Répondre aux questions **uniquement à partir de sources officielles**, toujours **citées**.
5. Accompagner l'étudiant dans sa **vie professionnelle** : job étudiant, stage, alternance, emploi après le diplôme.
6. **Prouver** la fiabilité de l'appli par une évaluation chiffrée.

### Ce que Mate ne fait pas

- Mate **ne rédige pas** de lettre de motivation à la place de l'étudiant : il l'aide à se préparer.
- Mate **ne remplace pas** la préfecture ni un juriste : pour les cas complexes, il oriente vers eux.
- Mate **ne dépose aucune demande** à la place de l'étudiant.

## 3. Utilisateurs cibles

| Persona | Situation | Besoin principal |
|---|---|---|
| **Awa**, 22 ans, Master 1 à Toulouse | Premier renouvellement de titre de séjour, job étudiant de 15 h/semaine | Ne rater aucune échéance, ne pas dépasser la limite d'heures |
| **Karim**, 19 ans, Licence 1 à Caen | Vient d'arriver, cherche un logement | Comprendre les démarches d'arrivée (CAF, CROUS, assurance) |
| **Lina**, 24 ans, Master 2 | Fin d'études, cherche un emploi | Comprendre le titre de séjour après le diplôme et le changement de statut |

Priorité de la V1 : les étudiants de **Toulouse** et de **Caen**.

## 4. Périmètre par version

| Version | Contenu | Échéance visée |
|---|---|---|
| **V1 (MVP)** | Dossier, échéances et rappels, vérification de documents, agent Titre de séjour, agent Emploi (job étudiant + stage), questions libres avec sources | Fin mars 2027 |
| **V2** | Agent Logement & CAF, alternance, emploi après le diplôme, plus de villes, entretien blanc | Été 2027 |
| **V3** | Accès par WhatsApp, messages vocaux, nouvelles langues (wolof, pular) | 2027-2028 |

Langues : **français et anglais** dès la V1.

## 5. Fonctionnalités détaillées

Chaque fonctionnalité est décrite par des **user stories** (« En tant que… je veux… afin de… »)
et des **critères d'acceptation** (ce qu'il faut pour la considérer comme terminée).

### F1 — Mon dossier

- *En tant qu'étudiant, je veux renseigner une seule fois ma situation, afin que Mate me réponde selon mon cas.*

Champs du dossier :
ville et adresse, université, formation et année, type et **date d'expiration du titre de séjour**,
job étudiant (heures par semaine), langue préférée.

Critères d'acceptation :
- [ ] Un questionnaire guidé à la première connexion (moins de 2 minutes).
- [ ] Le département est déduit automatiquement de l'adresse (voir F7).
- [ ] L'étudiant peut modifier ou **supprimer** son dossier à tout moment.
- [ ] Seules les données nécessaires sont demandées (pas de numéro de passeport, par exemple).

### F2 — Mes échéances et rappels

- *En tant qu'étudiant, je veux être prévenu avant chaque échéance, afin de ne jamais être en retard.*

Critères d'acceptation :
- [ ] Un calendrier personnel est généré à partir du dossier (renouvellement du titre, documents à préparer…).
- [ ] Les règles de calcul des dates sont stockées dans une **base de règles**, pas dans le prompt du modèle.
- [ ] Une notification est envoyée automatiquement (par exemple 3 mois avant l'expiration du titre), puis des relances.
- [ ] Chaque échéance renvoie vers la démarche officielle correspondante.

### F3 — Vérification des documents

- *En tant qu'étudiant, je veux que Mate vérifie mes documents, afin d'éviter un refus de dossier.*

Critères d'acceptation :
- [ ] Pour chaque démarche, une **liste de documents** issue des sources officielles, avec l'état de chacun (prêt / à vérifier / manquant).
- [ ] L'étudiant envoie une photo ou un PDF ; Mate en extrait les informations utiles (type, nom, adresse, date, signature).
- [ ] Mate compare le document aux règles de la démarche (exemple : justificatif de domicile de moins de 3 mois, signature présente, nom identique au dossier).
- [ ] Le résultat indique clairement ce qui est conforme et ce qui pose problème, avec un conseil concret.
- [ ] Les fichiers envoyés sont **supprimés après analyse** (seul le résultat est conservé).

### F4 — Questions libres avec sources

- *En tant qu'étudiant, je veux poser une question en langage courant et obtenir une réponse fiable.*

Critères d'acceptation :
- [ ] La question est envoyée au bon agent par l'agent routeur.
- [ ] La réponse s'appuie **uniquement** sur la base de sources officielles (RAG) et sur le dossier.
- [ ] Chaque réponse **cite au moins une source** avec son lien.
- [ ] Si aucune source fiable n'est trouvée, Mate le dit et oriente vers le bon service, **sans inventer**.

### F5 — Compteur d'heures de travail

- *En tant qu'étudiant avec un job, je veux suivre mes heures, afin de ne pas dépasser la limite autorisée.*

Critères d'acceptation :
- [ ] Saisie mensuelle des heures, ou ajout d'une fiche de paie.
- [ ] Calcul du total sur l'année et comparaison avec la limite légale (964 h par an pour un titre étudiant, à vérifier dans les sources).
- [ ] Alerte anticipée : « À ce rythme, tu atteindras la limite dans X semaines. »

### F6 — Agent Emploi

- *En tant qu'étudiant, je veux être aidé pour trouver et préparer un job, un stage, une alternance ou un emploi.*

| Situation | Ce que fait Mate | Version |
|---|---|---|
| Job étudiant | Vérifie la compatibilité avec la limite d'heures | V1 |
| Stage | Score d'adéquation CV / offre, compétences manquantes, rappel de la convention de stage | V1 |
| Alternance | Explique les règles propres aux étudiants étrangers (autorisation de travail) | V2 |
| Après le diplôme | Titre de séjour pour la recherche d'emploi, changement de statut | V2 |
| Entretien blanc | Simulation d'entretien avec retours | V2 |

Critères d'acceptation (V1) :
- [ ] Le CV est accepté en PDF ou par saisie guidée.
- [ ] Le score d'adéquation est expliqué (points forts, points à travailler).
- [ ] Un plan d'apprentissage est proposé pour les compétences manquantes.
- [ ] **Aucune lettre de motivation n'est générée.**

### F7 — Localisation des services

- *En tant qu'étudiant, je veux connaître les bons interlocuteurs selon mon adresse.*

Critères d'acceptation :
- [ ] Adresse → département grâce à l'**API Adresse** (adresse.data.gouv.fr).
- [ ] Département → préfecture, CAF et CROUS compétents grâce à l'**API Annuaire de l'administration** (service-public.fr).
- [ ] En cas de déménagement, Mate met à jour les interlocuteurs et **rappelle de déclarer le changement d'adresse**.
- [ ] Les infos de terrain (délais, pratiques locales) sont rangées par département.

## 6. Architecture

```
Étudiant (appli web)
      │
      ▼
API backend (FastAPI)
      │
      ▼
Agent routeur (LangGraph) ── lit le dossier de l'étudiant
      │
      ├── Agent Titre de séjour
      ├── Agent Documents
      ├── Agent Emploi
      ├── Agent Logement & CAF (V2)
      │
      ├──► RAG : base de sources officielles (PostgreSQL + pgvector)
      └──► Outils via MCP : lecture de documents, calendrier et rappels,
                             calcul d'heures, API Adresse, API Annuaire
      │
      ▼
Réponse personnalisée + sources
```

### Rôle des composants

- **Agent routeur** : comprend la demande et l'envoie au bon agent spécialisé.
- **Agents spécialisés** : chacun a un rôle précis, ses propres consignes et ses outils.
- **RAG** : retrouve les passages pertinents dans les sources officielles pour fonder la réponse.
- **Outils (MCP)** : permettent aux agents d'agir (lire un document, créer un rappel, calculer).
- **Base de règles** : dates limites, listes de documents, limites d'heures. Les règles sont **versionnées** et datées pour être mises à jour facilement.

## 7. Choix techniques

| Couche | Technologie | Raison |
|---|---|---|
| Interface web | Next.js (React, TypeScript) | Déjà maîtrisé (NoyaawiCash) |
| Backend | Python, FastAPI | Écosystème IA en Python |
| Orchestration des agents | LangGraph, LangChain | Agents, état, graphes de décision |
| Modèle de langage | API d'un modèle frontière (à choisir) | Qualité des réponses en français |
| Base de données | PostgreSQL + pgvector | Données du dossier + recherche vectorielle au même endroit |
| Lecture de documents | Modèle de vision ou OCR | Extraire date, nom, signature |
| Rappels | Tâches planifiées (scheduler) + e-mail / notifications | Prévenir sans action de l'étudiant |
| Conteneurs | Docker, Docker Compose | Environnement reproductible |
| CI/CD | GitHub Actions | Tests automatiques à chaque push |
| Tests | pytest | Tests unitaires et d'intégration |

## 8. Modèle de données (simplifié)

- **Etudiant** : id, langue, ville, département, université, formation, date de création
- **TitreSejour** : type, date d'expiration
- **Echeance** : id, étudiant, intitulé, date, statut, source
- **Document** : id, étudiant, démarche, type, statut (prêt / à vérifier / manquant), résultat de vérification
- **HeuresTravail** : étudiant, mois, heures
- **Regle** : id, démarche, contenu, source, date de vérification
- **Source** : url, titre, organisme, date de dernière mise à jour

## 9. Sources officielles (base du RAG)

- service-public.fr (fiches étrangers, logement, travail)
- ANEF (administration-etrangers-en-france.interieur.gouv.fr)
- Sites des préfectures concernées (Haute-Garonne, Calvados en V1)
- caf.fr
- etudiant.gouv.fr et sites des CROUS
- Campus France

Règles :
- chaque source est **datée** et **revérifiée régulièrement** (par exemple chaque mois) ;
- une page qui change déclenche la mise à jour des règles concernées.

## 10. Sécurité et RGPD

Les données traitées sont sensibles (situation de séjour, adresse, documents).

- [ ] Collecte **minimale** : uniquement ce qui sert à une fonctionnalité.
- [ ] Données **chiffrées** au repos et en transit (HTTPS).
- [ ] Documents envoyés **supprimés après analyse**.
- [ ] Suppression complète du compte en un clic.
- [ ] Pas d'utilisation des données pour entraîner des modèles.
- [ ] Clés d'API et secrets **jamais** dans le code (variables d'environnement, `.env` dans `.gitignore`).
- [ ] Mention claire : Mate est un outil d'aide, pas un conseil juridique.

## 11. Exigences non fonctionnelles

- **Fiabilité** : aucune réponse sans source ; en cas de doute, orientation vers le service officiel.
- **Performance** : réponse en moins de 10 secondes dans la plupart des cas.
- **Accessibilité** : interface utilisable sur téléphone en priorité (mobile first), textes simples.
- **Maintenabilité** : code testé, documenté, règles et sources séparées du code.

## 12. Évaluation

Objectif : **prouver** que Mate est plus fiable qu'un assistant généraliste sur ce domaine.

1. Constituer un jeu de **50 vraies questions** d'étudiants étrangers.
2. Rédiger les **bonnes réponses vérifiées** sur les sites officiels.
3. Poser les questions à Mate et à un assistant généraliste.
4. Mesurer :
   - le taux de **réponses correctes** ;
   - le taux de réponses **avec une source valide** ;
   - le taux de **réponses inventées** (hallucinations) ;
   - le **temps de réponse**.
5. Publier les résultats dans le README.

Pour la vérification de documents : un jeu de documents de test (fictifs) conformes et non conformes,
avec le taux de problèmes correctement détectés.

## 13. Design

| Rôle | Couleur | Code |
|---|---|---|
| Fond sombre | Bleu nuit | `#0E2A33` |
| Couleur principale | Vert sarcelle | `#0F6B6B` |
| Accent | Orange doré | `#F2A541` |
| Fond de l'appli | Crème | `#F4EFE6` |
| Cartes | Blanc | `#FFFFFF` |
| Texte principal | Bleu très foncé | `#10242B` |
| Texte secondaire | Gris | `#6B7A7A` |
| Succès | Vert | `#2E8B57` |
| Alerte | Rouge | `#C0392B` |

- Police : **DM Sans** (Google Fonts).
- Coins arrondis (20 à 30 px), ombres légères.
- Logo : un « M » bleu nuit dans un carré orange arrondi.
- Navigation par onglets : **Discuter · Mon dossier · Échéances · Documents**.

## 14. Planning de la V1 (sprints de 2 semaines)

| Sprint | Période | Contenu |
|---|---|---|
| 0 | Déc. 2026 | Cahier des charges, maquette, dépôt GitHub, environnement Docker |
| 1 | Janv. 2027 (1-2) | Backend FastAPI, base PostgreSQL, F1 Mon dossier |
| 2 | Janv. 2027 (3-4) | Base de sources + RAG, F4 questions avec sources |
| 3 | Févr. 2027 (1-2) | Agent routeur LangGraph, agent Titre de séjour, F2 échéances et rappels |
| 4 | Févr. 2027 (3-4) | F3 vérification de documents, F7 localisation |
| 5 | Mars 2027 (1-2) | F5 compteur d'heures, F6 agent Emploi (job + stage) |
| 6 | Mars 2027 (3-4) | Évaluation sur 50 questions, corrections, démo, README |

## 15. Organisation du dépôt GitHub

```
mate/
├── README.md
├── CAHIER_DES_CHARGES.md
├── docs/            # maquettes, schémas, résultats d'évaluation
├── backend/         # FastAPI, agents LangGraph, outils MCP
│   ├── agents/
│   ├── rag/
│   ├── tools/
│   ├── rules/       # règles des démarches (versionnées)
│   └── tests/
├── frontend/        # Next.js
├── evaluation/      # jeu de 50 questions et scripts de mesure
├── docker-compose.yml
└── .env.example     # modèle des variables (sans vraies clés)
```

## 16. Risques et parades

| Risque | Parade |
|---|---|
| Règles qui changent | Sources datées, revérification régulière, règles séparées du code |
| Réponse fausse sur un titre de séjour | Réponses uniquement sourcées, orientation vers la préfecture en cas de doute |
| Fuite de données sensibles | Collecte minimale, chiffrement, suppression des documents |
| Coût des appels au modèle | Cache des réponses fréquentes, modèle plus léger pour le routeur |
| Manque de temps (cours, stage) | Périmètre V1 réduit, sprints courts |

## 17. Glossaire

- **ANEF** : site officiel pour les démarches des étrangers en France (titre de séjour).
- **RAG** : génération augmentée par récupération ; le modèle répond à partir de documents retrouvés dans une base.
- **Agent** : programme basé sur un LLM qui a un rôle, des consignes et des outils.
- **MCP** : protocole qui permet de connecter des outils et des sources à un agent.
- **LangGraph** : bibliothèque pour organiser plusieurs agents et leurs échanges sous forme de graphe.
- **MVP** : première version minimale mais utilisable du produit.
