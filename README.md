# Poaching in Tanzania: When and Where Do Incidents Cluster?

A small data-analysis project that explores the temporal and spatial pattern of reported
wildlife poaching incidents in Tanzania between 2005 and 2015.

**Author:** Hongkai Lin (林鸿凯) — mc642646
**Status:** Completed

---

## 1. Problem / research question

Protected areas in Tanzania face illegal wildlife poaching, but the raw record of incidents is
only a list of coordinates and dates. This project asks:

> **When and where do reported poaching incidents concentrate in Tanzania, and what does the
> temporal and spatial pattern suggest for where anti-poaching effort should be directed?**

The question matters because patrol effort and funding are limited. If incidents cluster in
specific years, seasons and regions, resources can be targeted rather than spread evenly.

---

## 2. Dataset source and usage permissions

| Item | Detail |
| --- | --- |
| File | `data/poaching_points_cleaned.csv` |
| Records | 268 rows, 6 columns (`id_report`, `date_report`, `description`, `created_date`, `lat`, `lon`) |
| Period | 1 January 2005 - 7 September 2015 |
| Geography | Tanzania (latitude -8.65 to -6.93, longitude 33.44 to 35.40) |
| Source | Public teaching dataset distributed with the **geoplotlib** library examples and used in the CISC7204 course materials |

**Usage permissions:** the file is a publicly distributed, non-personal dataset intended for
educational use. It contains no personal data, credentials or restricted records. It is
reproduced here only for academic coursework and portfolio demonstration. All analysis is
performed on the copy stored in `data/`.

---

## 3. Methods and tools used

**Tools**

- Python 3
- `pandas` - loading, date parsing and aggregation
- `numpy` - numerical handling
- `matplotlib` - all charts

**Methods**

1. **Data preparation** - parse `date_report` (`%m/%d/%Y %I:%M:%S %p`) and `created_date`
   (`%Y/%m/%d %I:%M:%S %p`); derive `year`, `month` and reporting delay; check for missing values.
2. **Temporal analysis** - count incidents per year and per month, and read the shape of the
   resulting distributions rather than only their averages.
3. **Spatial analysis** - plot `lon`/`lat` as a hexagonal density map (`hexbin`) to expose
   clustering that is invisible in a plain list of coordinates.
4. **Interpretation** - connect the observed peaks and clusters to plausible real-world
   explanations (detection and reporting conditions), and state the limits of the evidence.

---

## 4. Key findings and limitation

**Key findings**

1. **Uneven across years.** Two clear peaks - 2012 and 2015, with 46 incidents each - against
   quiet years such as 2006/2007 (7 each) and 2014 (2).
2. **A seasonal cycle.** Incidents peak in **January** and show a **secondary peak in
   July-August**, with the lowest counts in **October-November**. The July-August peak coincides
   with Tanzania's dry season, when thin vegetation makes detection easier.
3. **Spatial clustering.** Incidents concentrate in a western / south-western corridor
   (longitude ~33.5-35.3, latitude ~-8.6 to -7.0) rather than being spread evenly across the
   country.

**Limitation**

The dataset records *reported* incidents, not all incidents, and its two date fields are
internally inconsistent - the median reporting delay is **-25.5 days**, meaning many reports are
dated *before* the incident they describe. The apparent trends should therefore be read as
trends in **reporting and detection**, not necessarily in poaching activity itself. A further
limitation is that only time and location are available; ranger patrol coverage, which would
help explain the spatial clusters, is not included.

---

## 5. Instructions for running the analysis

```bash
# 1. Clone the repository
git clone https://github.com/hastur888/data-science-project.git
cd data-science-project

# 2. (Recommended) create a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install the dependencies
pip install -r requirements.txt

# 4. Run the analysis
python analysis.py
```

The script reads `data/poaching_points_cleaned.csv` and writes three figures into
`visualizations/`:

- `incidents_by_year.png`
- `monthly_pattern.png`
- `spatial_distribution.png`

To reproduce the full narrative instead of the script, open the notebook:

```bash
jupyter notebook data_science_project.ipynb
```

and choose **Run All**.

---

## 6. Repository structure

```
data-science-project/
├── analysis.py                    # standalone analysis script
├── data_science_project.ipynb     # notebook version with narrative and outputs
├── requirements.txt               # dependencies
├── README.md                      # this file
├── data/
│   └── poaching_points_cleaned.csv
└── visualizations/
    ├── incidents_by_year.png
    ├── monthly_pattern.png
    └── spatial_distribution.png
```

---

## 7. Declaration of AI usage

Parts of the code, documentation and analysis narrative in this repository were drafted with
the assistance of an AI LLM. All outputs were reviewed, executed and verified by the author,
who is responsible for the final content.

- Student ID: mc642646
- Student name: Hongkai Lin (林鸿凯)
- Did I use an AI LLM? Yes
- Exact LLM used: _(to be filled in by the author)_
