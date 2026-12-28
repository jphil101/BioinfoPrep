"""Build the sourced regional dataset (long + wide), the crosswalk and the contiguity matrix.

Every value carries: source, locator (table/page/URL), verification flag.
  VERIFIED   = the number was read in the primary/full-text source during this session
  SECONDARY  = reported by a secondary source, or read only via a search-engine excerpt of the source
  UNVERIFIED = derived from third-party files whose construction could not be checked (exploratory only)
Never interpolate: missing values are simply absent (NA in the wide file).

Run:  python3 -I build_dataset.py   (from this folder)
"""
import os
import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "raw_inputs")

rows = []


def add(unit, unit_type, variable, value, unit_of_measure, year, source, locator, verification, notes=""):
    rows.append(dict(unit=unit, unit_type=unit_type, variable=variable, value=value,
                     measure=unit_of_measure, year=year, source=source, locator=locator,
                     verification=verification, notes=notes))


# ---------------------------------------------------------------------------
# 1. OUTCOME: IHDS-II (2011-12) % households saying someone in the household practises untouchability
#    Question (household questionnaire): "Does anyone in your family practise untouchability?";
#    if No: "Would it be a problem if a Scheduled Caste person entered your kitchen or used your utensils?"
#    The NCAER/Indian Express headline state figures combine both items (yes to either) - see notes.
# ---------------------------------------------------------------------------
NCAER = ("NCAER press note / Indian Express 29 Nov 2014, 'Biggest caste survey: One in four Indians admit to "
         "practising untouchability' (IHDS-II, A. Thorat & O. Joshi)")
NCAER_URL = ("https://ncaer.org/publication/biggest-caste-survey-one-in-four-indians-admit-to-practising-untouchability/ ; "
             "http://castemumbai.tiss.edu/wp-content/uploads/2015/04/Caste-survey-Delhi.pdf")
ihds = {
    "Madhya Pradesh": 53, "Himachal Pradesh": 50, "Chhattisgarh": 48, "Rajasthan": 47, "Bihar": 47,
    "Uttar Pradesh": 43, "Uttarakhand": 40, "Andhra Pradesh": 10, "Maharashtra": 4, "Kerala": 2,
    "West Bengal": 1,
}
for s, v in ihds.items():
    add(s, "state2011", "ihds_untouch_pct", v, "% households (all-India sample, rural+urban)", "2011-12",
        NCAER, NCAER_URL, "SECONDARY",
        "Read via search-engine excerpts of the NCAER page and Indian Express clipping; NCAER site blocked in this session.")
add("Haryana", "state2011", "ihds_untouch_pct", 24, "% households", "2011-12",
    "The Tribune (Karnal, 1 Mar 2020) 'Untouchability prevalent in 24% households: Survey', quoting Amit Thorat (IHDS-II)",
    "https://www.tribuneindia.com/news/haryana/untouchability-prevalent-in-24-households-survey-49611", "SECONDARY",
    "Newspaper quoting the IHDS author; definition (item A vs A-or-B) not stated.")
add("Odisha", "state2011", "ihds_untouch_pct", 43, "% households", "2011-12",
    "Deshpande & Ramachandran, 'Discriminatory Social Norms and Early Childhood Development' (Ashoka Univ. WP 87; JEBO 2025)",
    "https://dp.ashoka.edu.in/ash/wpaper/paper87_0.pdf (text: state at 75th percentile (Odisha) 43%)", "SECONDARY",
    "Quoted as 75th-percentile state; base (rural/all, item definition) may differ from NCAER figures.")
add("Nagaland", "state2011", "ihds_untouch_pct", 7, "% households", "2011-12",
    "Deshpande & Ramachandran (Ashoka WP 87 / JEBO 2025)",
    "https://dp.ashoka.edu.in/ash/wpaper/paper87_0.pdf (text: state at 25th percentile (Nagaland) 7%)", "SECONDARY",
    "Quoted as 25th-percentile state; base may differ.")
add("India", "nation", "ihds_untouch_pct", 27, "% households", "2011-12", NCAER, NCAER_URL, "SECONDARY",
    "30% rural, 20% urban (NCAER release, via search excerpt).")
