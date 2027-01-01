<h1 align="center"><img src="https://raw.githubusercontent.com/tinelese/wivre/main/frontend/public/wivre-mark.png" width="46" align="center" alt=""> Wivre Plugins</h1>

<p align="center">Quatre extensions pour Wivre, leur code source et un catalogue signé.</p>
<p align="center"><a href="../../README.md">English</a> · <a href="../zh/README.md">简体中文</a> · <a href="../ja/README.md">日本語</a> · <a href="../ko/README.md">한국어</a> · <a href="../ru/README.md">Русский</a> · <a href="../es/README.md">Español</a> · <strong>Français</strong></p>
<p align="center"><a href="develop.md">Créer une extension</a> &nbsp;·&nbsp; <a href="registry.md">Publier un catalogue</a> &nbsp;·&nbsp; <a href="contributing.md">Contribuer</a> &nbsp;·&nbsp; <a href="https://github.com/tinelese/wivre-plugins/issues/new?template=07-fr-FR.yml">Signaler un problème</a></p>

---

Ouvrez **Extensions → Catalogue**, vérifiez les autorisations puis cliquez sur **Installer**. Configurez et activez l’extension dans la liste des extensions installées.

> Ces paquets `.wivplug` nécessitent la **Beta 31** ou une version ultérieure. Avec la **Beta 30**, installez les extensions depuis le catalogue intégré.

| Extension | Fonction et autorisations | Paquet |
| --- | --- | --- |
| [DeepSeek](../../plugins/wivre.deepseek/2.1.0/) | Renseigne l’adresse et la liste des modèles. Ajoutez votre clé API dans les canaux. | [2.1.0](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.deepseek-2.1.0.wivplug) |
| [Quotas](../../plugins/wivre.quota/2.0.0/) | Lit le dernier rapport avec `read_channels`. Les soldes non communiqués restent inconnus. | [2.0.0](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.quota-2.0.0.wivplug) |
| [Alertes](../../plugins/wivre.alerts/2.0.0/) | Signale chaque basculement au `webhook` configuré. | [2.0.0](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.alerts-2.0.0.wivplug) |
| [Diagnostic](../../plugins/wivre.diagnostics/2.0.0/) | Conserve par défaut la durée, le nombre de jetons et les libellés de clés masqués des 20 dernières requêtes. | [2.0.0](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.diagnostics-2.0.0.wivplug) |

<details>
<summary><strong>Vérifier la signature du catalogue</strong></summary>

Vérifiez l’éditeur et gardez la même source pour les mises à jour. En cas de changement imprévu de clé ou d’URL, conservez l’installation et consultez l’éditeur.

[Index](../../packages/registry.json) · [Signature](../../packages/registry.json.sig) · [Clé publique](../../packages/registry.pub) · [Code de vérification](../../scripts/verify.py)

```text
https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/registry.json
Ed25519   eso5rn4JYggiG7O9cxfJvG/rLU8LIlpOjjMFEq5DaCc
SHA-256   cabc95ed1df3b3d60fc384da8f814fa208024ef1b7649c88cff577408183f7ad
```

</details>

---

[Wivre](https://github.com/tinelese/wivre) · [Sécurité](https://github.com/tinelese/wivre/security/policy) · [LICENSE](../../LICENSE) · [NOTICE](../../NOTICE) · Remerciements [AxonHub](https://github.com/looplj/axonhub)
