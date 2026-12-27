# home-cluster-flux

![Node Count](https://img.shields.io/endpoint?url=https%3A%2F%2Fkromgo.mcswain.dev%2Fquery%3Fformat%3Dendpoint%26metric%3DNodes)&nbsp;
![Pod Count](https://img.shields.io/endpoint?url=https%3A%2F%2Fkromgo.mcswain.dev%2Fquery%3Fformat%3Dendpoint%26metric%3DPods)&nbsp;

![Total CPUs](https://img.shields.io/endpoint?url=https%3A%2F%2Fkromgo.mcswain.dev%2Fquery%3Fformat%3Dendpoint%26metric%3DTotal%2520CPUs)&nbsp;
![CPU Usage](https://img.shields.io/endpoint?url=https%3A%2F%2Fkromgo.mcswain.dev%2Fquery%3Fformat%3Dendpoint%26metric%3DCPU)&nbsp;

![Total Memory](https://img.shields.io/endpoint?url=https%3A%2F%2Fkromgo.mcswain.dev%2Fquery%3Fformat%3Dendpoint%26metric%3DTotal%2520Memory)&nbsp;
![Memory Usage](https://img.shields.io/endpoint?url=https%3A%2F%2Fkromgo.mcswain.dev%2Fquery%3Fformat%3Dendpoint%26metric%3DMemory)&nbsp;

![Disk Capacity](https://img.shields.io/endpoint?url=https%3A%2F%2Fkromgo.mcswain.dev%2Fquery%3Fformat%3Dendpoint%26metric%3DDisk%2520Capacity)&nbsp;
![Disk Reserved](https://img.shields.io/endpoint?url=https%3A%2F%2Fkromgo.mcswain.dev%2Fquery%3Fformat%3Dendpoint%26metric%3DDisk%2520Reserved)&nbsp;
![Disk Usage](https://img.shields.io/endpoint?url=https%3A%2F%2Fkromgo.mcswain.dev%2Fquery%3Fformat%3Dendpoint%26metric%3DDisk%2520Usage)&nbsp;
![Disk Latency](https://img.shields.io/endpoint?url=https%3A%2F%2Fkromgo.mcswain.dev%2Fquery%3Fformat%3Dendpoint%26metric%3DDisk%2520Latency)&nbsp;
![Disk Throughput](https://img.shields.io/endpoint?url=https%3A%2F%2Fkromgo.mcswain.dev%2Fquery%3Fformat%3Dendpoint%26metric%3DDisk%2520Throughput)&nbsp;

USA-RedDragon's home cluster manifests. Each directory is a namespace and most apps are deployed using the `app` Helm chart at <https://github.com/USA-RedDragon/helm-charts>.

This cluster runs on [Talos](https://www.talos.dev/) and my configuration files for it are public at <https://github.com/USA-RedDragon/talos-configs>.

## Repo Index

The [renovate-jobs namespace](apps/renovate-jobs) holds the isolated Renovate worker resources and package cache for [renod](#renod). [renovate-server](#renovate-server) remains available during the migration.

<!-- Begin apps section -->
<h3>Clusters</h3>
<ul>
  <li><a href="#actions-cache">actions-cache</a></li>
  <li><a href="#actions-runner-controller">actions-runner-controller</a></li>
  <li><a href="#ambeserver">ambeserver</a></li>
  <li><a href="#anubis">anubis</a></li>
  <li><a href="#apprise">apprise</a></li>
  <li><a href="#aredn">aredn</a></li>
  <li><a href="#aredn-dmrhub">aredn-dmrhub</a></li>
  <li><a href="#aredn-ntp">aredn-ntp</a></li>
  <li><a href="#aredn-piaware">aredn-piaware</a></li>
  <li><a href="#aredn-scanner">aredn-scanner</a></li>
  <li><a href="#astro-processing">astro-processing</a></li>
  <li><a href="#astroframe">astroframe</a></li>
  <li><a href="#atuin">atuin</a></li>
  <li><a href="#authentik">authentik</a></li>
  <li><a href="#backup-sync">backup-sync</a></li>
  <li><a href="#cert-manager">cert-manager</a></li>
  <li><a href="#cnpg">cnpg</a></li>
  <li><a href="#crowdsec">crowdsec</a></li>
  <li><a href="#csi-snapshotter">csi-snapshotter</a></li>
  <li><a href="#cyberchef">cyberchef</a></li>
  <li><a href="#descheduler">descheduler</a></li>
  <li><a href="#device-plugin">device-plugin</a></li>
  <li><a href="#dmrhub">dmrhub</a></li>
  <li><a href="#dump978">dump978</a></li>
  <li><a href="#envoy-gateway">envoy-gateway</a></li>
  <li><a href="#external-dns-internal">external-dns-internal</a></li>
  <li><a href="#fah">fah</a></li>
  <li><a href="#frigate">frigate</a></li>
  <li><a href="#gitea">gitea</a></li>
  <li><a href="#golink">golink</a></li>
  <li><a href="#gpu-operator">gpu-operator</a></li>
  <li><a href="#grype">grype</a></li>
  <li><a href="#hermes">hermes</a></li>
  <li><a href="#hermes-kittykat">hermes-kittykat</a></li>
  <li><a href="#hermes-kittykat-sandbox">hermes-kittykat-sandbox</a></li>
  <li><a href="#hermes-sandbox">hermes-sandbox</a></li>
  <li><a href="#http-logger">http-logger</a></li>
  <li><a href="#imagescraper-mesonet">imagescraper-mesonet</a></li>
  <li><a href="#imagescraper-sfro-allsky">imagescraper-sfro-allsky</a></li>
  <li><a href="#immich">immich</a></li>
  <li><a href="#intel-device-plugin">intel-device-plugin</a></li>
  <li><a href="#iperf3">iperf3</a></li>
  <li><a href="#jellyfin">jellyfin</a></li>
  <li><a href="#json-exporter">json-exporter</a></li>
  <li><a href="#k8s-oidc-discovery">k8s-oidc-discovery</a></li>
  <li><a href="#kosync">kosync</a></li>
  <li><a href="#kromgo">kromgo</a></li>
  <li><a href="#kube-system">kube-system</a></li>
  <li><a href="#kyverno">kyverno</a></li>
  <li><a href="#ledger">ledger</a></li>
  <li><a href="#linx">linx</a></li>
  <li><a href="#longhorn">longhorn</a></li>
  <li><a href="#mindustry">mindustry</a></li>
  <li><a href="#minecraft">minecraft</a></li>
  <li><a href="#minio">minio</a></li>
  <li><a href="#monitoring">monitoring</a></li>
  <li><a href="#mosquitto">mosquitto</a></li>
  <li><a href="#mqtt-wx">mqtt-wx</a></li>
  <li><a href="#nexrad-aws-notifier">nexrad-aws-notifier</a></li>
  <li><a href="#node-feature-discovery">node-feature-discovery</a></li>
  <li><a href="#ollama-priority-proxy">ollama-priority-proxy</a></li>
  <li><a href="#openspeedtest">openspeedtest</a></li>
  <li><a href="#optuna">optuna</a></li>
  <li><a href="#paperless-ngx">paperless-ngx</a></li>
  <li><a href="#path-of-titans">path-of-titans</a></li>
  <li><a href="#piaware">piaware</a></li>
  <li><a href="#ping-exporter">ping-exporter</a></li>
  <li><a href="#prometheus">prometheus</a></li>
  <li><a href="#rdio-scanner">rdio-scanner</a></li>
  <li><a href="#reflector">reflector</a></li>
  <li><a href="#relax-sounds">relax-sounds</a></li>
  <li><a href="#relift-gpu">relift-gpu</a></li>
  <li><a href="#reloader">reloader</a></li>
  <li><a href="#renod">renod</a></li>
  <li><a href="#renovate-ce">renovate-ce</a></li>
  <li><a href="#renovate-jobs">renovate-jobs</a></li>
  <li><a href="#renovate-server">renovate-server</a></li>
  <li><a href="#repo-guard">repo-guard</a></li>
  <li><a href="#reticulum">reticulum</a></li>
  <li><a href="#rl-farm">rl-farm</a></li>
  <li><a href="#rl-replay-downloader">rl-replay-downloader</a></li>
  <li><a href="#rmfakecloud">rmfakecloud</a></li>
  <li><a href="#rtl-433">rtl-433</a></li>
  <li><a href="#rtz">rtz</a></li>
  <li><a href="#searxng">searxng</a></li>
  <li><a href="#ses-email-service">ses-email-service</a></li>
  <li><a href="#smartctl-exporter">smartctl-exporter</a></li>
  <li><a href="#squallar-watch">squallar-watch</a></li>
  <li><a href="#srs-hosting">srs-hosting</a></li>
  <li><a href="#tailscale-operator">tailscale-operator</a></li>
  <li><a href="#tailscale-peer-relay">tailscale-peer-relay</a></li>
  <li><a href="#talaria-hub">talaria-hub</a></li>
  <li><a href="#tandoor">tandoor</a></li>
  <li><a href="#terminal-pod-reaper">terminal-pod-reaper</a></li>
  <li><a href="#tfe">tfe</a></li>
  <li><a href="#trainmetrics">trainmetrics</a></li>
  <li><a href="#trunk-recorder">trunk-recorder</a></li>
  <li><a href="#ultrafeeder">ultrafeeder</a></li>
  <li><a href="#vaultwarden">vaultwarden</a></li>
  <li><a href="#vlmcsd">vlmcsd</a></li>
  <li><a href="#wheresmyscope">wheresmyscope</a></li>
  <li><a href="#wx">wx</a></li>
  <li><a href="#zot">zot</a></li>
</ul>

<h3>Apps</h2>

<h4>actions-cache</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>actions-cache</td>
    <td><code>HelmRelease</code></td>
    <td><a href="services/actions-cache/resources/app/helm.yaml">actions-cache</a></td>
    <td><a href="services/actions-cache/resources/postgres/postgres.yaml">postgresql</a></td>
  </tr>
</table>

<h4>actions-runner-controller</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>actions-runner-system</td>
    <td><code>HelmRelease</code></td>
    <td><a href="infrastructure/actions-runner-controller/resources/scale-set-controller/helm.yaml">gha-runner-scale-set-controller</a></td>
    <td></td>
  </tr>
  <tr>
    <td rowspan="3">actions-runners</td>
    <td><code>HelmRelease</code></td>
    <td><a href="infrastructure/actions-runner-controller/resources/scale-sets/dockers-private.yaml">dockers-private-runner-set</a></td>
    <td rowspan="3"></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="infrastructure/actions-runner-controller/resources/scale-sets/squallar-heavy.yaml">squallar-runner-set-heavy</a></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="infrastructure/actions-runner-controller/resources/scale-sets/squallar-lite.yaml">squallar-runner-set-lite</a></td>
  </tr>
</table>

<h4>ambeserver</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>ambeserver</td>
    <td><code>HelmRelease</code></td>
    <td><a href="services/ambeserver/resources/app/helm.yaml">ambeserver</a></td>
    <td></td>
  </tr>
</table>

<h4>anubis</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>anubis</td>
    <td><code>HelmRelease</code></td>
    <td><a href="services/anubis/resources/app/helm.yaml">anubis</a></td>
    <td></td>
  </tr>
</table>

<h4>apprise</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>apprise</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/apprise/resources/app/helm.yaml">apprise</a></td>
    <td></td>
  </tr>
</table>

<h4>aredn</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>aredn</td>
    <td><code>HelmRelease</code></td>
    <td><a href="services/aredn/resources/app/helm.yaml">wireguard-tunnel</a></td>
    <td></td>
  </tr>
</table>

<h4>aredn-dmrhub</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>aredn-dmrhub</td>
    <td><code>HelmRelease</code></td>
    <td><a href="services/aredn-dmrhub/resources/app/helm.yaml">aredn-dmrhub</a></td>
    <td></td>
  </tr>
</table>

<h4>aredn-ntp</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>aredn-ntp</td>
    <td><code>HelmRelease</code></td>
    <td><a href="services/aredn-ntp/resources/app/helm.yaml">aredn-ntp</a></td>
    <td></td>
  </tr>
</table>

<h4>aredn-piaware</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>aredn-piaware</td>
    <td><code>HelmRelease</code></td>
    <td><a href="services/aredn-piaware/resources/app/helm.yaml">aredn-piaware</a></td>
    <td></td>
  </tr>
</table>

<h4>aredn-scanner</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>aredn-scanner</td>
    <td><code>HelmRelease</code></td>
    <td><a href="services/aredn-scanner/resources/app/helm.yaml">aredn-scanner</a></td>
    <td></td>
  </tr>
</table>

<h4>astro-processing</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td rowspan="5">astro-processing</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/astro-processing/resources/app/helm.yaml">astro-processing</a></td>
    <td rowspan="5"><a href="apps/astro-processing/resources/postgres/postgres.yaml">postgresql</a></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/astro-processing/resources/small-bodies/helm.yaml">astro-small-bodies</a></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/astro-processing/resources/astro-stacker/helm.yaml">astro-stacker</a></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/astro-processing/resources/vetting/helm.yaml">discoveries-vetting</a></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/astro-processing/resources/symmetricds/helm.yaml">symmetricds</a></td>
  </tr>
</table>

<h4>astroframe</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>astroframe</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/astroframe/resources/app/helm.yaml">astroframe</a></td>
    <td></td>
  </tr>
</table>

<h4>atuin</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>atuin</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/atuin/resources/app/helm.yaml">atuin</a></td>
    <td><a href="apps/atuin/resources/app/postgres.yaml">postgresql</a></td>
  </tr>
</table>

<h4>authentik</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>authentik</td>
    <td><code>HelmRelease</code></td>
    <td><a href="services/authentik/resources/app/helm.yaml">authentik</a></td>
    <td><a href="services/authentik/resources/app/postgres.yaml">postgresql</a></td>
  </tr>
</table>

<h4>backup-sync</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td rowspan="6">backup-sync</td>
    <td><code>HelmRelease</code></td>
    <td><a href="infrastructure/backup-sync/resources/git-backups/helm.yaml">backup-sync-git-backups</a></td>
    <td rowspan="6"></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="infrastructure/backup-sync/resources/home-assistant/helm.yaml">backup-sync-home-assistant</a></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="infrastructure/backup-sync/resources/kubernetes-backups/helm.yaml">backup-sync-kubernetes-backups</a></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="infrastructure/backup-sync/resources/mcswain-backup/helm.yaml">backup-sync-mcswain-backup</a></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="infrastructure/backup-sync/resources/mcswain-minio/helm.yaml">backup-sync-mcswain-minio</a></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="infrastructure/backup-sync/resources/mcswain-router-backups/helm.yaml">backup-sync-mcswain-router-backups</a></td>
  </tr>
</table>

<h4>cert-manager</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>cert-manager</td>
    <td><code>HelmRelease</code></td>
    <td><a href="infrastructure/cert-manager/resources/app/helm.yaml">cert-manager</a></td>
    <td></td>
  </tr>
</table>

<h4>cnpg</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td rowspan="3">cnpg-system</td>
    <td><code>CronJob</code></td>
    <td><a href="infrastructure/cnpg/resources/backup-prune/backup-prune.yaml">backup-prune</a></td>
    <td rowspan="3"></td>
  </tr>
  <tr>
    <td><code>CronJob</code></td>
    <td><a href="infrastructure/cnpg/resources/backup-prune/backup-prune.yaml">backup-unstick</a></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="infrastructure/cnpg/resources/app/helm.yaml">cnpg</a></td>
  </tr>
</table>

<h4>crowdsec</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td rowspan="2">crowdsec</td>
    <td><code>HelmRelease</code></td>
    <td><a href="services/crowdsec/resources/app/helm.yaml">crowdsec</a></td>
    <td rowspan="2"></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="services/crowdsec/resources/bouncer/helmrelease.yaml">envoy-bouncer</a></td>
  </tr>
</table>

<h4>csi-snapshotter</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>kube-system</td>
    <td><code>GitRepository</code></td>
    <td><a href="https://github.com/kubernetes-csi/external-snapshotter">external-snapshotter</a></td>
    <td></td>
  </tr>
</table>

<h4>cyberchef</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>cyberchef</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/cyberchef/resources/app/helm.yaml">cyberchef</a></td>
    <td></td>
  </tr>
</table>

<h4>descheduler</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>descheduler</td>
    <td><code>HelmRelease</code></td>
    <td><a href="infrastructure/descheduler/resources/app/helm.yaml">descheduler</a></td>
    <td></td>
  </tr>
</table>

<h4>device-plugin</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>device-plugin</td>
    <td><code>HelmRelease</code></td>
    <td><a href="infrastructure/device-plugin/resources/app/helm.yaml">device-plugin</a></td>
    <td></td>
  </tr>
</table>

<h4>dmrhub</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td rowspan="2">dmrhub</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/dmrhub/resources/app/helm.yaml">dmrhub</a></td>
    <td rowspan="2"><a href="apps/dmrhub/resources/app/postgres.yaml">postgresql</a>, <a href="apps/dmrhub/resources/valkey/helmrelease.yaml">valkey</a></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/dmrhub/resources/radio/helm.yaml">radio</a></td>
  </tr>
</table>

<h4>dump978</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>dump978</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/dump978/resources/app/helm.yaml">dump978</a></td>
    <td></td>
  </tr>
</table>

<h4>envoy-gateway</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>envoy-gateway-system</td>
    <td><code>HelmRelease</code></td>
    <td><a href="infrastructure/envoy-gateway/resources/controller/helm.yaml">envoy-gateway</a></td>
    <td></td>
  </tr>
</table>

<h4>external-dns-internal</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>external-dns-internal</td>
    <td><code>HelmRelease</code></td>
    <td><a href="services/external-dns-internal/resources/app/helm.yaml">external-dns-internal</a></td>
    <td></td>
  </tr>
</table>

<h4>fah</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>fah</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/fah/resources/app/helm.yaml">fah</a></td>
    <td></td>
  </tr>
</table>

<h4>frigate</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>frigate</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/frigate/resources/app/helm.yaml">frigate</a></td>
    <td></td>
  </tr>
</table>

<h4>gitea</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td rowspan="2">gitea</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/gitea/resources/app/helm.yaml">gitea</a></td>
    <td rowspan="2"><a href="apps/gitea/resources/postgres/postgres.yaml">postgresql</a></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/gitea/resources/gitea-mirror/helm.yaml">gitea-mirror</a></td>
  </tr>
</table>

<h4>golink</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>golink</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/golink/resources/app/helm.yaml">golink</a></td>
    <td></td>
  </tr>
</table>

<h4>gpu-operator</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td rowspan="2">gpu-operator</td>
    <td><code>HelmRelease</code></td>
    <td><a href="infrastructure/gpu-operator/resources/app/helm.yaml">gpu-operator</a></td>
    <td rowspan="2"></td>
  </tr>
  <tr>
    <td><code>DaemonSet</code></td>
    <td><a href="infrastructure/gpu-operator/resources/power-limit/daemonset.yaml">gpu-power-limit</a></td>
  </tr>
</table>

<h4>grype</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>grype</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/grype/resources/app/helm.yaml">grype</a></td>
    <td></td>
  </tr>
</table>

<h4>hermes</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>hermes</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/hermes/resources/app/helm.yaml">hermes</a></td>
    <td></td>
  </tr>
</table>

<h4>hermes-kittykat</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>hermes-kittykat</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/hermes-kittykat/resources/app/helm.yaml">hermes-kittykat</a></td>
    <td></td>
  </tr>
</table>

<h4>hermes-kittykat-sandbox</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>hermes-kittykat-sandbox</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/hermes-kittykat-sandbox/resources/app/helm.yaml">hermes-kittykat-sandbox</a></td>
    <td></td>
  </tr>
</table>

<h4>hermes-sandbox</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>hermes-sandbox</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/hermes-sandbox/resources/app/helm.yaml">hermes-sandbox</a></td>
    <td></td>
  </tr>
</table>

<h4>http-logger</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>http-logger</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/http-logger/resources/app/helm.yaml">http-logger</a></td>
    <td></td>
  </tr>
</table>

<h4>imagescraper-mesonet</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>imagescraper-mesonet</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/imagescraper-mesonet/resources/app/helm.yaml">imagescraper-mesonet</a></td>
    <td></td>
  </tr>
</table>

<h4>imagescraper-sfro-allsky</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>imagescraper-sfro-allsky</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/imagescraper-sfro-allsky/resources/app/helm.yaml">imagescraper-sfro-allsky</a></td>
    <td></td>
  </tr>
</table>

<h4>immich</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>immich</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/immich/resources/app/helm.yaml">immich</a></td>
    <td><a href="apps/immich/resources/app/postgres.yaml">postgresql</a>, <a href="apps/immich/resources/app/redis-helm.yaml">redis</a></td>
  </tr>
</table>

<h4>intel-device-plugin</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td rowspan="2">intel-device-plugin</td>
    <td><code>HelmRelease</code></td>
    <td><a href="infrastructure/intel-device-plugin/resources/app/helm.yaml">intel-device-plugin</a></td>
    <td rowspan="2"></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="infrastructure/intel-device-plugin/resources/app/helm.yaml">intel-device-plugins-gpu</a></td>
  </tr>
</table>

<h4>iperf3</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>iperf3</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/iperf3/resources/app/helm.yaml">iperf3</a></td>
    <td></td>
  </tr>
</table>

<h4>jellyfin</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>jellyfin</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/jellyfin/resources/app/helm.yaml">jellyfin</a></td>
    <td></td>
  </tr>
</table>

<h4>json-exporter</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>json-exporter</td>
    <td><code>HelmRelease</code></td>
    <td><a href="services/json-exporter/resources/app/helm.yaml">json-exporter</a></td>
    <td></td>
  </tr>
</table>

<h4>k8s-oidc-discovery</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>k8s-oidc-discovery</td>
    <td><code>HelmRelease</code></td>
    <td><a href="infrastructure/k8s-oidc-discovery/resources/app/helm.yaml">k8s-oidc-discovery</a></td>
    <td></td>
  </tr>
</table>

<h4>kosync</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>kosync</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/kosync/resources/app/helm.yaml">kosync</a></td>
    <td><a href="apps/kosync/resources/app/postgres.yaml">postgresql</a></td>
  </tr>
</table>

<h4>kromgo</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>kromgo</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/kromgo/resources/app/helm.yaml">kromgo</a></td>
    <td></td>
  </tr>
</table>

<h4>kube-system</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td rowspan="4">kube-system</td>
    <td><code>CronJob</code></td>
    <td><a href="services/kube-system/resources/etcd-backup/etcd-backup.yaml">backup</a></td>
    <td rowspan="4"></td>
  </tr>
  <tr>
    <td><code>CronJob</code></td>
    <td><a href="services/kube-system/resources/etcd-backup/etcd-backup-prune.yaml">backup-prune</a></td>
  </tr>
  <tr>
    <td><code>CronJob</code></td>
    <td><a href="services/kube-system/resources/etcd-backup/etcd-defrag.yaml">etcd-defrag</a></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="services/kube-system/resources/metrics-server/helm.yaml">metrics-server</a></td>
  </tr>
</table>

<h4>kyverno</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td rowspan="2">kyverno</td>
    <td><code>HelmRelease</code></td>
    <td><a href="infrastructure/kyverno/resources/app/helm.yaml">kyverno</a></td>
    <td rowspan="2"></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="infrastructure/kyverno/resources/policy-reporter/helm.yaml">kyverno-policy-reporter</a></td>
  </tr>
</table>

<h4>ledger</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>ledger</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/ledger/resources/app/helm.yaml">ledger</a></td>
    <td><a href="apps/ledger/resources/app/postgres.yaml">postgresql</a></td>
  </tr>
</table>

<h4>linx</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>linx</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/linx/resources/app/helm.yaml">linx</a></td>
    <td></td>
  </tr>
</table>

<h4>longhorn</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>longhorn-system</td>
    <td><code>HelmRelease</code></td>
    <td><a href="infrastructure/longhorn/resources/app/helm.yaml">longhorn</a></td>
    <td></td>
  </tr>
</table>

<h4>mindustry</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>mindustry</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/mindustry/resources/app/helm.yaml">mindustry</a></td>
    <td></td>
  </tr>
</table>

<h4>minecraft</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td rowspan="3">minecraft</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/minecraft/resources/filebrowser/helm.yaml">filebrowser</a></td>
    <td rowspan="3"></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/minecraft/resources/app/helm.yaml">minecraft</a></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/minecraft/resources/rcon/helm.yaml">rcon</a></td>
  </tr>
</table>

<h4>minio</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td rowspan="20">minio</td>
    <td><code>CronJob</code></td>
    <td><a href="services/minio/resources/sky-survey/variable-catalogs-mirror-cronjob.yaml">asassn-var-mirror</a></td>
    <td rowspan="20"></td>
  </tr>
  <tr>
    <td><code>CronJob</code></td>
    <td><a href="services/minio/resources/sky-survey/variable-catalogs-mirror-cronjob.yaml">atlas-var-mirror</a></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="services/minio/resources/backup-astro/helmrelease.yaml">backup-astro</a></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="services/minio/resources/backup-rtz-uploads/helmrelease.yaml">backup-rtz-uploads</a></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="services/minio/resources/backup-tandoor/helmrelease.yaml">backup-tandoor</a></td>
  </tr>
  <tr>
    <td><code>CronJob</code></td>
    <td><a href="services/minio/resources/sky-survey/variable-catalogs-mirror-cronjob.yaml">gaia-lav-mirror</a></td>
  </tr>
  <tr>
    <td><code>CronJob</code></td>
    <td><a href="services/minio/resources/sky-survey/variable-catalogs-mirror-cronjob.yaml">gaia-vari-mirror</a></td>
  </tr>
  <tr>
    <td><code>CronJob</code></td>
    <td><a href="services/minio/resources/sky-survey/variable-catalogs-mirror-cronjob.yaml">gcvs-evs-mirror</a></td>
  </tr>
  <tr>
    <td><code>CronJob</code></td>
    <td><a href="services/minio/resources/sky-survey/variable-catalogs-mirror-cronjob.yaml">lamost-per-mirror</a></td>
  </tr>
  <tr>
    <td><code>CronJob</code></td>
    <td><a href="services/minio/resources/sky-survey/variable-catalogs-mirror-cronjob.yaml">lamost-var-mirror</a></td>
  </tr>
  <tr>
    <td><code>CronJob</code></td>
    <td><a href="services/minio/resources/sky-survey/variable-catalogs-mirror-cronjob.yaml">maiz-var-mirror</a></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="services/minio/resources/app/helm.yaml">minio</a></td>
  </tr>
  <tr>
    <td><code>CronJob</code></td>
    <td><a href="services/minio/resources/sky-survey/variable-catalogs-mirror-cronjob.yaml">tess-eb-cand-mirror</a></td>
  </tr>
  <tr>
    <td><code>CronJob</code></td>
    <td><a href="services/minio/resources/sky-survey/variable-catalogs-mirror-cronjob.yaml">tess-eb-known-mirror</a></td>
  </tr>
  <tr>
    <td><code>CronJob</code></td>
    <td><a href="services/minio/resources/sky-survey/variable-catalogs-mirror-cronjob.yaml">tess-eb-new-mirror</a></td>
  </tr>
  <tr>
    <td><code>CronJob</code></td>
    <td><a href="services/minio/resources/sky-survey/variable-catalogs-mirror-cronjob.yaml">tess-eb-prsa-mirror</a></td>
  </tr>
  <tr>
    <td><code>CronJob</code></td>
    <td><a href="services/minio/resources/sky-survey/variable-catalogs-mirror-cronjob.yaml">tess-rot-mirror</a></td>
  </tr>
  <tr>
    <td><code>CronJob</code></td>
    <td><a href="services/minio/resources/sky-survey/vsx-mirror-cronjob.yaml">vsx-mirror</a></td>
  </tr>
  <tr>
    <td><code>CronJob</code></td>
    <td><a href="services/minio/resources/sky-survey/variable-catalogs-mirror-cronjob.yaml">ztf-sus-mirror</a></td>
  </tr>
  <tr>
    <td><code>CronJob</code></td>
    <td><a href="services/minio/resources/sky-survey/variable-catalogs-mirror-cronjob.yaml">ztf-var-mirror</a></td>
  </tr>
</table>

<h4>monitoring</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td rowspan="12">monitoring</td>
    <td><code>HelmRelease</code></td>
    <td><a href="services/monitoring/resources/alloy/helm.yaml">alloy</a></td>
    <td rowspan="12"></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="services/monitoring/resources/alloy-gateway/helm.yaml">alloy-gateway</a></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="services/monitoring/resources/loki/helm.yaml">loki</a></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="services/monitoring/resources/metrics-actioner/helm.yaml">metrics-actioner</a></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="services/monitoring/resources/nut-exporter/helm.yaml">nut-exporter</a></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="services/monitoring/resources/pushgateway/helm.yaml">pushgateway</a></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="services/monitoring/resources/snmp-exporter/helm.yaml">snmp-exporter</a></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="services/monitoring/resources/talos-logs/helm.yaml">talos-logs</a></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="services/monitoring/resources/thanos-compactor/helm.yaml">thanos-compactor</a></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="services/monitoring/resources/thanos-querier/helm.yaml">thanos-querier</a></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="services/monitoring/resources/thanos-store/helm.yaml">thanos-store</a></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="services/monitoring/resources/truenas-exporter/helm.yaml">truenas-exporter</a></td>
  </tr>
</table>

<h4>mosquitto</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td rowspan="2">mosquitto</td>
    <td><code>HelmRelease</code></td>
    <td><a href="services/mosquitto/resources/app/helm.yaml">mosquitto</a></td>
    <td rowspan="2"></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="services/mosquitto/resources/exporter/helm.yaml">mosquitto-exporter</a></td>
  </tr>
</table>

<h4>mqtt-wx</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>mqtt-wx</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/mqtt-wx/resources/app/helm.yaml">mqtt-wx</a></td>
    <td></td>
  </tr>
</table>

<h4>nexrad-aws-notifier</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>nexrad-aws-notifier</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/nexrad-aws-notifier/resources/app/helm.yaml">nexrad-aws-notifier</a></td>
    <td></td>
  </tr>
</table>

<h4>node-feature-discovery</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>node-feature-discovery</td>
    <td><code>HelmRelease</code></td>
    <td><a href="infrastructure/node-feature-discovery/resources/app/helm.yaml">node-feature-discovery</a></td>
    <td></td>
  </tr>
</table>

<h4>ollama-priority-proxy</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>ollama-priority-proxy</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/ollama-priority-proxy/resources/app/helm.yaml">ollama-priority-proxy</a></td>
    <td></td>
  </tr>
</table>

<h4>openspeedtest</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>openspeedtest</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/openspeedtest/resources/app/helm.yaml">openspeedtest</a></td>
    <td></td>
  </tr>
</table>

<h4>optuna</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>optuna</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/optuna/resources/app/helm.yaml">optuna</a></td>
    <td></td>
  </tr>
</table>

<h4>paperless-ngx</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>paperless-ngx</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/paperless-ngx/resources/app/helm.yaml">paperless-ngx</a></td>
    <td><a href="apps/paperless-ngx/resources/postgres/postgres.yaml">postgresql</a></td>
  </tr>
</table>

<h4>path-of-titans</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td rowspan="8">path-of-titans</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/path-of-titans/resources/a2s-exporter/helm.yaml">a2s-exporter</a></td>
    <td rowspan="8"></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/path-of-titans/resources/filebrowser/helm.yaml">filebrowser</a></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/path-of-titans/resources/mtail/helm.yaml">mtail</a></td>
  </tr>
  <tr>
    <td><code>Cluster</code></td>
    <td><a href="apps/path-of-titans/resources/obsidibot/postgres.yaml">obsidibot</a></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/path-of-titans/resources/path-map/helm.yaml">path-map</a></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/path-of-titans/resources/app/helm.yaml">path-of-titans</a></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/path-of-titans/resources/rcon/helm.yaml">rcon</a></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/path-of-titans/resources/rcon-exporter/helm.yaml">rcon-exporter</a></td>
  </tr>
</table>

<h4>piaware</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>piaware</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/piaware/resources/app/helm.yaml">piaware</a></td>
    <td></td>
  </tr>
</table>

<h4>ping-exporter</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>ping-exporter</td>
    <td><code>HelmRelease</code></td>
    <td><a href="infrastructure/ping-exporter/resources/app/helm.yaml">ping-exporter</a></td>
    <td></td>
  </tr>
</table>

<h4>prometheus</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>monitoring</td>
    <td><code>HelmRelease</code></td>
    <td><a href="infrastructure/prometheus/resources/app/helm.yaml">prometheus-stack</a></td>
    <td></td>
  </tr>
</table>

<h4>rdio-scanner</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>rdio-scanner</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/rdio-scanner/resources/app/helm.yaml">rdio-scanner</a></td>
    <td><a href="apps/rdio-scanner/resources/app/postgres.yaml">postgresql</a></td>
  </tr>
</table>

<h4>reflector</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>reflector</td>
    <td><code>HelmRelease</code></td>
    <td><a href="infrastructure/reflector/resources/app/helm.yaml">reflector</a></td>
    <td></td>
  </tr>
</table>

<h4>relax-sounds</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>relax-sounds</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/relax-sounds/resources/app/helm.yaml">relax-sounds</a></td>
    <td></td>
  </tr>
</table>

<h4>relift-gpu</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>relift-gpu</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/relift-gpu/resources/app/helm.yaml">relift-gpu</a></td>
    <td></td>
  </tr>
</table>

<h4>reloader</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>reloader</td>
    <td><code>HelmRelease</code></td>
    <td><a href="infrastructure/reloader/resources/app/helmrelease.yaml">reloader</a></td>
    <td></td>
  </tr>
</table>

<h4>renod</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>renod</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/renod/resources/app/helm.yaml">renod</a></td>
    <td></td>
  </tr>
</table>

<h4>renovate-ce</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>renovate-ce</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/renovate-ce/resources/app/helm.yaml">renovate-ce</a></td>
    <td></td>
  </tr>
</table>

<h4>renovate-jobs</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>renovate-jobs</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/renovate-jobs/resources/valkey/helm.yaml">renovate-valkey</a></td>
    <td></td>
  </tr>
</table>

<h4>renovate-server</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>renovate-server</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/renovate-server/resources/app/helm.yaml">renovate-server</a></td>
    <td></td>
  </tr>
</table>

<h4>repo-guard</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>repo-guard</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/repo-guard/resources/app/helm.yaml">repo-guard</a></td>
    <td></td>
  </tr>
</table>

<h4>reticulum</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td rowspan="2">reticulum</td>
    <td><code>HelmRelease</code></td>
    <td><a href="infrastructure/reticulum/resources/lxmd/helm.yaml">lxmd</a></td>
    <td rowspan="2"></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="infrastructure/reticulum/resources/app/helm.yaml">reticulum</a></td>
  </tr>
</table>

<h4>rl-farm</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td rowspan="2">rl-farm</td>
    <td><code>StatefulSet</code></td>
    <td><a href="apps/rl-farm/h2hfarm/workers.yaml">h2hfarm</a></td>
    <td rowspan="2"></td>
  </tr>
  <tr>
    <td><code>CronJob</code></td>
    <td><a href="apps/rl-farm/resources/cronjob.yaml">rl-label-maintenance</a></td>
  </tr>
</table>

<h4>rl-replay-downloader</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>rl-replay-downloader</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/rl-replay-downloader/resources/app/helm.yaml">rl-replay-downloader</a></td>
    <td></td>
  </tr>
</table>

<h4>rmfakecloud</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>rmfakecloud</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/rmfakecloud/resources/app/helm.yaml">rmfakecloud</a></td>
    <td></td>
  </tr>
</table>

<h4>rtl-433</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>rtl-433</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/rtl-433/resources/app/helm.yaml">rtl-433</a></td>
    <td></td>
  </tr>
</table>

<h4>rtz</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td rowspan="2">rtz</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/rtz/resources/nats/helmrelease.yaml">nats</a></td>
    <td rowspan="2"><a href="apps/rtz/resources/app/postgres.yaml">postgresql</a></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/rtz/resources/app/helm.yaml">rtz</a></td>
  </tr>
</table>

<h4>searxng</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>searxng</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/searxng/resources/app/helm.yaml">searxng</a></td>
    <td></td>
  </tr>
</table>

<h4>ses-email-service</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>ses-email-service</td>
    <td><code>GitRepository</code></td>
    <td><a href="https://github.com/USA-RedDragon/ses-email-service">ses-email-service</a></td>
    <td></td>
  </tr>
</table>

<h4>smartctl-exporter</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>smartctl-exporter</td>
    <td><code>HelmRelease</code></td>
    <td><a href="infrastructure/smartctl-exporter/resources/app/helm.yaml">smartctl-exporter</a></td>
    <td></td>
  </tr>
</table>

<h4>squallar-watch</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>squallar-watch</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/squallar-watch/resources/app/helm.yaml">squallar-watch</a></td>
    <td></td>
  </tr>
</table>

<h4>srs-hosting</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td rowspan="3">srs-hosting</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/srs-hosting/resources/discord/helm.yaml">discord</a></td>
    <td rowspan="3"><a href="apps/srs-hosting/resources/postgres/postgres.yaml">postgresql</a></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/srs-hosting/resources/reconciler/helm.yaml">reconciler</a></td>
  </tr>
  <tr>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/srs-hosting/resources/app/helm.yaml">srs-hosting</a></td>
  </tr>
</table>

<h4>tailscale-operator</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>tailscale-operator</td>
    <td><code>HelmRelease</code></td>
    <td><a href="infrastructure/tailscale-operator/resources/app/helm.yaml">tailscale</a></td>
    <td></td>
  </tr>
</table>

<h4>tailscale-peer-relay</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>tailscale-peer-relay</td>
    <td><code>HelmRelease</code></td>
    <td><a href="infrastructure/tailscale-peer-relay/resources/app/helm.yaml">tailscale-peer-relay</a></td>
    <td></td>
  </tr>
</table>

<h4>talaria-hub</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>talaria-hub</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/talaria-hub/resources/app/helm.yaml">talaria-hub</a></td>
    <td><a href="apps/talaria-hub/resources/app/postgres.yaml">postgresql</a></td>
  </tr>
</table>

<h4>tandoor</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>tandoor</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/tandoor/resources/app/helm.yaml">tandoor</a></td>
    <td><a href="apps/tandoor/resources/app/postgres.yaml">postgresql</a></td>
  </tr>
</table>

<h4>terminal-pod-reaper</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>terminal-pod-reaper</td>
    <td><code>HelmRelease</code></td>
    <td><a href="infrastructure/terminal-pod-reaper/resources/app/helm.yaml">terminal-pod-reaper</a></td>
    <td></td>
  </tr>
</table>

<h4>tfe</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>tfe</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/tfe/resources/app/helm.yaml">tfe</a></td>
    <td><a href="apps/tfe/resources/app/postgres.yaml">postgresql</a>, <a href="apps/tfe/resources/redis/helm.yaml">redis</a></td>
  </tr>
</table>

<h4>trainmetrics</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>trainmetrics</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/trainmetrics/resources/trainsink/helm.yaml">trainsink</a></td>
    <td><a href="apps/trainmetrics/resources/postgres/postgres.yaml">postgresql</a></td>
  </tr>
</table>

<h4>trunk-recorder</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>trunk-recorder</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/trunk-recorder/resources/app/helm.yaml">trunk-recorder</a></td>
    <td></td>
  </tr>
</table>

<h4>ultrafeeder</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>ultrafeeder</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/ultrafeeder/resources/app/helm.yaml">ultrafeeder</a></td>
    <td></td>
  </tr>
</table>

<h4>vaultwarden</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>vaultwarden</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/vaultwarden/resources/app/helm.yaml">vaultwarden</a></td>
    <td><a href="apps/vaultwarden/resources/app/postgres.yaml">postgresql</a></td>
  </tr>
</table>

<h4>vlmcsd</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>vlmcsd</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/vlmcsd/resources/app/helm.yaml">vlmcsd</a></td>
    <td></td>
  </tr>
</table>

<h4>wheresmyscope</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>wheresmyscope</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/wheresmyscope/resources/app/helm.yaml">wheresmyscope</a></td>
    <td></td>
  </tr>
</table>

<h4>wx</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>wx</td>
    <td><code>HelmRelease</code></td>
    <td><a href="apps/wx/resources/app/helm.yaml">wx</a></td>
    <td></td>
  </tr>
</table>

<h4>zot</h2>
<table>
  <tr>
    <th>Namespace</th>
    <th>Kind</th>
    <th>Name</th>
    <th>Supporting Services</th>
  </tr>
  <tr>
    <td>zot</td>
    <td><code>HelmRelease</code></td>
    <td><a href="services/zot/resources/app/helm.yaml">zot</a></td>
    <td><a href="services/zot/resources/app/valkey.yaml">valkey</a></td>
  </tr>
</table>
<!-- End apps section -->

[renovate-ce](#renovate-ce) (Mend Renovate) is stopped but remains installed for rollback. Its database volume, Secrets, and Helm configuration are retained.
