"""python3 build.py au  -> au.json (all pages of that group, in order)"""
import importlib, json, sys
group = sys.argv[1]
mods = {"au": ["au_perth", "au_sydney", "au_melbourne", "au_brisbane", "au_adelaide", "au_country"],
        "ca": ["ca_toronto", "ca_vancouver", "ca_montreal", "ca_ottawa", "ca_calgary", "ca_edmonton", "ca_country", "nz_auckland", "nz_country"],
        "us1": ["us_los_angeles", "us_orange_county", "us_san_diego", "us_san_francisco", "us_seattle", "us_houston"],
        "us2": ["us_dallas", "us_chicago", "us_boston", "us_atlanta", "us_washington_dc", "us_new_york", "us_country"],
        "de": ["de_berlin", "de_hamburg", "de_munich", "de_frankfurt", "de_cologne", "de_dusseldorf", "de_stuttgart", "de_country",
               "at_vienna", "at_country", "ch_zurich", "ch_country"],
        "eu": ["uk_london", "uk_manchester", "uk_country", "nl_amsterdam", "nl_rotterdam", "nl_the_hague", "nl_country",
               "be_brussels", "be_country", "fr_paris", "fr_country", "it_milan", "it_country"],
        "nord": ["se_stockholm", "se_gothenburg", "se_malmo", "se_country", "no_oslo", "no_country", "dk_copenhagen", "dk_country"],
        "me": ["tr_istanbul", "tr_ankara", "tr_country", "ae_dubai", "ae_abu_dhabi", "ae_country", "am_yerevan", "am_country"]}[group]
pages = []
for m in mods:
    try:
        pages += importlib.import_module(m).PAGES
    except ModuleNotFoundError as e:
        print("skip", m, e)
json.dump(pages, open(group + ".json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(pages), "pages ->", group + ".json")
