# Cheat sheet : Git, Python, Docker, GitHub Actions

Aide-mémoire pour le projet CI/CD. Chaque commande est suivie de ce qu'elle fait.

---

## 1. Git (versionner le code)

| Commande | Ce qu'elle fait |
|---|---|
| `git status` | Montre les fichiers modifiés, ajoutés ou non suivis. À lancer souvent. |
| `git add <fichier>` | Prépare un fichier pour le prochain commit. |
| `git commit -m "message"` | Enregistre les fichiers préparés avec un message. |
| `git push` | Envoie tes commits vers GitHub. |
| `git pull` | Récupère les changements depuis GitHub. |
| `git log --oneline` | Liste les commits de façon compacte. |
| `git diff` | Montre ce qui a changé, ligne par ligne. |
| `git tag v0.1.0` | Crée un tag. Un tag `v*` déclenche la pipeline de production. |
| `git push origin v0.1.0` | Envoie un tag vers GitHub. Les tags ne partent pas avec `git push`. |
| `git restore <fichier>` | Annule les modifications non commitées d'un fichier. |

---

## 2. Python et pytest

| Commande | Ce qu'elle fait |
|---|---|
| `python -m pip install -r requirements.txt` | Installe les dépendances listées dans le fichier. |
| `python -m pytest -v` | Lance les tests avec le détail de chaque test. |
| `python -m pytest -q` | Version courte du résultat. |
| `python app.py` | Lance l'application. C'est bloquant : Ctrl+C pour arrêter. |

Le `-m` indique à Python de lancer un module comme programme. On s'assure ainsi d'utiliser le bon Python et le bon pip.

---

## 3. Docker

| Commande | Ce qu'elle fait |
|---|---|
| `docker build -t cicd .` | Construit une image à partir du Dockerfile du dossier courant (`.`). |
| `docker run -p 5000:5000 cicd` | Lance un conteneur. `-p hôte:conteneur` relie les ports. |
| `docker ps` | Liste les conteneurs en cours d'exécution. |
| `docker images` | Liste les images présentes sur ta machine. |
| `docker pull ghcr.io/...` | Télécharge une image depuis un registre. |

---

## 4. Syntaxe YAML (GitHub Actions)

- **Indentation** : 2 espaces par niveau. Jamais de tabulation. C'est elle qui définit la structure.
- **Liste** : chaque élément commence par un `-`. Chaque étape (`step`) est un élément de liste.
- **`${{ ... }}`** : expression évaluée par GitHub, par exemple `${{ secrets.GOOGLE_CHAT_WEBHOOK }}`.
- **Guillemets** : obligatoires autour d'un motif contenant `*`, comme `"v*"`.
- **`|`** : bloc de texte sur plusieurs lignes, utilisé avec `run: |`.

### Structure d'un workflow

```
workflow
├── name / on           → quand lancer
└── jobs                → quoi faire, en groupes
    └── job             → un groupe, sur une machine
        ├── runs-on     : quelle machine
        ├── needs       : après quel(s) job(s)
        ├── permissions : droits du token
        ├── if          : condition d'exécution
        └── steps       → étapes dans l'ordre
            └── step    → run (commande) ou uses (action toute faite)
```

---

## 5. Bonnes pratiques

- **Commits petits et clairs** : un commit = une intention. Le message dit ce qui a changé et pourquoi.
- **Ne jamais écrire de secret dans le code** : mots de passe, tokens, URL de webhook. Ils vont dans les *secrets* GitHub.
- **Fixer les versions** des actions et des images (`@v5`, `python:3.13-slim`) pour que la pipeline reste reproductible.
- **Lire les logs avant de modifier au hasard** : l'erreur est presque toujours écrite dedans.
- **Tester en local avant de pousser** : `python -m pytest -v` sur ton PC évite beaucoup de pipelines rouges.
- **Un job = un rôle** (`test`, `build`, `notify`) : les erreurs sont plus faciles à localiser.
- **Garder les fichiers générés hors du dépôt** : `__pycache__/`, `.pytest_cache/` (voir `.gitignore`).