add("India-rural", "nation", "ihds_untouch_A_pct", 24, "% rural households, item A only", "2011-12",
    "Spears & Thorat 2019, Econ Dev Cult Change 67(4):725, Table 1", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10923561/",
    "VERIFIED", "Untouchability A = directly reports practising untouchability.")
add("India-rural", "nation", "ihds_untouch_B_pct", 31, "% rural households, item A or B", "2011-12",
    "Spears & Thorat 2019, Table 1", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10923561/", "VERIFIED",
    "Untouchability B = A plus 'problem if SC person enters kitchen / shares utensils'.")

# ---------------------------------------------------------------------------
# 2. EXPOSURE: 1918 influenza deaths per 1,000 (to 30 Nov 1918) by British province
# ---------------------------------------------------------------------------
GUHA = "Guha S. 2020, 'India in the pandemic age', Indian Economic Review 55(Suppl 1), Table 1 (compiled from official 1921 report)"
GUHA_URL = "https://pmc.ncbi.nlm.nih.gov/articles/PMC7427269/ (Table 1)"
flu = {"Central Provinces and Berar": (13916, 790820, 56.8), "Delhi": (417, 23175, 55.6),
       "Bombay": (19587, 900000, 45.9), "Punjab": (19337, 816317, 42.2), "North-West Frontier": (2041, 82000, 40.0),
       "United Provinces": (46821, 1072671, 22.9), "Madras": (40006, 509667, 12.7), "Assam": (6052, 69113, 11.4),
       "Bihar and Orissa": (34490, 359482, 10.3), "Burma": (9856, 60000, 6.0), "Bengal": (45329, 213098, 4.7)}
for p, (pop, deaths, rate) in flu.items():
    add(p, "province1918", "flu1918_deaths_per_1000", rate, "deaths per 1,000 (1911 pop.), to 30 Nov 1918", "1918",
        GUHA, GUHA_URL, "VERIFIED", f"1911 pop (000s)={pop}; est. deaths={deaths}")
add("Bombay", "province1918", "flu1918_deaths_per_1000_alt", 54.9, "deaths per 1,000 (provincial)", "1918",
    "Chandra & Kassens-Noor 2014, BMC Infect Dis 14:510, citing Sanitary Commissioner 1920",
    "https://pmc.ncbi.nlm.nih.gov/articles/PMC4262128/", "VERIFIED",
    "Alternative (full-epidemic) Bombay Presidency figure; differs from 45.9 (to 30 Nov) above.")

# Community-disaggregated 1918 influenza mortality, Bombay city (per 1,000)
PHIP = "Phipson 1923 (p.517) as quoted in Singh M. 2021, South Asia Research 41(1):35-52"
PHIP_URL = "https://journals.sagepub.com/doi/10.1177/0262728020966096"
for grp, v in {"Europeans": 8.3, "Parsees": 9.0, "Eurasians": 11.9, "Jews": 14.8, "Indian Christians": 18.4,
               "Caste Hindus": 18.9, "Muslims": 19.2, "Low-caste Hindus": 61.6}.items():
    add(f"Bombay city: {grp}", "community", "flu1918_bombay_city_deaths_per_1000", v, "deaths per 1,000", "1918",
        PHIP, PHIP_URL, "SECONDARY", "Read via search excerpt of Singh 2021; original Phipson 1923 not seen.")

