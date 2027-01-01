# Contribuer au catalogue de Wivre

[English](../../.github/CONTRIBUTING.md) · [简体中文](../zh/contributing.md) · [日本語](../ja/contributing.md) · [한국어](../ko/contributing.md) · [Русский](../ru/contributing.md) · [Español](../es/contributing.md) · **Français**

[Catalogue](README.md) · [Guide de développement](develop.md) · [Guide de publication](registry.md) · [Ouvrir un ticket](https://github.com/tinelese/wivre-plugins/issues/new?template=07-fr-FR.yml)

## Comment participer

- **Signaler un problème.** Indiquez l’identifiant et la version de l’extension, la version de la passerelle, la source d’installation, les étapes minimales et le résultat attendu. Utilisez des données fictives. Retirez des captures et des journaux les identifiants et requêtes privées. Pour les questions de sécurité, suivez la [procédure privée de Wivre](https://github.com/tinelese/wivre/blob/main/.github/SECURITY.md).
- **Améliorer un guide ou une traduction.** Modifiez le fichier de la langue concernée. Gardez les commandes, les noms des champs JSON et les identifiants des extensions identiques dans chaque langue. Si une étape technique change, mettez à jour les autres éditions ou signalez les écarts dans la demande de fusion.
- **Proposer une extension.** Décrivez un cas concret, les autorisations minimales et les données qui quitteront la passerelle. Ajoutez un lien vers le ticket correspondant s’il existe.

## Soumettre le code à la revue

1. Créez le dossier `plugins/<id>/<version>/`. Choisissez un identifiant stable en minuscules avec des segments séparés par des points et une nouvelle version sémantique. Préservez toutes les versions publiées. Incluez `manifest.json` et, si nécessaire, `plugin.js`, ses modules importés et les ressources de `ui/`. Vous pouvez ajouter des notes dans un `README.md` à la racine de la version.
2. Précisez l’auteur, le projet d’origine, la révision, la licence et les modifications. Documentez la compatibilité, les autorisations, les destinations réseau, la conservation des données et la désactivation de la fonction. Conservez les mentions obligatoires. Consultez [LICENSE](../../LICENSE) et [NOTICE](../../NOTICE).
3. Décrivez l’installation sur une passerelle isolée, le fonctionnement normal, le refus des autorisations, la gestion des erreurs et le retour à la version précédente. Testez les mises à jour à partir de la même source. Signalez les migrations irréversibles et les effets externes. Joignez des résultats expurgés si nécessaire.
4. Ouvrez une demande de fusion avec le code source et la documentation. Laissez `packages/` intacts. Excluez les clés, la configuration privée, les caches de dépendances, les sauvegardes et les archives temporaires.

## Déroulement d’une publication

L’[intégration continue du catalogue](../../.github/workflows/catalog.yml) contrôle les métadonnées des propositions et compare les paquets signés au code source sans exécuter les extensions. Le comportement se vérifie séparément. L’équipe examine le code, les autorisations et les résultats de la mise à jour. Les responsables créent les paquets approuvés, [signent le catalogue complet](registry.md) en dehors de la tâche de revue et publient les fichiers tels quels dans `packages/`. La copie hors ligne de [Wivre](https://github.com/tinelese/wivre) est mise à jour séparément avec la révision et les empreintes correspondantes.
