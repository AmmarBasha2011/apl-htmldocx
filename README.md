# مكتبة htmldocx للغة APL

مكتبة htmldocx للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `htmldocx`.

## التثبيت

```
عمار مكتبة تحميل htmldocx
```

أو من داخل مشروعك:

```apl
استورد htmldocx
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `htmldocx`، فلازم تكون متسطبة:

```
pip install htmldocx
```

## الكلمات اللي بتضيفها

**34 عنصراً عربياً** (الدوال: 31، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `هتملدوكس_ه_2_د_احذف_آخر_وكورينك` | `htmldocx.h2d.remove_last_occurence` | دالة |
| `هتملدوكس_ه_2_د_احذف_باراجراف` | `htmldocx.h2d.delete_paragraph` | دالة |
| `هتملدوكس_ه_2_د_احذف_وهيتيسباك` | `htmldocx.h2d.remove_whitespace` | دالة |
| `هتملدوكس_ه_2_د_جلب_فيلينام_فروم_ورل` | `htmldocx.h2d.get_filename_from_url` | دالة |
| `هتملدوكس_ه_2_د_فيتش_يماج` | `htmldocx.h2d.fetch_image` | دالة |
| `هتملدوكس_ه_2_د_هتمل_إلى_دوكس` | `htmldocx.h2d.HtmlToDocx` | دالة |
| `هتملدوكس_ه_2_د_هتمل_إلى_دوكس_أضف_ستيليس_إلى_باراجراف` | `htmldocx.h2d.HtmlToDocx.add_styles_to_paragraph` | دالة |
| `هتملدوكس_ه_2_د_هتمل_إلى_دوكس_أضف_ستيليس_إلى_شغّل` | `htmldocx.h2d.HtmlToDocx.add_styles_to_run` | دالة |
| `هتملدوكس_ه_2_د_هتمل_إلى_دوكس_أضف_هتمل_إلى_دوكومينت` | `htmldocx.h2d.HtmlToDocx.add_html_to_document` | دالة |
| `هتملدوكس_ه_2_د_هتمل_إلى_دوكس_أضف_هتمل_إلى_سيل` | `htmldocx.h2d.HtmlToDocx.add_html_to_cell` | دالة |
| `هتملدوكس_ه_2_د_هتمل_إلى_دوكس_أضف_يماج_إلى_سيل` | `htmldocx.h2d.HtmlToDocx.add_image_to_cell` | دالة |
| `هتملدوكس_ه_2_د_هتمل_إلى_دوكس_انسخ_سيتينجس_فروم` | `htmldocx.h2d.HtmlToDocx.copy_settings_from` | دالة |
| `هتملدوكس_ه_2_د_هتمل_إلى_دوكس_بارس_قاموس_نص` | `htmldocx.h2d.HtmlToDocx.parse_dict_string` | دالة |
| `هتملدوكس_ه_2_د_هتمل_إلى_دوكس_بارس_هتمل_ملف` | `htmldocx.h2d.HtmlToDocx.parse_html_file` | دالة |
| `هتملدوكس_ه_2_د_هتمل_إلى_دوكس_بارس_هتمل_نص` | `htmldocx.h2d.HtmlToDocx.parse_html_string` | دالة |
| `هتملدوكس_ه_2_د_هتمل_إلى_دوكس_جلب_تابل_ديمينسيونس` | `htmldocx.h2d.HtmlToDocx.get_table_dimensions` | دالة |
| `هتملدوكس_ه_2_د_هتمل_إلى_دوكس_جلب_تابل_روس` | `htmldocx.h2d.HtmlToDocx.get_table_rows` | دالة |
| `هتملدوكس_ه_2_د_هتمل_إلى_دوكس_جلب_تابل_كولومنس` | `htmldocx.h2d.HtmlToDocx.get_table_columns` | دالة |
| `هتملدوكس_ه_2_د_هتمل_إلى_دوكس_جلب_تابليس` | `htmldocx.h2d.HtmlToDocx.get_tables` | دالة |
| `هتملدوكس_ه_2_د_هتمل_إلى_دوكس_جلب_سيل_هتمل` | `htmldocx.h2d.HtmlToDocx.get_cell_html` | دالة |
| `هتملدوكس_ه_2_د_هتمل_إلى_دوكس_شغّل_بروسيس` | `htmldocx.h2d.HtmlToDocx.run_process` | دالة |
| `هتملدوكس_ه_2_د_هتمل_إلى_دوكس_ضبط_ينيتيال_اترس` | `htmldocx.h2d.HtmlToDocx.set_initial_attrs` | دالة |
| `هتملدوكس_ه_2_د_هتمل_إلى_دوكس_هاندل_بيانات` | `htmldocx.h2d.HtmlToDocx.handle_data` | دالة |
| `هتملدوكس_ه_2_د_هتمل_إلى_دوكس_هاندل_تابل` | `htmldocx.h2d.HtmlToDocx.handle_table` | دالة |
| `هتملدوكس_ه_2_د_هتمل_إلى_دوكس_هاندل_ستارتاج` | `htmldocx.h2d.HtmlToDocx.handle_starttag` | دالة |
| `هتملدوكس_ه_2_د_هتمل_إلى_دوكس_هاندل_لي` | `htmldocx.h2d.HtmlToDocx.handle_li` | دالة |
| `هتملدوكس_ه_2_د_هتمل_إلى_دوكس_هاندل_لينك` | `htmldocx.h2d.HtmlToDocx.handle_link` | دالة |
| `هتملدوكس_ه_2_د_هتمل_إلى_دوكس_هاندل_يمج` | `htmldocx.h2d.HtmlToDocx.handle_img` | دالة |
| `هتملدوكس_ه_2_د_هتمل_إلى_دوكس_هاندل_يندتاج` | `htmldocx.h2d.HtmlToDocx.handle_endtag` | دالة |
| `هتملدوكس_ه_2_د_هتمل_إلى_دوكس_يجنور_نيستيد_تابليس` | `htmldocx.h2d.HtmlToDocx.ignore_nested_tables` | دالة |
| `هتملدوكس_ه_2_د_هل_ورل` | `htmldocx.h2d.is_url` | دالة |
| `هتملدوكس_ه_2_د_LIST_يندينت` | `htmldocx.h2d.LIST_INDENT` | ثابت |
| `هتملدوكس_ه_2_د_MAX_يندينت` | `htmldocx.h2d.MAX_INDENT` | ثابت |
| `هتملدوكس_ه_2_د_يندينت` | `htmldocx.h2d.INDENT` | ثابت |