# ---------------------------------------------------------------------------
# 3. COVARIATES from Census 2011 district Primary Census Abstract (GitHub mirror of Kaggle file)
#    Aggregated to state; national totals reproduce official SC 16.6% and Hindu 79.8%.
#    Sanitation columns in the mirror do NOT reproduce official totals -> not used.
# ---------------------------------------------------------------------------
CEN_SRC = "Census of India 2011 district PCA via GitHub mirror nishusharma1608/India-Census-2011-Analysis (india-districts-census-2011.csv)"
CEN_URL = "https://github.com/nishusharma1608/India-Census-2011-Analysis"
NAME = {"ANDHRA PRADESH": "Andhra Pradesh", "ASSAM": "Assam", "BIHAR": "Bihar", "CHHATTISGARH": "Chhattisgarh",
        "GOA": "Goa", "GUJARAT": "Gujarat", "HARYANA": "Haryana", "HIMACHAL PRADESH": "Himachal Pradesh",
        "JAMMU AND KASHMIR": "Jammu and Kashmir", "JHARKHAND": "Jharkhand", "KARNATAKA": "Karnataka",
        "KERALA": "Kerala", "MADHYA PRADESH": "Madhya Pradesh", "MAHARASHTRA": "Maharashtra",
        "ORISSA": "Odisha", "PUNJAB": "Punjab", "RAJASTHAN": "Rajasthan", "TAMIL NADU": "Tamil Nadu",
        "UTTAR PRADESH": "Uttar Pradesh", "UTTARAKHAND": "Uttarakhand", "WEST BENGAL": "West Bengal",
        "NCT OF DELHI": "Delhi", "NAGALAND": "Nagaland", "MANIPUR": "Manipur", "MIZORAM": "Mizoram",
        "MEGHALAYA": "Meghalaya", "TRIPURA": "Tripura", "SIKKIM": "Sikkim", "ARUNACHAL PRADESH": "Arunachal Pradesh"}
cen = pd.read_csv(os.path.join(RAW, "india-districts-census-2011.csv"))
HS = ["Household_size_1_person_Households", "Household_size_2_persons_Households", "Household_size_3_persons_Households",
      "Household_size_4_persons_Households", "Household_size_5_persons_Households",
      "Household_size_6_8_persons_Households", "Household_size_9_persons_and_above_Households"]
cen = cen.assign(HH_total=cen[HS].sum(axis=1))  # = 246,692,667 nationally = official 2011 HLO household count
OPEN = "Not_having_latrine_facility_within_the_premises_Alternative_source_Open_Households"
cols = ["Population", "Literate", "SC", "ST", "Hindus", "HH_total", OPEN]
g = cen.groupby("State name")[cols].sum()
for k, s in NAME.items():
    r = g.loc[k]
    vals = {"pop2011": (r.Population, "persons"),
            "sc_share2011": (round(100 * r.SC / r.Population, 2), "% of population"),
            "st_share2011": (round(100 * r.ST / r.Population, 2), "% of population"),
            "hindu_share2011": (round(100 * r.Hindus / r.Population, 2), "% of population"),
            "crude_literacy2011": (round(100 * r.Literate / r.Population, 2),
                                   "literates / total population (crude, all ages; official rate uses age 7+)"),
            "open_defecation_hh2011": (round(100 * r[OPEN] / r.HH_total, 2),
                                       "% of households with no latrine and defecating in the open (Census HLO 2011)")}
    for v, (x, m) in vals.items():
        note = "Computed this session by summing districts; mirror not the official site."
        if v == "open_defecation_hh2011":
            note += (" Denominator = sum of household-size columns (=246,692,667, the official HLO total); the mirror's"
                     " 'Households' column is inflated (330.8M) and is NOT used. Validation: national 49.84% (official 49.8%),"
                     " Kerala 3.8, Bihar 75.8, Jharkhand 77.0, Odisha 76.6 match independently reported census figures.")
        add(s, "state2011", v, x, m, "2011", CEN_SRC, CEN_URL, "SECONDARY", note)

# ---------------------------------------------------------------------------
# 4. EXPLORATORY OUTCOME: SC households reporting they EXPERIENCED untouchability (IHDS-II item TR4C),
#    unweighted, aggregated from a third-party district collapse (GitHub ravindarkmahto/IHDS-Spatial-Visualization).
#    Districts whose names occur in >1 state are dropped. UNVERIFIED (no survey weights; construction unchecked).
# ---------------------------------------------------------------------------
m = pd.read_stata(os.path.join(RAW, "ihds_tr4c_district_merged_thirdparty.dta"), convert_categoricals=False)
dup = m.groupby("DISTRICT").ST_NM.nunique()
m = m[m.total_responses.notna() & ~m.DISTRICT.isin(dup[dup > 1].index) & (m.ST_NM.astype(str).str.len() > 0)]
gg = m.groupby("ST_NM").agg(n=("total_responses", "sum"), yes=("SC_Experiencing_untouchability", "sum"))
TR_NAME = {"Jammu & Kashmir": "Jammu and Kashmir"}
for st, r in gg.iterrows():
    if r.n < 50:
        continue  # too few respondents to report
    add(TR_NAME.get(st, st), "state2011", "ihds_sc_experienced_untouch_pct_unweighted", round(100 * r.yes / r.n, 1),
        "% of responding (mostly SC) households, unweighted", "2011-12",
        "Third-party district collapse of IHDS-II TR4C", "https://github.com/ravindarkmahto/IHDS-Spatial-Visualization",
        "UNVERIFIED", f"n responses={int(r.n)}; no weights; exploratory only")


