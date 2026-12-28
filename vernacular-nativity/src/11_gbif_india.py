"""Extract every Indian plant and fish occurrence from the GBIF monthly snapshot on AWS.

GBIF publishes its full occurrence index as ~10,000 single-row-group parquet files on the
public `gbif-open-data-us-east-1` bucket. Reading the whole thing (275 GB) is unnecessary:
for each file we fetch only the footer and the three small dictionary-encoded columns
`countrycode`, `kingdom`, `class`; only files that hold at least one Indian plant or
non-tetrapod chordate (fish) record get their species / place columns fetched.

Output: $OUT_DIR/gbif_india/part-*.parquet, one row per (species, place, record type) with
a record count. Restartable: files already processed are listed in done.txt.

Usage: python 11_gbif_india.py [snapshot, default 2026-12-01] [workers, default 12]
"""
import os, re, sys, time, threading, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor, as_completed
import pyarrow as pa, pyarrow.parquet as pq, pyarrow.compute as pc
import fsspec

SNAP = sys.argv[1] if len(sys.argv) > 1 else "2026-12-01"
WORKERS = int(sys.argv[2]) if len(sys.argv) > 2 else 12
BUCKET = "https://gbif-open-data-us-east-1.s3.amazonaws.com"
OUT = os.path.join(os.environ.get("OUT_DIR", "out"), "gbif_india")
os.makedirs(OUT, exist_ok=True)
TETRAPODS = {"Aves", "Mammalia", "Reptilia", "Squamata", "Testudines", "Crocodylia", "Amphibia"}
KEEP = ["kingdom", "phylum", "class", "order", "family", "genus", "species", "taxonrank",
        "stateprovince", "decimallatitude", "decimallongitude", "coordinateuncertaintyinmeters",
        "year", "basisofrecord", "establishmentmeans", "occurrencestatus", "datasetkey"]


def list_keys():
    pre = f"occurrence/{SNAP}/occurrence.parquet/"
    keys, tok = [], None
    while True:
        u = f"{BUCKET}/?list-type=2&prefix={pre}&max-keys=1000"
        if tok:
            u += "&continuation-token=" + urllib.parse.quote(tok)
        x = urllib.request.urlopen(u, timeout=60).read().decode()
        keys += re.findall(r"<Key>([^<]*)</Key>", x)
        m = re.search(r"<NextContinuationToken>([^<]*)</NextContinuationToken>", x)
        if not m:
            return keys
        tok = m.group(1)


fs = fsspec.filesystem("https", client_kwargs={"trust_env": True})


def process(key):
    for attempt in range(5):
        try:
            with fs.open(f"{BUCKET}/{key}", "rb", block_size=1 << 20, cache_type="readahead") as f:
                pf = pq.ParquetFile(f)
                out = []
                for rg in range(pf.metadata.num_row_groups):
                    t = pf.read_row_group(rg, columns=["countrycode", "kingdom", "phylum", "class"])
                    m = pc.equal(t["countrycode"], "IN")
                    plant = pc.equal(t["kingdom"], "Plantae")
                    fish = pc.and_(pc.equal(t["phylum"], "Chordata"),
                                   pc.invert(pc.is_in(t["class"], pa.array(sorted(TETRAPODS)))))
                    m = pc.and_(m, pc.or_(plant, fish))
                    m = pc.fill_null(m, False)
                    if not pc.any(m).as_py():
                        continue
                    full = pf.read_row_group(rg, columns=KEEP).filter(m)
                    out.append(full)
                return key, (pa.concat_tables(out) if out else None)
        except Exception as e:  # network hiccups: back off and retry
            err = e
            time.sleep(2 ** attempt)
    raise RuntimeError(f"{key}: {err}")


def aggregate(t):
    """Collapse to unique (species, place, record type) rows with counts to keep output small."""
    import pandas as pd
    d = t.to_pandas()
    d = d[d.species.notna() & (d.species != "")]
    d["lat"] = d.decimallatitude.round(3)
    d["lon"] = d.decimallongitude.round(3)
    d["unc_km"] = (d.coordinateuncertaintyinmeters / 1000).round(0)
    g = ["kingdom", "phylum", "class", "order", "family", "genus", "species", "stateprovince", "lat", "lon",
         "unc_km", "basisofrecord", "establishmentmeans", "occurrencestatus", "datasetkey"]
    d = d.groupby(g, dropna=False).agg(n=("year", "size"), year_min=("year", "min"),
                                        year_max=("year", "max")).reset_index()
    return d


def main():
    keys = list_keys()
    done_path = os.path.join(OUT, "done.txt")
    done = set(open(done_path).read().split()) if os.path.exists(done_path) else set()
    todo = [k for k in keys if k not in done]
    print(f"{len(keys)} files, {len(todo)} to do", flush=True)
    buf, nbuf, part = [], 0, len([p for p in os.listdir(OUT) if p.startswith("part-")])
    t0 = time.time()
    pending = []  # keys whose rows are still in memory: marked done only once written

    def flush(dl):
        nonlocal buf, nbuf, part, pending
        import pandas as pd
        if buf:
            pd.concat(buf).to_parquet(os.path.join(OUT, f"part-{part:04d}.parquet"))
            part += 1
        dl.write("".join(k + "\n" for k in pending))
        dl.flush()
        buf, nbuf, pending = [], 0, []

    with ThreadPoolExecutor(WORKERS) as ex, open(done_path, "a") as dl:
        futs = {ex.submit(process, k): k for k in todo}
        for i, fu in enumerate(as_completed(futs), 1):
            key, tab = fu.result()
            if tab is not None and tab.num_rows:
                buf.append(aggregate(tab))
                nbuf += tab.num_rows
            pending.append(key)
            if nbuf > 2_000_000:
                flush(dl)
            if i % 200 == 0:
                el = time.time() - t0
                print(f"{i}/{len(todo)} files  {el/60:.1f} min  eta {el/i*(len(todo)-i)/60:.1f} min", flush=True)
        flush(dl)
    print("done", flush=True)


if __name__ == "__main__":
    main()
