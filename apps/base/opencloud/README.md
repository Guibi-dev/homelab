# Extension Typst

Le HelmRelease autorise la compilation WebAssembly dans le navigateur et les imports depuis Typst Universe. La valeur `opencloud.config.csp` contient la politique complète, avec les règles Authentik et Collabora. Lors d’une mise à jour du chart, reporter ses éventuelles nouvelles règles dans cette valeur.

L’archive du plugin se déploie sur le nœud qui héberge le volume `/mnt/Data/OpenCloud` :

```sh
sudo mkdir -p /mnt/Data/OpenCloud/web/assets/apps
sudo tar -xzf opencloud-typst-0.2.1.tar.gz -C /mnt/Data/OpenCloud/web/assets/apps
```

Déposer l’archive avant la réconciliation Flux. Si le pod OpenCloud tourne déjà avec la nouvelle CSP, le redémarrer pour charger l’extension. Vérifier ensuite que le manifeste est servi et ouvrir un fichier `.typ` dans OpenCloud.

```sh
curl -fsS https://cloud.guibi.dev/assets/apps/typst/manifest.json
```