# ---------------------------------------------------------------------------
# 5. COVARIATE: vegetarian share, age 15+, SRS Baseline Survey 2014 (Registrar General of India)
#    Read only via secondary reproductions; conflicting values -> NA.
# ---------------------------------------------------------------------------
VEG_SRC = "SRS Baseline Survey 2014 (RGI), reproduced by Beauty Without Cruelty India / HuffPost India 2016 / Millennium Post"
VEG_URL = ("https://bwc-india.org/Web/Awareness/LearnAbout/Vegetarianism.html ; "
           "https://www.huffpost.com/archive/in/entry/how-india-eats_n_10434374")
veg = {"Rajasthan": 74.9, "Haryana": 69.25, "Punjab": 66.75, "Gujarat": 60.95, "Madhya Pradesh": 50.6,
       "Uttar Pradesh": 47.1, "Maharashtra": 40.2, "Delhi": 39.5, "Jammu and Kashmir": 31.45, "Uttarakhand": 27.35,
       "Karnataka": 21.1, "Chhattisgarh": 17.95, "Bihar": 7.55, "Kerala": 3.0, "Odisha": 2.65}
for st, v in veg.items():
    add(st, "state2011", "vegetarian_share2014", v, "% of persons aged 15+ vegetarian", "2014", VEG_SRC, VEG_URL,
        "SECONDARY", "Odisha 2.65 vs 2.7 in another reproduction; Haryana 60.25 in one garbled table (69.25 used: complement of 30.75 non-veg)."
        if st in ("Odisha", "Haryana") else "")
add("West Bengal", "state2011", "vegetarian_share2014", 1.45, "% of persons aged 15+ vegetarian", "2014",
    "SRS Baseline 2014 via Millennium Post: 98.7% of men and 98.4% of women non-vegetarian",
    "https://www.millenniumpost.in/kolkata/over-95-bengal-residents-steer-clear-of-veg-food-survey-299739", "SECONDARY",
    "Computed here as 100 - mean(98.7, 98.4); unweighted by sex.")
# Himachal Pradesh: sources conflict (26.25 vs >40% vs 70%) -> NA.  AP, TN, Jharkhand, Assam: not confirmed -> NA.

