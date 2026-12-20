#!/bin/sh
set -eu

# mc can echo user names and credentials, including on failure.
run() {
  if ! mc "$@" >/dev/null 2>&1; then
    echo "Failed: mc $1 $2" >&2
    exit 1
  fi
}

attach() {
  info=$(mc admin user info local "$2" --json 2>/dev/null) || exit 1
  case "$info" in
    *"\"$1\""* | *"\"$1,"* | *",$1\""* | *",$1,"*) return ;;
    *) run admin policy attach local "$1" --user "$2" ;;
  esac
}

run alias set local http://minio.minio.svc:9000 "$MINIO_ROOT_USER" "$MINIO_ROOT_PASSWORD"
run mb --ignore-existing local/thaw-artifacts
run anonymous set none local/thaw-artifacts
run version enable local/thaw-artifacts
run admin policy create local thaw-artifacts-write /policies/thaw-artifacts-write.json
run admin policy create local thaw-artifacts-read /policies/thaw-artifacts-read.json
run admin user add local "$WRITER_ACCESS_KEY" "$WRITER_SECRET_KEY"
run admin user add local "$READER_ACCESS_KEY" "$READER_SECRET_KEY"
attach thaw-artifacts-write "$WRITER_ACCESS_KEY"
attach thaw-artifacts-read "$READER_ACCESS_KEY"
