#!/usr/bin/env bash

# This script caches the Kubernetes and Flux schemas, then validates
# manifests and kustomize overlays using kubeconform.
# This script is meant to be run locally and in CI before the changes
# are merged on the main branch that's synced by Flux.
# Set TMPDIR for scratch and SCHEMA_CACHE_DIR to keep the bundle between runs.

# Copyright 2023 The Flux authors. All rights reserved.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

# Prerequisites
# - yq v4.34
# - kustomize v5.0
# - kubeconform v0.6

set -o errexit
set -o pipefail

# mirror kustomize-controller build options
kustomize_flags=("--load-restrictor=LoadRestrictionsNone")
kustomize_config="kustomization.yaml"

schema_work=$(mktemp -d)
archive_tmp=
trap 'rm -f -- "$archive_tmp"; rm -rf -- "$schema_work"' EXIT
schema_cache=${SCHEMA_CACHE_DIR:-$schema_work}
mkdir -p "$schema_cache"
schema_archive="$schema_cache/$(date -u +%F).tar.zst"

if [[ ! -f "$schema_archive" ]]; then
  echo "INFO - Downloading Kubernetes OpenAPI schemas"
  if ! (
    export GIT_HTTP_MAX_RETRIES=2 GIT_HTTP_RETRY_AFTER=1 GIT_HTTP_MAX_RETRY_TIME=5
    timeout 90s git clone --quiet --depth 1 --filter=blob:none --no-checkout \
      https://github.com/yannh/kubernetes-json-schema.git "$schema_work/kubernetes" &&
    git -C "$schema_work/kubernetes" sparse-checkout set master-standalone-strict &&
    timeout 90s git -C "$schema_work/kubernetes" checkout --quiet
  ); then
    echo "ERROR - Could not download Kubernetes OpenAPI schemas" >&2
    exit 1
  fi

  echo "INFO - Downloading Flux OpenAPI schemas"
  mkdir -p "$schema_work/flux/master-standalone-strict"
  curl --fail --silent --show-error --location --retry 2 --retry-max-time 65 --max-time 30 \
    --output "$schema_work/flux.tar.gz" https://github.com/fluxcd/flux2/releases/latest/download/crd-schemas.tar.gz
  tar zxf "$schema_work/flux.tar.gz" -C "$schema_work/flux/master-standalone-strict"

  (
    cd "$schema_work"
    sha256sum kubernetes/master-standalone-strict/*.json flux/master-standalone-strict/*.json > schema-checksums
  )
  archive_tmp=$(mktemp "$schema_cache/.schemas.XXXXXXXX")
  tar --zstd -cf "$archive_tmp" -C "$schema_work" schema-checksums kubernetes/master-standalone-strict flux
  mv -f -- "$archive_tmp" "$schema_archive"
else
  echo "INFO - Using cached Kubernetes and Flux OpenAPI schemas"
fi

mkdir "$schema_work/registry"
tar --zstd -xf "$schema_archive" -C "$schema_work/registry"
if ! (
  cd "$schema_work/registry" &&
  [[ -s kubernetes/master-standalone-strict/namespace-v1.json && -s flux/master-standalone-strict/helmrelease-helm-v2.json ]] &&
  sha256sum --check --strict --quiet schema-checksums
); then
  echo "ERROR - Incomplete or corrupt schema bundle: $schema_archive" >&2
  exit 1
fi

# Preserve diagnostics for resources with no published schema and SOPS Secrets.
kubeconform_flags=("-skip=Secret")
kubeconform_config=("-strict" "-ignore-missing-schemas" "-schema-location" "$schema_work/registry/kubernetes" "-schema-location" "$schema_work/registry/flux" "-verbose")

{
  # Only validate tracked files, not leftover worktrees or generated files.
  git ls-files -z -- ':(glob)**/*.yaml' ':(exclude).github' ':(exclude,glob)**/.pre-commit-config.yaml' ':(exclude,glob)**/kustomizeconfig.yaml' ':(exclude,glob)**/*-values.yaml' ':(exclude,glob)**/values.yaml' | sed -z 's|^|./|' | while IFS= read -r -d $'\0' file; do
    echo "INFO - Validating $file"
    yq e 'true' "$file" > /dev/null
    kubeconform "${kubeconform_flags[@]}" "${kubeconform_config[@]}" "$file"
  done

  echo "INFO - Validating kustomize overlays"
  git ls-files -z -- ":(glob)**/$kustomize_config" | sed -z 's|^|./|' | while IFS= read -r -d $'\0' file; do
    echo "INFO - Validating kustomization ${file/%$kustomize_config}"
    kustomize build "${file/%$kustomize_config}" "${kustomize_flags[@]}" | \
      kubeconform "${kubeconform_flags[@]}" "${kubeconform_config[@]}"
  done
} | awk '
  / skipped$/ { skipped[$(NF-1)]++ }
  { print }
  END {
    for (kind in skipped)
      printf "INFO - Skipped %d %s resource(s)\n", skipped[kind], kind
  }
'