# ---------------------------------------------------------------------------
# 6. EXPOSURE: plague deaths by province, from the monthly Chief Sanitary Commissioner series transcribed by
#    Tennant et al. 2020 (Proc R Soc B 287:20200538; data github.com/wtennant/plague_india). VERIFIED (data file read).
#    E2a = cumulative deaths 1898-1918 per 1,000 population (1911). Bengal's pre-1912 series includes Bihar & Orissa,
#          so Bengal + Bihar & Orissa (+ Eastern Bengal & Assam 1905-11) are pooled into ONE exposure unit.
#    E2b = mean annual deaths per 1,000 person-years 1912-1918 (boundaries identical to the 1918 provinces).
#    'Province + capital city' series are summed (city series are reported separately in the source).
# ---------------------------------------------------------------------------
PL_SRC = "Tennant, Tildesley, Spencer & Keeling 2020, Proc R Soc B 287:20200538 (Chief Sanitary Commissioner monthly plague deaths)"
PL_URL = "https://github.com/wtennant/plague_india (Data/india_plague.csv); paper https://pmc.ncbi.nlm.nih.gov/articles/PMC7341932/"
pl = pd.read_csv(os.path.join(RAW, "india_plague_tennant2020.csv"))
pl = pl[pl.YEAR <= 1918]
E2A_UNITS = {  # exposure unit -> list of (PROVINCE_STATE, NATIVE) series
    "Punjab": [("Punjab", 0)],
    "United Provinces": [("North West Province", 0), ("United Province Of Agra And Oudh", 0)],
    "Bombay": [("Bombay Presidency", 0), ("Bombay City", 0)],
    "Central Provinces and Berar": [("Central Province", 0), ("Berar", 0), ("Central Province And Berar", 0)],
    "Madras": [("Madras Presidency", 0), ("Madras City", 0)],
    "Bengal + Bihar and Orissa (pooled)": [("Bengal", 0), ("Calcutta City", 0), ("Bihar And Orissa", 0),
                                           ("Eastern Bengal And Assam", 0)],
    "Assam": [("Assam", 0)],
    "North-West Frontier": [("North West Frontier Province", 0)],
    "Rajputana Agency": [("Rajputana Agency", 1)], "Hyderabad": [("Hyderabad", 1)], "Mysore": [("Mysore", 1)],
    "Central India Agency": [("Central India Agency", 1)], "Jammu and Kashmir (state)": [("Jammu And Kashmir", 1)],
}
E2A_POP = {  # 1911 population denominators (persons) taken from the same file (January 1911 rows; B&O: Jan 1912)
    k: None for k in E2A_UNITS}


def popval(name, native, year):
    r = pl[(pl.PROVINCE_STATE == name) & (pl.NATIVE == native) & (pl.YEAR == year) & (pl.MONTH == "January")]
    return float(r.POPULATION.iloc[0]) if len(r) else np.nan


for unit, series in E2A_UNITS.items():
    deaths = sum(pl[(pl.PROVINCE_STATE == n) & (pl.NATIVE == nat)].CASES.sum() for n, nat in series)
    if unit == "Bengal + Bihar and Orissa (pooled)":
        pop = popval("Bengal", 0, 1911) + popval("Bihar And Orissa", 0, 1912)
        pnote = "pop = Bengal Jan-1911 + Bihar&Orissa Jan-1912 (first year B&O reported)"
    elif unit == "Assam":
        pop = popval("Assam", 0, 1912); pnote = "pop = Jan-1912 (Assam re-created 1912)"
    else:
        pop = sum(popval(n, nat, 1911) for n, nat in series if not np.isnan(popval(n, nat, 1911)))
        pnote = "pop = Jan-1911 rows summed"
    add(unit, "plague_unit", "plague_cum_1898_1918_per_1000", round(1000 * deaths / pop, 2),
        "cumulative plague deaths 1898-1918 per 1,000 (1911 pop.)", "1898-1918", PL_SRC, PL_URL, "VERIFIED",
        f"deaths={int(deaths)}; {pnote}; series={series}")

E2B_UNITS = {"Punjab": [("Punjab", 0)], "United Provinces": [("United Province Of Agra And Oudh", 0)],
             "Bombay": [("Bombay Presidency", 0), ("Bombay City", 0)],
             "Central Provinces and Berar": [("Central Province And Berar", 0)],
             "Madras": [("Madras Presidency", 0), ("Madras City", 0)], "Bengal": [("Bengal", 0), ("Calcutta City", 0)],
             "Bihar and Orissa": [("Bihar And Orissa", 0)], "Assam": [("Assam", 0)], "Delhi": [("Delhi", 0)],
             "North-West Frontier": [("North West Frontier Province", 0)], "Rajputana Agency": [("Rajputana Agency", 1)],
             "Hyderabad": [("Hyderabad", 1)], "Mysore": [("Mysore", 1)], "Central India Agency": [("Central India Agency", 1)],
             "Jammu and Kashmir (state)": [("Jammu And Kashmir", 1)]}
