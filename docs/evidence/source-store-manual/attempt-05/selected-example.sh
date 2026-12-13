set -eu
umask 077
pattern=/private/tmp/origins-man.XXXXXX
scratch=$(mktemp -d "$pattern")
store="$scratch/store"
sha=ba7816bf8f01cfea414140de5dae2223
sha="${sha}b00361a396177a9cb410ff61f20015ad"
printf %s abc > "$scratch/input"
sh tools/source-store.sh init "$store"
sh tools/source-store.sh put "$store" \
    "$sha" 3 "$scratch/input"
sh tools/source-store.sh verify "$store" "$sha" 3
sh tools/source-store.sh get "$store" "$sha" 3 \
    > "$scratch/output"
cmp "$scratch/input" "$scratch/output"

printf "Retained root: %s\n" "$scratch"
set +e
wrong="0${sha#?}"
sh tools/source-store.sh put "$store" \
    "$wrong" 3 "$scratch/input"

result=$?
set -e
[ "$result" -eq 2 ]
[ ! -e "$store/objects/$wrong" ]
sh tools/source-store.sh verify "$store" "$sha" 3
