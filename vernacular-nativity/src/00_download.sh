#!/usr/bin/env bash
# Fetch every input used by the analysis into $DATA_DIR (default ./data).
# Needs network access to huggingface.co (+ its CDN) and github.com. About 18 GB in total,
# almost all of it Wikidata labels for Study 2.
set -euo pipefail
DATA_DIR=${DATA_DIR:-data}
mkdir -p "$DATA_DIR"/fb "$DATA_DIR"/slb "$DATA_DIR"/wdl
HF=https://huggingface.co/datasets

# Study 1: FishBase / SeaLifeBase v25.04 (rOpenSci parquet mirror used by rfishbase)
for t in comnames country countrysub countref species language languagecountry languagegroup \
         intrcase alieninvasive families genera ciguafb; do
  curl -sfL -o "$DATA_DIR/fb/$t.parquet" "$HF/cboettig/fishbase/resolve/main/data/fb/v25.04/parquet/$t.parquet"
done
for t in comnames country countrysub countref species language languagecountry intrcase \
         alieninvasive families genera speciesgroups; do
  curl -sfL -o "$DATA_DIR/slb/$t.parquet" "$HF/cboettig/fishbase/resolve/main/data/slb/v25.04/parquet/$t.parquet"
done

# Study 2: WCVP names + distributions (rWCVPdata), converted from .rda to parquet
if [ ! -d "$DATA_DIR/rwcvpdata" ]; then
  GIT_LFS_SKIP_SMUDGE=1 git clone --depth 1 https://github.com/matildabrown/rwcvpdata "$DATA_DIR/rwcvpdata"
fi
python3 - "$DATA_DIR" <<'EOF'
import sys, pyreadr
d = sys.argv[1]
for name in ("wcvp_names", "wcvp_distributions"):
    df = list(pyreadr.read_r(f"{d}/rwcvpdata/data/{name}.rda").values())[0]
    df.to_parquet(f"{d}/{name}.parquet")
EOF

# Study 2: Wikidata entity labels, one file set per language in the homeland table
python3 - "$DATA_DIR" <<'EOF' > "$DATA_DIR/wdl_files.txt"
import csv, json, sys, urllib.request
langs = [r["wikidata_code"] for r in csv.DictReader(open("config/plant_language_homelands.csv"))]
langs += ["la", "zh-hans", "zh-hant", "zh-cn", "zh-tw", "zh-hk", "no", "sr-el", "sr-ec"]
tree = json.load(urllib.request.urlopen(
    "https://huggingface.co/api/datasets/rayliuca/WikidataLabels/tree/main?recursive=true"))
for f in tree:
    if f["type"] == "file" and f["path"].endswith(".parquet") and f["path"].split("/")[0] in langs:
        print(f["path"])
EOF
while read -r p; do
  out="$DATA_DIR/wdl/${p//\//__}"
  [ -s "$out" ] || curl -sfL -o "$out" "$HF/rayliuca/WikidataLabels/resolve/main/$p"
done < "$DATA_DIR/wdl_files.txt"
echo "inputs ready in $DATA_DIR"