for unit, series in E2B_UNITS.items():
    sub = pd.concat([pl[(pl.PROVINCE_STATE == n) & (pl.NATIVE == nat) & (pl.YEAR >= 1912)] for n, nat in series])
    deaths = sub.CASES.sum()
    py = sum(pl[(pl.PROVINCE_STATE == n) & (pl.NATIVE == nat) & (pl.YEAR >= 1912)].POPULATION.sum() / 12
             for n, nat in series)
    add(unit, "province1918", "plague_rate_1912_1918_per_1000py", round(1000 * deaths / py, 3),
        "plague deaths per 1,000 person-years, 1912-1918", "1912-1918", PL_SRC, PL_URL, "VERIFIED",
        f"deaths={int(deaths)}; person-years={py:.0f}")

# ---------------------------------------------------------------------------
# 7. IHDS-II breakdowns by caste and religion of respondent household (national)
# ---------------------------------------------------------------------------
for grp, v in {"Brahmin": 52, "OBC": 33, "Forward castes (non-Brahmin)": 24, "Scheduled Castes": 15,
               "Scheduled Tribes": 22, "Hindu": 30, "Sikh": 23, "Muslim": 18, "Christian": 5,
               "Jain (small n; 'not conclusive')": 35}.items():
    add(f"India: {grp}", "group", "ihds_untouch_pct_by_group", v, "% households", "2011-12", NCAER, NCAER_URL,
        "SECONDARY", "Read via search excerpts of NCAER 'Biggest caste survey' / 'Mapping exclusion' pages.")

# SARI 2016 (Coffey, Hathi, Khurana & Thorat 2018 EPW 53(1)); non-SC/ST/Muslim respondents; household practises
SARI_SRC = "SARI (Coffey, Hathi, Khurana & Thorat 2018, EPW 53(1) 'Explicit prejudice'), via secondary summaries"
add("Delhi", "state2011", "sari_untouch_pct_nonSC_Hindu", 39, "% non-Dalit Hindu households", "2016", SARI_SRC,
    "https://journals.library.brandeis.edu/index.php/caste/article/download/172/25/697", "SECONDARY",
    "RICE Institute summary gives ~40%")
add("Uttar Pradesh", "state2011", "sari_untouch_pct_nonSC_Hindu", 48, "% non-Dalit Hindu households", "2016", SARI_SRC,
    "https://journals.library.brandeis.edu/index.php/caste/article/download/172/25/697", "SECONDARY",
    "RICE Institute: >60% in rural UP")
add("Rajasthan", "state2011", "sari_untouch_pct_nonSC_Hindu", 50, "% non-Dalit Hindu households (approx. 'about half')",
    "2016", SARI_SRC, "https://journals.library.brandeis.edu/index.php/caste/article/download/172/25/697", "SECONDARY",
    "'about half' - approximate")

# Historical: distance pollution documented for Cochin/Travancore/Malabar (Kerala)
add("Kerala", "state2011", "hist_distance_pollution_documented", 1, "1 = distance-pollution rules documented", "1901",
    "Cochin Census 1901 (24 ft Kammalans; 36 ft Ezhavas etc.; 64 ft Pulayans/Parayans) as quoted in secondary literature; "
    "Madras Govt Museum Bulletin on Nayadis of Malabar",
    "https://govtmuseumchennai.org/uploads/topics/16527880645930.pdf", "SECONDARY",
    "Other states not coded: insufficient verified sources this session -> H2 not testable.")

