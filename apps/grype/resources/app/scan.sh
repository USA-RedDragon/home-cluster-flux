#!/bin/sh
# Scans every image running in the cluster with grype and pushes the counts to
# the pushgateway. For mirrored images, try the exact running digest in Zot
# before contacting upstream: upstream may never have served that digest.
set -eu
: "${GRYPE_ZOT_REGISTRY:?}" "${GRYPE_ZOT_DOCKER_CONFIG:?}"
out=/work/metrics.prom
push=http://pushgateway-prometheus-pushgateway.monitoring.svc.cluster.local:9091/metrics/job/grype

mkdir -p /work/tmp /work/db
/grype db update || exit 1
db_built=$(/grype db status -o json | sed -n 's/.*"built": *"\([^"]*\)".*/\1/p')

scan() {
  timeout 900 /grype "registry:$1" --platform linux/amd64 -o template -t /scripts/matches.tmpl > /work/matches.txt 2> /work/err.txt
}

: > "$out"
# Keep the live imageID unchanged in metrics. Use the pod spec to detect
# mirrored pulls even when the runtime reports the upstream repository name.
awk '
  $1 ~ /@sha256:/ {
    ref=$1
    sub(/^[a-z-]+:\/\//, "", ref)
    sub(/^jacob\.pub\//, "", ref)
    zot=""
    if ($2 ~ /^jacob\.pub\//) {
      repo=$2
      sub(/^jacob\.pub\//, "", repo)
      sub(/@[^@]+$/, "", repo)
      sub(/:[^\/:]+$/, "", repo)
      zot=repo substr(ref, index(ref, "@sha256:"))
    }
    print ref, $1, zot
  }
' /work/images.txt > /work/refs.unsorted
sort -u /work/refs.unsorted > /work/refs.txt
if [ ! -s /work/refs.txt ]; then
  echo "no digest-identified images to scan; not updating metrics" >&2
  exit 1
fi
echo "0 0" > /work/counts
cut -d' ' -f1 /work/refs.txt | uniq | while read -r ref; do
  read -r total failed < /work/counts
  total=$((total + 1))
  ids=$(awk -v r="$ref" '$1 == r && !seen[$2]++ {print $2}' /work/refs.txt)
  zot=$(awk -v r="$ref" '$1 == r && NF == 3 {print $3; exit}' /work/refs.txt)
  source=
  if [ -n "$zot" ]; then
    # Scope both credentials and plain HTTP to the private Zot service only.
    if DOCKER_CONFIG="$GRYPE_ZOT_DOCKER_CONFIG" GRYPE_REGISTRY_INSECURE_USE_HTTP=true scan "$GRYPE_ZOT_REGISTRY/$zot"; then
      source=zot
    else
      echo "zot scan failed for $ref; trying upstream: $(tail -c 300 /work/err.txt | tr '\n' ' ')"
    fi
  fi
  if [ -z "$source" ] && scan "$ref"; then
    source=upstream
  fi
  if [ -n "$source" ]; then
    echo "scan succeeded: $ref source=$source"
    for image_id in $ids; do
      echo "grype_image_scan_success{image_id=\"$image_id\"} 1" >> "$out"
      awk -v id="$image_id" '
        { c[$1" "$2]++ }
        ($2 == "fixed") && ($1 == "Critical" || $1 == "High") { d[$1" "$3" "$4" "$5]++ }
        END {
          for (k in c) { split(k, p, " "); printf "grype_image_vulnerabilities{image_id=\"%s\",severity=\"%s\",fix_state=\"%s\"} %d\n", id, p[1], p[2], c[k] }
          for (k in d) { split(k, p, " "); printf "grype_image_vulnerability_fixable{image_id=\"%s\",severity=\"%s\",id=\"%s\",package=\"%s\",version=\"%s\"} 1\n", id, p[1], p[2], p[3], p[4] }
        }' /work/matches.txt >> "$out"
    done
  else
    failed=$((failed + 1))
    for image_id in $ids; do
      echo "grype_image_scan_success{image_id=\"$image_id\"} 0" >> "$out"
    done
    echo "scan failed: $ref: $(tail -c 300 /work/err.txt | tr '\n' ' ')"
  fi
  rm -rf /work/tmp/*
  echo "$total $failed" > /work/counts
done
read -r total failed < /work/counts
{
  echo "grype_scan_images_total $total"
  echo "grype_scan_images_failed_total $failed"
  echo "grype_scan_db_built_timestamp_seconds $(date -u -d "$(echo "$db_built" | sed 's/T/ /;s/Z$//;s/\..*//')" +%s 2>/dev/null || echo 0)"
  echo "grype_scan_last_completion_timestamp_seconds $(date +%s)"
} >> "$out"
sort -o "$out" "$out"
echo "scanned $total images, $failed failed, $(wc -l < "$out") series"
wget -q -O /dev/null --header 'Content-Type: text/plain; version=0.0.4' --post-file "$out" "$push"
