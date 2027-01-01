# Catalogue d’extensions Wivre

[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja-JP.md) · [한국어](README.ko-KR.md) · [Русский](README.ru-RU.md) · [Español](README.es-ES.md) · **Français**

[Créer une extension](docs/develop.fr-FR.md) · [Publier un catalogue](docs/registry.fr-FR.md) · [Contribuer](CONTRIBUTING.fr-FR.md) · [Signaler un problème](https://github.com/tinelese/wivre-plugins/issues/new?template=07-fr-FR.yml) · [Wivre](https://github.com/tinelese/wivre)

Consultez le code de chaque version, installez une extension dans Wivre ou partez des exemples pour publier votre propre catalogue signé. **Pour une installation hors ligne, ouvrez Wivre.** Le catalogue intégré fonctionne sans accès à GitHub. Son contenu dépend de la version de votre passerelle.

## Choisir une extension

| Extension | Fonction et accès | Code source | Paquet |
| --- | --- | --- | --- |
| DeepSeek | Renseigne l’adresse du service et les modèles. Chaque utilisateur ajoute sa clé API dans les paramètres du canal. | [wivre.deepseek 1.1.1](plugins/wivre.deepseek/1.1.1/) | [`.wivplug`](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.deepseek-1.1.1.wivplug) |
| Aperçu des quotas | Utilise `read_channels` pour afficher la disponibilité signalée et la prochaine réinitialisation. L’absence de données est indiquée séparément. | [wivre.quota 1.0.1](plugins/wivre.quota/1.0.1/) | [`.wivplug`](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.quota-1.0.1.wivplug) |
| Alertes de basculement | Utilise `webhook` pour transmettre l’identifiant du canal au destinataire configuré. Laissez `target` vide pour couper les alertes. | [wivre.alerts 1.0.1](plugins/wivre.alerts/1.0.1/) | [`.wivplug`](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.alerts-1.0.1.wivplug) |
| Diagnostic des requêtes | Conserve les durées, le nombre de jetons et les identifiants masqués dans le stockage de l’extension. Le journal vise 20 entrées par défaut, avec un réglage de 1 à 50. | [wivre.diagnostics 1.0.1](plugins/wivre.diagnostics/1.0.1/) | [`.wivplug`](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.diagnostics-1.0.1.wivplug) |

Ouvrez **Extensions → Catalogue d’extensions** et sélectionnez une version. Vérifiez l’éditeur, l’empreinte et les autorisations demandées, puis cliquez sur **Installer**. Contrôlez la configuration et activez l’extension dans **Installées**. Pour le préréglage DeepSeek, commencez à ajouter un canal et sélectionnez **DeepSeek**. Vérifiez les identifiants des modèles dans la documentation du fournisseur avant d’enregistrer.

## Connecter le catalogue en ligne

Utilisez une passerelle compatible avec `.wivplug`. Avant la première installation, choisissez la source qui fournira les mises à jour. En tant que propriétaire, ouvrez **Gérer les sources → Ajouter une source** dans le catalogue. Indiquez un identifiant unique comme `wivre-online`, un nom, l’URL et la clé du tableau. Confirmez la clé publique par une autre voie de confiance avant de cliquer sur **Vérifier et enregistrer**.

| Paramètre | Valeur |
| --- | --- |
| URL de l’index | `https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/registry.json` |
| Clé publique Ed25519 | `eso5rn4JYggiG7O9cxfJvG/rLU8LIlpOjjMFEq5DaCc` |
| SHA-256 de la clé décodée | `cabc95ed1df3b3d60fc384da8f814fa208024ef1b7649c88cff577408183f7ad` |

[Index signé](packages/registry.json) · [Signature détachée](packages/registry.json.sig) · [Clé publique](packages/registry.pub) · [Code de vérification](scripts/verify.py)

Wivre vérifie la signature et la validité de l’index, puis le SHA-256 du paquet sélectionné. Avant une [importation manuelle](docs/develop.fr-FR.md), vérifiez le fichier à l’aide d’une empreinte de confiance. L’installation manuelle et celle depuis le catalogue ont des origines différentes. Modifier l’identifiant de la source, l’URL ou la clé peut empêcher une mise à jour sur place. Conservez l’installation actuelle et [sauvegardez la passerelle](https://github.com/tinelese/wivre/blob/main/RECOVERY.md) avant de changer de source.

## Pour les auteurs et les responsables du catalogue

- [Créez un préréglage](docs/develop.fr-FR.md) avec un seul manifeste et prévisualisez-le sans envoyer de requête.
- [Hébergez un catalogue](docs/registry.fr-FR.md) et testez la mise à jour et le retour à la version précédente sur une passerelle dédiée.
- [Proposez du code source](CONTRIBUTING.fr-FR.md) dans `plugins/<id>/<version>/`. Le [dossier de distribution](packages/) contient le catalogue signé et les paquets immuables.
- Les [archives historiques](legacy/) conservent cinq paquets `.axplugin` et l’index signé d’origine. Les anciennes URL correspondent à l’arborescence précédente. Utilisez ces archives pour vérifier la provenance des fichiers et restaurer une installation.

Les exemples reprennent des travaux de Wivre et d’AxonHub. Consultez [LICENSE](LICENSE) et [NOTICE](NOTICE). Pour toute question de sécurité, suivez la [procédure de signalement privé](https://github.com/tinelese/wivre/blob/main/SECURITY.md).
