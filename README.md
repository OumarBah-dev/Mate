# Mate

Assistant IA pour les étudiants étrangers en France : titre de séjour,
échéances, vérification des documents, réponses sourcées et agent Emploi.
Site web mobile first, utilisable aussi sur ordinateur.

Le détail du projet est dans [CAHIER_DES_CHARGES.md](CAHIER_DES_CHARGES.md).

## Organisation

```
mate/
├── backend/         # FastAPI, agents LangGraph, outils MCP
│   ├── app/         # point d'entrée de l'API (route /health)
│   ├── agents/
│   ├── rag/
│   ├── tools/
│   ├── rules/       # règles des démarches (versionnées)
│   └── tests/
├── frontend/        # Next.js (TypeScript)
├── db/init/         # scripts SQL lancés au premier démarrage (pgvector)
├── docs/            # maquettes, schémas, résultats d'évaluation
├── evaluation/      # jeu de 50 questions et scripts de mesure
├── docker-compose.yml
└── .env.example     # modèle des variables (sans vraies clés)
```

## Démarrer avec Docker

```bash
cp .env.example .env      # puis remplir les valeurs
docker compose up --build
```

- Site : http://localhost:3000
- API : http://localhost:8000/health (documentation : http://localhost:8000/docs)
- PostgreSQL + pgvector : localhost:5432

## Développer sans Docker

Backend :

```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
uvicorn app.main:app --reload
pytest
```

Frontend :

```bash
cd frontend
npm install
npm run dev
```

## Intégration continue

GitHub Actions lance `pytest` côté backend, puis le lint et le build Next.js
côté frontend, à chaque push sur `main` et à chaque pull request.

## Sécurité

Aucune clé dans le code : les secrets vont dans `.env`, qui est ignoré par Git.
Mate est un outil d'aide, pas un conseil juridique.
