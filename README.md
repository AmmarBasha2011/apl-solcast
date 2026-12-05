# مكتبة solcast للغة APL

مكتبة solcast للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `solcast`.

## التثبيت

```
عمار مكتبة تحميل solcast
```

أو من داخل مشروعك:

```apl
استورد solcast
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `solcast`، فلازم تكون متسطبة:

```
pip install solcast
```

## الكلمات اللي بتضيفها

**52 عنصراً عربياً** (الدوال: 52، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سولكاست_ابي_باندافيابل_ريسبونس` | `solcast.api.PandafiableResponse` | دالة |
| `سولكاست_ابي_باندافيابل_ريسبونس_إلى_بانداس` | `solcast.api.PandafiableResponse.to_pandas` | دالة |
| `سولكاست_ابي_ريسبونس` | `solcast.api.Response` | دالة |
| `سولكاست_ابي_ريسبونس_إلى_قاموس` | `solcast.api.Response.to_dict` | دالة |
| `سولكاست_ابي_كلينت` | `solcast.api.Client` | دالة |
| `سولكاست_ابي_كلينت_احذف` | `solcast.api.Client.delete` | دالة |
| `سولكاست_ابي_كلينت_باتش` | `solcast.api.Client.patch` | دالة |
| `سولكاست_ابي_كلينت_بوت` | `solcast.api.Client.put` | دالة |
| `سولكاست_ابي_كلينت_بوست` | `solcast.api.Client.post` | دالة |
| `سولكاست_ابي_كلينت_جلب` | `solcast.api.Client.get` | دالة |
| `سولكاست_ابي_كلينت_ماك_ورل` | `solcast.api.Client.make_url` | دالة |
| `سولكاست_اجريجاتيونس_فوريكاست` | `solcast.aggregations.forecast` | دالة |
| `سولكاست_اجريجاتيونس_ليف` | `solcast.aggregations.live` | دالة |
| `سولكاست_بف_بوير_سيت_ميسوريمينتس_إنشاء_بف_سوب_ونيت_ميسوريمينتس` | `solcast.pv_power_site_measurements.create_pv_sub_unit_measurements` | دالة |
| `سولكاست_بف_بوير_سيت_ميسوريمينتس_إنشاء_بف_سيت_ميسوريمينتس` | `solcast.pv_power_site_measurements.create_pv_site_measurements` | دالة |
| `سولكاست_بف_بوير_سيت_ميسوريمينتس_احذف_بف_سوب_ونيت_ميسوريمينتس` | `solcast.pv_power_site_measurements.delete_pv_sub_unit_measurements` | دالة |
| `سولكاست_بف_بوير_سيت_ميسوريمينتس_احذف_بف_سيت_ميسوريمينتس` | `solcast.pv_power_site_measurements.delete_pv_site_measurements` | دالة |
| `سولكاست_بف_بوير_سيت_ميسوريمينتس_جلب_بف_سوب_ونيت_ميسوريمينتس` | `solcast.pv_power_site_measurements.get_pv_sub_unit_measurements` | دالة |
| `سولكاست_بف_بوير_سيت_ميسوريمينتس_جلب_بف_سيت_ميسوريمينتس` | `solcast.pv_power_site_measurements.get_pv_site_measurements` | دالة |
| `سولكاست_بف_بوير_سيتيس_إنشاء_بف_بوير_سيت` | `solcast.pv_power_sites.create_pv_power_site` | دالة |
| `سولكاست_بف_بوير_سيتيس_احذف_بف_بوير_سيت` | `solcast.pv_power_sites.delete_pv_power_site` | دالة |
| `سولكاست_بف_بوير_سيتيس_باتش_بف_بوير_سيت` | `solcast.pv_power_sites.patch_pv_power_site` | دالة |
| `سولكاست_بف_بوير_سيتيس_جلب_بف_بوير_سيت` | `solcast.pv_power_sites.get_pv_power_site` | دالة |
| `سولكاست_بف_بوير_سيتيس_حدّث_بف_بوير_سيت` | `solcast.pv_power_sites.update_pv_power_site` | دالة |
| `سولكاست_بف_بوير_سيتيس_قائمة_بف_بوير_سيتيس` | `solcast.pv_power_sites.list_pv_power_sites` | دالة |
| `سولكاست_تمي_رادياتيون_اند_ويثير` | `solcast.tmy.radiation_and_weather` | دالة |
| `سولكاست_تمي_روفتوب_بف_بوير` | `solcast.tmy.rooftop_pv_power` | دالة |
| `سولكاست_فوريكاست_ادفانسيد_بف_بوير` | `solcast.forecast.advanced_pv_power` | دالة |
| `سولكاست_فوريكاست_بريميوم_بف_بوير` | `solcast.forecast.premium_pv_power` | دالة |
| `سولكاست_فوريكاست_بريميوم_ويند_بوير` | `solcast.forecast.premium_wind_power` | دالة |
| `سولكاست_فوريكاست_رادياتيون_اند_ويثير` | `solcast.forecast.radiation_and_weather` | دالة |
| `سولكاست_فوريكاست_روفتوب_بف_بوير` | `solcast.forecast.rooftop_pv_power` | دالة |
| `سولكاست_فوريكاست_سويلينج_كيمبير` | `solcast.forecast.soiling_kimber` | دالة |
| `سولكاست_فوريكاست_سويلينج_هسو` | `solcast.forecast.soiling_hsu` | دالة |
| `سولكاست_ليف_ادفانسيد_بف_بوير` | `solcast.live.advanced_pv_power` | دالة |
| `سولكاست_ليف_رادياتيون_اند_ويثير` | `solcast.live.radiation_and_weather` | دالة |
| `سولكاست_ليف_روفتوب_بف_بوير` | `solcast.live.rooftop_pv_power` | دالة |
| `سولكاست_ليف_سويلينج_كيمبير` | `solcast.live.soiling_kimber` | دالة |
| `سولكاست_ليف_سويلينج_هسو` | `solcast.live.soiling_hsu` | دالة |
| `سولكاست_هيستوريك_ادفانسيد_بف_بوير` | `solcast.historic.advanced_pv_power` | دالة |
| `سولكاست_هيستوريك_رادياتيون_اند_ويثير` | `solcast.historic.radiation_and_weather` | دالة |
| `سولكاست_هيستوريك_روفتوب_بف_بوير` | `solcast.historic.rooftop_pv_power` | دالة |
| `سولكاست_هيستوريك_سويلينج_كيمبير` | `solcast.historic.soiling_kimber` | دالة |
| `سولكاست_هيستوريك_سويلينج_هسو` | `solcast.historic.soiling_hsu` | دالة |
| `سولكاست_ونميتيريد_لوكاتيونس_حمّل_تيست_لوكاتيونس_كورديناتيس` | `solcast.unmetered_locations.load_test_locations_coordinates` | دالة |
| `سولكاست_ونميتيريد_لوكاتيونس_حمّل_تيست_لوكاتيونس_ناميس` | `solcast.unmetered_locations.load_test_locations_names` | دالة |
| `سولكاست_ويند_بوير_سيت_ميسوريمينتس_إنشاء_ويند_سوب_ونيت_ميسوريمينتس` | `solcast.wind_power_site_measurements.create_wind_sub_unit_measurements` | دالة |
| `سولكاست_ويند_بوير_سيت_ميسوريمينتس_إنشاء_ويند_سيت_ميسوريمينتس` | `solcast.wind_power_site_measurements.create_wind_site_measurements` | دالة |
| `سولكاست_ويند_بوير_سيت_ميسوريمينتس_احذف_ويند_سوب_ونيت_ميسوريمينتس` | `solcast.wind_power_site_measurements.delete_wind_sub_unit_measurements` | دالة |
| `سولكاست_ويند_بوير_سيت_ميسوريمينتس_احذف_ويند_سيت_ميسوريمينتس` | `solcast.wind_power_site_measurements.delete_wind_site_measurements` | دالة |
| `سولكاست_ويند_بوير_سيت_ميسوريمينتس_جلب_ويند_سوب_ونيت_ميسوريمينتس` | `solcast.wind_power_site_measurements.get_wind_sub_unit_measurements` | دالة |
| `سولكاست_ويند_بوير_سيت_ميسوريمينتس_جلب_ويند_سيت_ميسوريمينتس` | `solcast.wind_power_site_measurements.get_wind_site_measurements` | دالة |
