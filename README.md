# CV de BITTI Dedou Romaric

Site vitrine Django présentant le parcours, les compétences, les outils et les coordonnées de Romaric. Le contenu est enregistré dans SQLite et peut être modifié dans l’administration Django.

## Démarrer en local

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Le site est disponible sur `http://127.0.0.1:8000/`. L’administration est sur `http://127.0.0.1:8000/gestion/`.

## Sécurité et mise en production

Le site utilise l’ORM Django, la protection CSRF et les validateurs de mots de passe Django. L’administration exige une connexion et les données ne sont pas modifiables depuis la page publique. Les cookies de session et CSRF deviennent sécurisés dès que le mode production est activé.

Avant le déploiement, définir `DJANGO_DEBUG=false`, `DJANGO_SECRET_KEY` avec une clé secrète générée pour l’environnement, `DJANGO_ALLOWED_HOSTS` et, si nécessaire, `DJANGO_CSRF_TRUSTED_ORIGINS`. En production, servir le site uniquement en HTTPS. Le chemin du fichier SQLite peut être défini par `DJANGO_DATABASE_PATH`.

```bash
python manage.py check --deploy
```

La base SQLite convient à ce site à faible volume. Pour un hébergement avec plusieurs instances ou une forte activité, utiliser une base PostgreSQL managée et des sauvegardes régulières.

## Tests

```bash
python manage.py test
```
