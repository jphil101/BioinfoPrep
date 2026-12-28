#!/usr/bin/env bash
# Fetch every input used by the analysis into $DATA_DIR (default ./data).
# Needs network access to huggingface.co (+ its CDN), github.com, raw.githubusercontent.com and
# s3.amazonaws.com (GBIF open data). About 18 GB in total, almost all of it Wikidata labels.
set -euo pipefail
DATA_DIR=${DATA_DIR:-data}
mkdir -p "$DATA_DIR"/fb "$DATA_DIR"/slb "$DATA_DIR"/wdl
HF=https://huggingface.co/datasets

# Study 1: FishBase / SeaLifeBase v25.04 (rOpenSci parquet mirror used by rfishbase)
for t in comnames country countrysub countref species language languagecountry languagegroup \
         intrcase alieninvasive families genera ciguafb \
         occurrence ecosystem ecosystemcountry countecosystem ecosystemref gazetteer countrysubref synonyms; do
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
# India addendum: languages of config/india_language_states.csv not already in the plant table
langs += [r["wikidata_code"] for r in csv.DictReader(open("config/india_language_states.csv")) if r["wikidata_code"]]
langs += ["new", "dty", "pi"]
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
# India addendum and G8: polygons
mkdir -p "$DATA_DIR/geo"
GH=https://raw.githubusercontent.com
curl -sfL -o "$DATA_DIR/geo/ne_10m_admin_1_states_provinces.geojson" \
  "$GH/nvkelso/natural-earth-vector/master/geojson/ne_10m_admin_1_states_provinces.geojson"
curl -sfL -o "$DATA_DIR/geo/level3.geojson" "$GH/tdwg/wgsrpd/master/geojson/level3.geojson"

# India addendum: GBIF occurrence snapshot (AWS open data, read in place; ~10 min, writes
# about 60 MB of aggregated Indian plant and fish records to $OUT_DIR/gbif_india)
python3 src/11_gbif_india.py 2026-12-01 12
echo "inputs ready in $DATA_DIR"