# ---------------------------------------------------------------------------
# 8. CROSSWALK  (2011 state -> exposure units)  and  CONTIGUITY
# ---------------------------------------------------------------------------
XW = [  # state, zonal council region, flu1918 province, flu quality, plague E2a unit, plague E2b unit, plague quality, note
 ("Jammu and Kashmir", "Northern", None, "none", "Jammu and Kashmir (state)", "Jammu and Kashmir (state)", "dominant", "Princely state; no 1918 influenza figure in Guha Table 1"),
 ("Himachal Pradesh", "Northern", "Punjab", "mixed", "Punjab", "Punjab", "mixed", "Kangra/Shimla were British Punjab; most hill areas were princely Punjab Hill States"),
 ("Punjab", "Northern", "Punjab", "dominant", "Punjab", "Punjab", "dominant", "Princely Patiala etc. were a minority share"),
 ("Haryana", "Northern", "Punjab", "dominant", "Punjab", "Punjab", "dominant", "Ambala/Hisar/Rohtak/Karnal/Gurgaon divisions of British Punjab"),
 ("Delhi", "Northern", "Delhi", "dominant", "Punjab", "Delhi", "mixed", "Delhi was in Punjab until 1912; E2a uses Punjab"),
 ("Rajasthan", "Northern", None, "none", "Rajputana Agency", "Rajputana Agency", "dominant", "Rajputana princely states; Ajmer-Merwara (British) <5% of population"),
 ("Uttar Pradesh", "Central", "United Provinces", "dominant", "United Provinces", "United Provinces", "dominant", "Rampur, Benares, Tehri states small"),
 ("Uttarakhand", "Central", "United Provinces", "dominant", "United Provinces", "United Provinces", "dominant", "Kumaon & Dehradun British; Tehri Garhwal princely"),
 ("Madhya Pradesh", "Central", "Central Provinces and Berar", "mixed", "Central Provinces and Berar", "Central Provinces and Berar", "mixed", "Mahakoshal was CP; Malwa/Gwalior/Bhopal/Bundelkhand/Rewa were Central India Agency (princely)"),
 ("Chhattisgarh", "Central", "Central Provinces and Berar", "dominant", "Central Provinces and Berar", "Central Provinces and Berar", "dominant", "Chhattisgarh division of CP; feudatory states (Bastar, Surguja...) were a minority"),
 ("Bihar", "Eastern", "Bihar and Orissa", "dominant", "Bengal + Bihar and Orissa (pooled)", "Bihar and Orissa", "dominant", "Part of Bengal Presidency until 1912"),
 ("Jharkhand", "Eastern", "Bihar and Orissa", "dominant", "Bengal + Bihar and Orissa (pooled)", "Bihar and Orissa", "dominant", "Chota Nagpur division"),
 ("Odisha", "Eastern", "Bihar and Orissa", "mixed", "Bengal + Bihar and Orissa (pooled)", "Bihar and Orissa", "mixed", "Orissa division + Orissa feudatory states + Ganjam/Koraput from Madras"),
 ("West Bengal", "Eastern", "Bengal", "dominant", "Bengal + Bihar and Orissa (pooled)", "Bengal", "dominant", "Cooch Behar princely small"),
 ("Gujarat", "Western", "Bombay", "mixed", "Bombay", "Bombay", "mixed", "British districts + Baroda + Kathiawar/Cutch states (large princely share)"),
 ("Maharashtra", "Western", "Bombay", "dominant", "Bombay", "Bombay", "dominant", "Western Maharashtra/Konkan/Khandesh = Bombay; Vidarbha = CP&Berar; Marathwada = Hyderabad"),
 ("Goa", "Western", None, "none", None, None, "none", "Portuguese India"),
 ("Andhra Pradesh", "Southern", "Madras", "mixed", "Madras", "Madras", "mixed", "Undivided AP: coastal Andhra & Rayalaseema = Madras; Telangana = Hyderabad"),
 ("Karnataka", "Southern", None, "none", "Mysore", "Mysore", "mixed", "Mysore princely state core; N. Karnataka = Bombay; Bellary/S. Kanara = Madras; NE = Hyderabad"),
 ("Kerala", "Southern", None, "none", None, None, "none", "Travancore & Cochin (princely, ~2/3) + Malabar (Madras); no princely series"),
 ("Tamil Nadu", "Southern", "Madras", "dominant", "Madras", "Madras", "dominant", "Pudukkottai princely small"),
 ("Assam", "North-Eastern", "Assam", "dominant", "Assam", "Assam", "dominant", "1918 Assam province incl. Sylhet (now Bangladesh)"),
 ("Nagaland", "North-Eastern", "Assam", "mixed", "Assam", "Assam", "mixed", "Naga Hills district of Assam (excluded area; weak registration)"),
]
xw = pd.DataFrame(XW, columns=["state2011", "region_zonal_council", "flu1918_province", "flu_mapping",
                               "plague_E2a_unit", "plague_E2b_unit", "plague_mapping", "note"])
xw.to_csv(os.path.join(HERE, "province_state_crosswalk.csv"), index=False)

