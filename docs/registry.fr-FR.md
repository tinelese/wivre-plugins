# Publier un catalogue signé

[English](registry.md) · [简体中文](registry.zh-CN.md) · [日本語](registry.ja-JP.md) · [한국어](registry.ko-KR.md) · [Русский](registry.ru-RU.md) · [Español](registry.es-ES.md) · **Français**

[Catalogue](../README.fr-FR.md) · [Créer l’exemple](develop.fr-FR.md) · [Processus de revue](../CONTRIBUTING.fr-FR.md)

Wivre récupère par HTTPS un index statique, sa signature détachée et le paquet choisi. Vous pouvez les héberger sur votre domaine. Ce dépôt utilise le dossier [packages/](../packages/) pour la diffusion. L’exercice utilise un site de test distinct et vos propres clés.

## 1. Signer la première version

Terminez d’abord [l’exercice du fournisseur](develop.fr-FR.md). Remplacez `https://plugins.example.org/catalog` par l’adresse HTTPS définitive. Stockez les clés hors de l’arborescence du code et de la racine du site web. Générez-les une seule fois. Limitez l’accès à `registry.key` et conservez une sauvegarde protégée pour les renouvellements.

```sh
wivre-plugin keygen ../catalog-keys
wivre-plugin publish ./release-1 https://plugins.example.org/catalog \
  ../catalog-keys/registry.key ./example.provider-1.0.0.wivplug
```

`publish` crée un **nouveau dossier local**. Le transfert vers le serveur se fait séparément. Choisissez à chaque fois un chemin de sortie qui n’existe pas encore. Diffusez des fichiers `.wivplug` ordinaires. Si vous chiffrez une copie pour un transfert privé, déchiffrez-la avant de la publier ou de l’installer.

| Fichier | Contenu |
| --- | --- |
| `*.wivplug` | Paquet immuable pour chaque couple identifiant et version |
| `registry.json` | Octets d’origine de l’index avec les URL, les empreintes SHA-256, la compatibilité et `expires` |
| `registry.json.sig` | Signature Ed25519 des octets d’origine de l’index |
| `registry.pub` | Clé publique en Base64 sans remplissage. Transmettez-la aussi par une autre voie de confiance |

Transférez d’abord les paquets, puis remplacez simultanément l’index et la signature. Utilisez des chemins directs sur le même hôte HTTPS, sans identifiants, paramètres de requête, fragments ni redirections. Désactivez toute réécriture du JSON et des fins de ligne. Vérifiez l’accès depuis le réseau de la passerelle. Maintenez les URL des paquets déjà publiés.

## 2. Ajouter la source

En tant que propriétaire, ouvrez **Extensions → Catalogue d’extensions → Gérer les sources → Ajouter une source**. Saisissez un identifiant stable en minuscules comme `team`, un nom, l’URL complète de `registry.json` et la clé publique confirmée indépendamment. Cliquez sur **Vérifier et enregistrer**. Vous pouvez aussi conserver le catalogue hors ligne. Si le serveur gère la liste, cet écran est en lecture seule.

Pour gérer les sources côté serveur, affectez le tableau suivant à `WIVRE_PLUGIN_MARKETS`. Remplacez l’URL et le texte `PUBLIC_KEY` par le contenu de `registry.pub`. La liste explicite remplace le catalogue intégré. Elle accepte jusqu’à 16 sources. Le tableau vide `[]` désactive le catalogue.

```json
[
  {
    "id": "team",
    "name": "Team",
    "indexURL": "https://plugins.example.org/catalog/registry.json",
    "verificationKey": "PUBLIC_KEY"
  }
]
```

Redémarrez la passerelle après avoir modifié l’environnement. Avec Wivre Compose, écrivez le JSON sur une seule ligne dans le fichier `.env` du projet, entourez la valeur de guillemets simples et recréez le service.

```sh
docker compose up -d --wait wivre
```

## 3. Tester le retour à la version précédente

1. Sur une autre passerelle où vous n’avez jamais importé cet identifiant manuellement, installez et activez la version `1.0.0` depuis le catalogue. Commencez à ajouter un canal, choisissez **My provider**, vérifiez qu’un seul modèle apparaît et annulez. [Sauvegardez la passerelle](https://github.com/tinelese/wivre/blob/main/RECOVERY.md), y compris la base et les données des extensions.
2. Dans `sample/manifest.json`, passez la version à `1.1.0` et ajoutez `example-model-2` à `models`. Conservez l’identifiant, le premier modèle et le paquet initial. Signez l’index contenant les deux versions avec la clé d’origine.

```sh
wivre-plugin pack ./sample ./example.provider-1.1.0.wivplug
wivre-plugin publish ./release-2 https://plugins.example.org/catalog \
  ../catalog-keys/registry.key \
  ./example.provider-1.0.0.wivplug ./example.provider-1.1.0.wivplug
```

3. Déployez le nouveau dossier et actualisez la liste. Un index récupéré avec succès peut rester en cache cinq minutes. Vérifiez la source, l’empreinte et les autorisations avant la mise à jour. Contrôlez de nouveau le formulaire du canal et resélectionnez `1.0.0`. Vous devez voir **un modèle, puis deux, puis un** sans envoyer de requête.
4. Republiez tous les paquets avec la même clé avant `expires`. Attribuez une nouvelle version dès que le contenu d’un paquet change. Le retour à une version précédente ne défait ni les migrations ni les webhooks déjà envoyés. La désinstallation efface les données du stockage clé-valeur de l’extension.

## Dépannage

- **Signature refusée.** Vérifiez que l’index et la signature vont ensemble et que la clé publique correspond. Comparez les octets servis aux fichiers d’origine.
- **Version absente.** Contrôlez l’horloge de la passerelle, la date d’expiration, la compatibilité, l’URL et l’empreinte du paquet.
- **Conflit de sources.** Conservez l’installation. Comparez l’identifiant de la source, l’URL, la clé et la méthode d’installation initiale. L’[archive historique](../legacy/) conserve les références des anciens paquets. Les URL signées correspondent à l’ancienne arborescence.
