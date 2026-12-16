# Source from the repository root:  . tools/env.sh
# Exports every variable from .env (or .env.example) as an ABSOLUTE path, so that scripts
# can be run from their own scripts/ folder, which is how all of them were run.
ROOT=$(pwd)
F=.env; [ -f "$F" ] || F=.env.example
while IFS='=' read -r k v; do
  case "$k" in ''|\#*) continue;; esac
  v=${v%%#*}; v=$(printf '%s' "$v" | sed 's/[[:space:]]*$//')
  case "$v" in /*|[0-9]*) ;; *) v="$ROOT/$v";; esac
  export "$k=$v"
done < "$F"
echo "environment loaded from $F (root $ROOT)"
