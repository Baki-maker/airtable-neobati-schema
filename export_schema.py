import json
import os
import re
from pathlib import Path

import requests

BASE_ID = "appnni4RlQ8I4v9yr"
TOKEN = os.environ.get("AIRTABLE_TOKEN")
OUT = Path("airtable")


def safe(name):
    return re.sub(r"\W+", "_", name).strip("_")


def main():
    if not TOKEN:
        raise SystemExit("Variable d'environnement AIRTABLE_TOKEN absente.")
    url = f"https://api.airtable.com/v0/meta/bases/{BASE_ID}/tables"
    resp = requests.get(url, headers={"Authorization": f"Bearer {TOKEN}"}, timeout=30)
    resp.raise_for_status()
    tables = resp.json()["tables"]

    OUT.mkdir(exist_ok=True)
    (OUT / "schema.json").write_text(
        json.dumps(tables, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    names = {t["id"]: t["name"] for t in tables}
    md = ["# Schéma de la base Airtable", ""]
    mermaid = ["```mermaid", "erDiagram"]
    for t in tables:
        md += [f"## {t['name']}", "", "| Champ | Type |", "|---|---|"]
        mermaid.append(f"    {safe(t['name'])} {{")
        for f in t["fields"]:
            md.append(f"| {f['name']} | {f['type']} |")
            mermaid.append(f"        {safe(f['type'])} {safe(f['name'])}")
        md.append("")
        mermaid.append("    }")
    for t in tables:
        for f in t["fields"]:
            linked = f.get("options", {}).get("linkedTableId")
            if f["type"] == "multipleRecordLinks" and linked in names:
                mermaid.append(
                    f"    {safe(t['name'])} }}o--o{{ {safe(names[linked])} : \"{safe(f['name'])}\""
                )
    mermaid.append("```")
    (OUT / "schema.md").write_text(
        "\n".join(md) + "\n" + "\n".join(mermaid) + "\n", encoding="utf-8"
    )
    print(f"{len(tables)} tables exportées dans le dossier {OUT}/")


if __name__ == "__main__":
    main()