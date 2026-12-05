"""Recreate both figures from the HUD 2024 workbooks. Run in the repository root."""
from pathlib import Path
import urllib.request
import argparse
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pyxlsb import open_workbook

DATA = Path("data")
FIG = Path("images")
URL = "https://www.huduser.gov/portal/sites/default/files/xls/"
PIT = "2007-2024-PIT-Counts-by-CoC.xlsb"
HIC = "2007-2024-HIC-Counts-by-CoC.xlsx"

def download():
    DATA.mkdir(exist_ok=True)
    for name in (PIT, HIC):
        path = DATA / name
        if not path.exists():
            temp = path.with_suffix(".download")
            urllib.request.urlretrieve(URL + name, temp)
            if temp.read_bytes()[:2] != b"PK":
                raise ValueError("Expected an Excel workbook: " + name)
            temp.replace(path)

def analyze():
    with open_workbook(str(DATA / PIT)) as book, book.get_sheet("2024") as sheet:
        rows = iter(sheet.rows())
        columns = [str(cell.v) for cell in next(rows)]
        key = columns.index("CoC Number")
        pit = pd.DataFrame([[c.v for c in row] for row in rows
                            if str(row[key].v).startswith("CA-")], columns=columns)
    sample = pit[pit["Count Types"].eq("Sheltered and Unsheltered Count")].copy()
    groups = {"White": "White Only", "Black": "Black, African American, or African Only",
              "Asian": "Asian or Asian American Only", "Native American": "American Indian, Alaska Native, or Indigenous Only",
              "Multi-Racial": "Multi-Racial Only"}
    def by_group(prefix):
        counts = {g: sample[f"{prefix} - {suffix}"].fillna(0) for g, suffix in groups.items()}
        other = ["Middle Eastern or North African Only", "Native Hawaiian or Other Pacific Islander Only"]
        counts["Other"] = sample[[f"{prefix} - {x}" for x in other]].fillna(0).sum(axis=1)
        latin = [x for x in columns if x.startswith(prefix + " - ") and
                 x.replace("Latina/e/o","Latino").endswith(("Hispanic/Latino Only", "and Hispanic/Latino"))]
        assert latin
        counts["Latino"] = sample[latin].fillna(0).sum(axis=1)
        return pd.DataFrame(counts).astype(float)
    u = by_group("Unsheltered Homeless")
    n = u + by_group("Sheltered Total Homeless")
    assert (n.sum(axis=1) == sample["Overall Homeless"]).all()
    rates = (100*u.sum()/n.sum()).sort_values()
    raw = pd.read_excel(DATA/HIC, sheet_name="2024", header=None)
    header = raw.index[raw.iloc[:,0].eq("CoC Number")][0]
    cols = raw.iloc[header].tolist()
    beds = raw.iloc[header+1:, [cols.index("CoC Number"),cols.index("Total Year-Round Beds (ES, TH, SH)")]].copy()
    beds.columns = ["area","beds"]
    area = pd.DataFrame({"area":sample["CoC Number"],"total":n.sum(axis=1),"outside":u.sum(axis=1)})
    area = area.merge(beds[beds.area.isin(area.area)], on="area", validate="one_to_one",how="left")
    assert area.beds.notna().all()
    x = 100 * pd.to_numeric(area.beds)/area.total
    y = 100 * area.outside/area.total
    rho = x.rank().corr(y.rank())
    FIG.mkdir(exist_ok=True)
    fig, ax = plt.subplots(figsize=(9,4.8),layout="constrained")
    bars=ax.barh(rates.index,rates,color=["#ab5736" if g=="Native American" else "#246275" for g in rates.index])
    ax.bar_label(bars,fmt="%.1f%%",padding=5)
    ax.set(xlim=(0,100),xlabel="Unsheltered share of people counted in each group (%)",title="Shelter status across seven groups in California, 2024")
    fig.savefig(FIG/"group-rates.png",dpi=150); plt.close(fig)
    fig,ax=plt.subplots(figsize=(8.5,5),layout="constrained")
    ax.scatter(x,y,color="#246275",alpha=.78)
    ax.set(xlabel="Year-round ES, TH and Safe Haven beds per 100 people counted",ylabel="Unsheltered share (%)",title="Bed inventory and unsheltered share across 37 service areas")
    fig.savefig(FIG/"bed-supply.png",dpi=150);plt.close(fig)
    print(f"CA areas: {len(pit)}; retained: {len(sample)}; non-empty cells: {int((n>0).sum().sum())}; people: {int(n.sum().sum()):,}")
    print(rates.round(1).to_string()); print(f"Spearman rank correlation: {rho:.3f}")

if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--download",action="store_true")
    if parser.parse_args().download: download()
    analyze()
