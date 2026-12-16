# django-api-project

Django REST API project.

Set `DJANGO_SECRET_KEY` to a secure value outside local development; the built-in fallback must not be used in production.

## Tester les produits et l'authentification

Depuis `backend\CanonicdevAPI`, initialisez la base et démarrez l'API :

```powershell
py manage.py migrate
py manage.py createsuperuser
py manage.py runserver
```

Les lectures de produits sont publiques. La création, la modification et la suppression demandent un utilisateur `staff` authentifié qui possède respectivement les permissions Django `add_product`, `change_product` ou `delete_product`. Attribuez ces permissions à l'utilisateur dans l'administration Django (`/admin/`).

Dans un deuxième terminal, placez-vous à la racine du dépôt et lancez les scripts. Ceux qui écrivent demanderont le nom d'utilisateur et le mot de passe, obtiendront un jeton à `http://127.0.0.1:8000/api/auth`, puis l'enverront automatiquement :

```powershell
py client_api\list_create.py
py client_api\create.py
py client_api\update.py
py client_api\delete.py
```

Les scripts utilisent l'en-tête standard `Authorization: Token <jeton>`. Le mot de passe n'est pas affiché ni enregistré par le script. Le préfixe `Bearer` ne fonctionne que si l'authentificateur personnalisé qui l'accepte est explicitement configuré. Les identifiants de session peuvent aussi être utilisés dans le navigateur grâce à `SessionAuthentication`.

Pour tester `Bearer` à la place, remplacez dans `REST_FRAMEWORK['DEFAULT_AUTHENTICATION_CLASSES']` le chemin standard par `product.authentication.TokenAuthentication`, puis envoyez `Authorization: Bearer <jeton>`. Ne mélangez pas le préfixe choisi et l'authentificateur configuré.

Lancer les tests des permissions depuis `backend\CanonicdevAPI` :

```powershell
py manage.py test product
```
