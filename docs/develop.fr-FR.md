# Créer un préréglage de fournisseur

[English](develop.md) · [简体中文](develop.zh-CN.md) · [日本語](develop.ja-JP.md) · [한국어](develop.ko-KR.md) · [Русский](develop.ru-RU.md) · [Español](develop.es-ES.md) · **Français**

[Catalogue](../README.fr-FR.md) · [Publier une mise à jour](registry.fr-FR.md) · [Contribuer](../CONTRIBUTING.fr-FR.md)

À la création d’un canal, le préréglage renseigne le protocole, l’adresse du service et la liste des modèles. Cet exemple tient dans un fichier JSON. Vous pouvez vérifier le résultat sans JavaScript, sans identifiants et sans envoyer de requête.

## 1. Créer le projet

Sur la [page des versions de Wivre](https://github.com/tinelese/wivre/releases), téléchargez l’archive de la CLI qui correspond à votre passerelle de test. Vérifiez son empreinte SHA-256, ajoutez `wivre-plugin` au PATH et assurez-vous que l’aide mentionne `.wivplug`. Exécutez cette commande dans un dossier vide.

```sh
wivre-plugin init ./sample example.provider
```

Comparez le fichier `sample/manifest.json` généré à cet exemple. Gardez l’adresse fictive pour l’exercice.

```json
{
  "schemaVersion": 1,
  "id": "example.provider",
  "name": "My provider",
  "version": "1.0.0",
  "axonhubVersion": "^1.0.0",
  "pluginApiVersion": 1,
  "providers": [
    {
      "id": "default",
      "name": "My provider",
      "protocol": "openai",
      "baseURL": "https://example.invalid/v1",
      "models": ["example-model"]
    }
  ]
}
```

Avant la diffusion, choisissez un identifiant unique en minuscules dont les segments sont séparés par des points. Conservez-le d’une version à l’autre. `axonhubVersion` indique la plage des versions de base compatibles de la passerelle et `pluginApiVersion` la version de l’API de l’extension. Pour un vrai fournisseur, recopiez l’adresse HTTPS et les identifiants exacts des modèles depuis sa documentation. Choisissez le protocole `openai` ou `anthropic`. L’utilisateur saisit ses identifiants dans les paramètres du canal.

## 2. Vérifier et créer le paquet

```sh
wivre-plugin validate ./sample
wivre-plugin test ./sample
wivre-plugin pack ./sample ./example.provider-1.0.0.wivplug
```

`validate` et `test` chargent tous deux l’extension avec l’analyseur de la passerelle. Réservez ces commandes au code de confiance. `wivre-plugin dev ./sample` répète la vérification pendant vos modifications. L’analyseur contrôle les déclarations, les ressources et les fonctions exportées. Vérifiez ensuite le comportement dans Wivre.

`pack` crée un fichier et affiche l’identifiant, la version et l’empreinte SHA-256. Pour vérifier un paquet téléchargé, remplacez `SHA256` par l’empreinte de 64 caractères hexadécimaux minuscules obtenue par une autre voie de confiance.

```sh
wivre-plugin verify ./example.provider-1.0.0.wivplug SHA256
```

## 3. Vérifier le résultat

1. Connectez-vous en tant que propriétaire à une passerelle de test. Ouvrez **Extensions → Importer un paquet**, choisissez le fichier et vérifiez les autorisations. Activez l’extension dans la liste des extensions installées.
2. Commencez à ajouter un canal et choisissez **My provider**. Vérifiez la présence de `openai`, `https://example.invalid/v1` et `example-model`. Annulez avant de saisir des identifiants ou d’envoyer une requête.
3. Désactivez l’extension et rouvrez le sélecteur. Le préréglage doit disparaître. Les canaux existants conservent leurs valeurs enregistrées. Utilisez une seconde passerelle pour [tester la mise à jour depuis le catalogue](registry.fr-FR.md) afin d’éviter un conflit avec l’installation manuelle.

## Enrichir l’exemple

La [vue des quotas](../plugins/wivre.quota/1.0.1/) utilise `read_channels`. Le [journal de diagnostic](../plugins/wivre.diagnostics/1.0.1/) limite le nombre d’entrées. Les [alertes de basculement](../plugins/wivre.alerts/1.0.1/) regroupent les événements répétés avant d’appeler un webhook. Placez le point d’entrée dans `plugin.js`, les modules partagés dans `lib/` et les ressources de l’interface dans `ui/`. Demandez uniquement les autorisations et les destinations réseau utiles.

La passerelle accepte jusqu’à 200 fichiers, 5 Mio par paquet et par fichier, 20 Mio après décompression et 1 Mio pour le fichier `plugin.js` à la racine. Pour une ancienne passerelle, utilisez une CLI compatible et lancez `wivre-plugin pack-legacy ./sample ./example.provider-1.0.0.axplugin`.

## Transfert privé facultatif

Pour partager une préversion avec une personne chargée de la revue, générez un fichier de phrase secrète hors du dépôt. Réservez sa lecture au propriétaire et transmettez-le séparément du paquet chiffré. N’utilisez pas la clé de signature du catalogue comme phrase secrète.

```sh
wivre-plugin passgen ../review.passphrase
wivre-plugin seal ./example.provider-1.0.0.wivplug ./review.sealed.wivplug ../review.passphrase
```

Remplacez `SEALED_SHA256` par l’empreinte affichée par `seal` et confirmée par une autre voie. Le destinataire vérifie la copie chiffrée, la déchiffre et compare l’empreinte du fichier restauré à celle de `pack`. Seul le fichier déchiffré peut être installé ou publié. Ne publiez jamais deux formats pour une même paire identifiant-version.

```sh
wivre-plugin verify ./review.sealed.wivplug SEALED_SHA256 ../review.passphrase
wivre-plugin unseal ./review.sealed.wivplug ./review.wivplug ../review.passphrase
```

[Points d’extension, pages et autorisations](https://github.com/tinelese/wivre/blob/main/docs/fr/sdk.md) · [Quotas du fournisseur](https://github.com/tinelese/wivre/blob/main/docs/fr/quota.md) · [Référence de l’API en anglais](https://github.com/tinelese/wivre/blob/main/docs/en/development/plugins.md)
