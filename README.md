Commande d'initialisation pour forcer l'utilisation spécifique de la version 3.14 avec votre projet

```bash
uv init . --bare --python 3.14
```

Pour utiliser la version par défaut présent sur la machine

```bash
uv init . --bare
```

Pour vérifier les versions de Python installées et gérées par UV

```bash
uv python list
```

Installer le module Flask avec la commande add

```bash
uv add Flask
```

Cette commande déclenche 3 actions

1. mise à jour du fichier `pyproject.toml`
2. création du fichier `uv.lock`
3. création de l'environnement virtuel `.venv` à la racine du dossier

Démarrer en mode debug l'application Flask

```bash
uv run flask --app newsapi run --debug
```