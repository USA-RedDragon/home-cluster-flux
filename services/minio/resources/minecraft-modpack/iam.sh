#!/bin/sh
set -eu

# mc can echo credentials, including on failure. Log only the command group.
run() {
  if ! mc "$@" >/dev/null 2>&1; then
    echo "Failed: mc $1 $2" >&2
    exit 1
  fi
}

attach() {
  if ! info=$(mc admin user info local "$2" --json 2>/dev/null); then
    echo "Failed: mc admin user info" >&2
    exit 1
  fi
  case "$info" in
    *"\"$1\""* | *"\"$1,"* | *",$1\""* | *",$1,"*) return ;;
    *) run admin policy attach local "$1" --user "$2" ;;
  esac
}

run alias set local http://minio.minio.svc:9000 "$MINIO_ROOT_USER" "$MINIO_ROOT_PASSWORD"
run mb --ignore-existing local/minecraft-modpack
run anonymous set none local/minecraft-modpack
run admin policy create local minecraft-modpack-read /scripts/minecraft-modpack-read.json
run admin user add local "$READER_ACCESS_KEY" "$READER_SECRET_KEY"
attach minecraft-modpack-read "$READER_ACCESS_KEY"