EDGES = [("Jammu and Kashmir", "Himachal Pradesh"), ("Jammu and Kashmir", "Punjab"), ("Himachal Pradesh", "Punjab"),
         ("Himachal Pradesh", "Haryana"), ("Himachal Pradesh", "Uttarakhand"), ("Himachal Pradesh", "Uttar Pradesh"),
         ("Punjab", "Haryana"), ("Punjab", "Rajasthan"), ("Haryana", "Rajasthan"), ("Haryana", "Uttar Pradesh"),
         ("Haryana", "Delhi"), ("Delhi", "Uttar Pradesh"), ("Uttarakhand", "Uttar Pradesh"),
         ("Uttar Pradesh", "Rajasthan"), ("Uttar Pradesh", "Madhya Pradesh"), ("Uttar Pradesh", "Chhattisgarh"),
         ("Uttar Pradesh", "Jharkhand"), ("Uttar Pradesh", "Bihar"), ("Rajasthan", "Madhya Pradesh"),
         ("Rajasthan", "Gujarat"), ("Madhya Pradesh", "Chhattisgarh"), ("Madhya Pradesh", "Maharashtra"),
         ("Madhya Pradesh", "Gujarat"), ("Chhattisgarh", "Jharkhand"), ("Chhattisgarh", "Odisha"),
         ("Chhattisgarh", "Andhra Pradesh"), ("Chhattisgarh", "Maharashtra"), ("Gujarat", "Maharashtra"),
         ("Maharashtra", "Andhra Pradesh"), ("Maharashtra", "Karnataka"), ("Maharashtra", "Goa"), ("Goa", "Karnataka"),
         ("Karnataka", "Andhra Pradesh"), ("Karnataka", "Tamil Nadu"), ("Karnataka", "Kerala"), ("Kerala", "Tamil Nadu"),
         ("Tamil Nadu", "Andhra Pradesh"), ("Andhra Pradesh", "Odisha"), ("Odisha", "Jharkhand"),
         ("Odisha", "West Bengal"), ("Jharkhand", "Bihar"), ("Jharkhand", "West Bengal"), ("Bihar", "West Bengal"),
         ("West Bengal", "Assam"), ("Assam", "Nagaland")]
states = xw.state2011.tolist()
W = pd.DataFrame(0, index=states, columns=states)
for a, b in EDGES:
    W.loc[a, b] = W.loc[b, a] = 1
W.to_csv(os.path.join(HERE, "contiguity_matrix.csv"))

long = pd.DataFrame(rows)
long.to_csv(os.path.join(HERE, "india_regional_dataset.csv"), index=False)
print("long rows:", len(long))
print(long.groupby(["variable", "verification"]).size().to_string())

# ---------------------------------------------------------------------------
# 9. WIDE analysis file (state rows). Province-level exposures attached through the crosswalk.
# ---------------------------------------------------------------------------
st = long[long.unit_type == "state2011"].pivot_table(index="unit", columns="variable", values="value", aggfunc="first")
ver = long[long.unit_type == "state2011"].pivot_table(index="unit", columns="variable", values="verification", aggfunc="first")
wide = xw.set_index("state2011").join(st, how="left")
flu_map = long[long.variable == "flu1918_deaths_per_1000"].set_index("unit").value
e2a = long[long.variable == "plague_cum_1898_1918_per_1000"].set_index("unit").value
e2b = long[long.variable == "plague_rate_1912_1918_per_1000py"].set_index("unit").value
wide["flu1918"] = wide.flu1918_province.map(flu_map)
wide["plague_cum"] = wide.plague_E2a_unit.map(e2a)
wide["plague_1912_18"] = wide.plague_E2b_unit.map(e2b)
wide["ihds_untouch_pct_verification"] = ver.get("ihds_untouch_pct")
wide.index.name = "state2011"
wide.to_csv(os.path.join(HERE, "india_regional_dataset_wide.csv"))
print(wide[["ihds_untouch_pct", "flu1918", "plague_cum", "plague_1912_18", "vegetarian_share2014",
            "open_defecation_hh2011", "crude_literacy2011"]].to_string())
