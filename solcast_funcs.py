"""مولّد تلقائياً — مكتبة solcast لـ APL.

مكتبة solcast للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية solcast، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SOLCAST_FUNCS = {
    "سولكاست_ابي_باندافيابل_ريسبونس": "solcast.api.PandafiableResponse",
    "سولكاست_ابي_باندافيابل_ريسبونس_إلى_بانداس": "solcast.api.PandafiableResponse.to_pandas",
    "سولكاست_ابي_ريسبونس": "solcast.api.Response",
    "سولكاست_ابي_ريسبونس_إلى_قاموس": "solcast.api.Response.to_dict",
    "سولكاست_ابي_كلينت": "solcast.api.Client",
    "سولكاست_ابي_كلينت_احذف": "solcast.api.Client.delete",
    "سولكاست_ابي_كلينت_باتش": "solcast.api.Client.patch",
    "سولكاست_ابي_كلينت_بوت": "solcast.api.Client.put",
    "سولكاست_ابي_كلينت_بوست": "solcast.api.Client.post",
    "سولكاست_ابي_كلينت_جلب": "solcast.api.Client.get",
    "سولكاست_ابي_كلينت_ماك_ورل": "solcast.api.Client.make_url",
    "سولكاست_اجريجاتيونس_فوريكاست": "solcast.aggregations.forecast",
    "سولكاست_اجريجاتيونس_ليف": "solcast.aggregations.live",
    "سولكاست_بف_بوير_سيت_ميسوريمينتس_إنشاء_بف_سوب_ونيت_ميسوريمينتس": "solcast.pv_power_site_measurements.create_pv_sub_unit_measurements",
    "سولكاست_بف_بوير_سيت_ميسوريمينتس_إنشاء_بف_سيت_ميسوريمينتس": "solcast.pv_power_site_measurements.create_pv_site_measurements",
    "سولكاست_بف_بوير_سيت_ميسوريمينتس_احذف_بف_سوب_ونيت_ميسوريمينتس": "solcast.pv_power_site_measurements.delete_pv_sub_unit_measurements",
    "سولكاست_بف_بوير_سيت_ميسوريمينتس_احذف_بف_سيت_ميسوريمينتس": "solcast.pv_power_site_measurements.delete_pv_site_measurements",
    "سولكاست_بف_بوير_سيت_ميسوريمينتس_جلب_بف_سوب_ونيت_ميسوريمينتس": "solcast.pv_power_site_measurements.get_pv_sub_unit_measurements",
    "سولكاست_بف_بوير_سيت_ميسوريمينتس_جلب_بف_سيت_ميسوريمينتس": "solcast.pv_power_site_measurements.get_pv_site_measurements",
    "سولكاست_بف_بوير_سيتيس_إنشاء_بف_بوير_سيت": "solcast.pv_power_sites.create_pv_power_site",
    "سولكاست_بف_بوير_سيتيس_احذف_بف_بوير_سيت": "solcast.pv_power_sites.delete_pv_power_site",
    "سولكاست_بف_بوير_سيتيس_باتش_بف_بوير_سيت": "solcast.pv_power_sites.patch_pv_power_site",
    "سولكاست_بف_بوير_سيتيس_جلب_بف_بوير_سيت": "solcast.pv_power_sites.get_pv_power_site",
    "سولكاست_بف_بوير_سيتيس_حدّث_بف_بوير_سيت": "solcast.pv_power_sites.update_pv_power_site",
    "سولكاست_بف_بوير_سيتيس_قائمة_بف_بوير_سيتيس": "solcast.pv_power_sites.list_pv_power_sites",
    "سولكاست_تمي_رادياتيون_اند_ويثير": "solcast.tmy.radiation_and_weather",
    "سولكاست_تمي_روفتوب_بف_بوير": "solcast.tmy.rooftop_pv_power",
    "سولكاست_فوريكاست_ادفانسيد_بف_بوير": "solcast.forecast.advanced_pv_power",
    "سولكاست_فوريكاست_بريميوم_بف_بوير": "solcast.forecast.premium_pv_power",
    "سولكاست_فوريكاست_بريميوم_ويند_بوير": "solcast.forecast.premium_wind_power",
    "سولكاست_فوريكاست_رادياتيون_اند_ويثير": "solcast.forecast.radiation_and_weather",
    "سولكاست_فوريكاست_روفتوب_بف_بوير": "solcast.forecast.rooftop_pv_power",
    "سولكاست_فوريكاست_سويلينج_كيمبير": "solcast.forecast.soiling_kimber",
    "سولكاست_فوريكاست_سويلينج_هسو": "solcast.forecast.soiling_hsu",
    "سولكاست_ليف_ادفانسيد_بف_بوير": "solcast.live.advanced_pv_power",
    "سولكاست_ليف_رادياتيون_اند_ويثير": "solcast.live.radiation_and_weather",
    "سولكاست_ليف_روفتوب_بف_بوير": "solcast.live.rooftop_pv_power",
    "سولكاست_ليف_سويلينج_كيمبير": "solcast.live.soiling_kimber",
    "سولكاست_ليف_سويلينج_هسو": "solcast.live.soiling_hsu",
    "سولكاست_هيستوريك_ادفانسيد_بف_بوير": "solcast.historic.advanced_pv_power",
    "سولكاست_هيستوريك_رادياتيون_اند_ويثير": "solcast.historic.radiation_and_weather",
    "سولكاست_هيستوريك_روفتوب_بف_بوير": "solcast.historic.rooftop_pv_power",
    "سولكاست_هيستوريك_سويلينج_كيمبير": "solcast.historic.soiling_kimber",
    "سولكاست_هيستوريك_سويلينج_هسو": "solcast.historic.soiling_hsu",
    "سولكاست_ونميتيريد_لوكاتيونس_حمّل_تيست_لوكاتيونس_كورديناتيس": "solcast.unmetered_locations.load_test_locations_coordinates",
    "سولكاست_ونميتيريد_لوكاتيونس_حمّل_تيست_لوكاتيونس_ناميس": "solcast.unmetered_locations.load_test_locations_names",
    "سولكاست_ويند_بوير_سيت_ميسوريمينتس_إنشاء_ويند_سوب_ونيت_ميسوريمينتس": "solcast.wind_power_site_measurements.create_wind_sub_unit_measurements",
    "سولكاست_ويند_بوير_سيت_ميسوريمينتس_إنشاء_ويند_سيت_ميسوريمينتس": "solcast.wind_power_site_measurements.create_wind_site_measurements",
    "سولكاست_ويند_بوير_سيت_ميسوريمينتس_احذف_ويند_سوب_ونيت_ميسوريمينتس": "solcast.wind_power_site_measurements.delete_wind_sub_unit_measurements",
    "سولكاست_ويند_بوير_سيت_ميسوريمينتس_احذف_ويند_سيت_ميسوريمينتس": "solcast.wind_power_site_measurements.delete_wind_site_measurements",
    "سولكاست_ويند_بوير_سيت_ميسوريمينتس_جلب_ويند_سوب_ونيت_ميسوريمينتس": "solcast.wind_power_site_measurements.get_wind_sub_unit_measurements",
    "سولكاست_ويند_بوير_سيت_ميسوريمينتس_جلب_ويند_سيت_ميسوريمينتس": "solcast.wind_power_site_measurements.get_wind_site_measurements",
}

SOLCAST_CONSTS = {
}

IMPORT_MODULES = ['solcast', 'solcast.aggregations', 'solcast.api', 'solcast.forecast', 'solcast.historic', 'solcast.live', 'solcast.pv_power_site_measurements', 'solcast.pv_power_sites', 'solcast.tmy', 'solcast.unmetered_locations', 'solcast.wind_power_site_measurements']
IMPORT_CHECK = r"(?<![\w.])(?:solcast)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SOLCAST_HELP = [
    "# solcast - مكتبة solcast للغة APL",
]

_SOLCAST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _solcast_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SOLCAST_CONSTS:
        return SOLCAST_CONSTS[word]
    if word in SOLCAST_FUNCS:
        return SOLCAST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SOLCAST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SOLCAST_TOKEN.sub(_solcast_replace, text)
