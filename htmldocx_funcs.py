"""مولّد تلقائياً — مكتبة htmldocx لـ APL.

مكتبة htmldocx للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية htmldocx، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HTMLDOCX_FUNCS = {
    "هتملدوكس_ه_2_د_احذف_آخر_وكورينك": "htmldocx.h2d.remove_last_occurence",
    "هتملدوكس_ه_2_د_احذف_باراجراف": "htmldocx.h2d.delete_paragraph",
    "هتملدوكس_ه_2_د_احذف_وهيتيسباك": "htmldocx.h2d.remove_whitespace",
    "هتملدوكس_ه_2_د_جلب_فيلينام_فروم_ورل": "htmldocx.h2d.get_filename_from_url",
    "هتملدوكس_ه_2_د_فيتش_يماج": "htmldocx.h2d.fetch_image",
    "هتملدوكس_ه_2_د_هتمل_إلى_دوكس": "htmldocx.h2d.HtmlToDocx",
    "هتملدوكس_ه_2_د_هتمل_إلى_دوكس_أضف_ستيليس_إلى_باراجراف": "htmldocx.h2d.HtmlToDocx.add_styles_to_paragraph",
    "هتملدوكس_ه_2_د_هتمل_إلى_دوكس_أضف_ستيليس_إلى_شغّل": "htmldocx.h2d.HtmlToDocx.add_styles_to_run",
    "هتملدوكس_ه_2_د_هتمل_إلى_دوكس_أضف_هتمل_إلى_دوكومينت": "htmldocx.h2d.HtmlToDocx.add_html_to_document",
    "هتملدوكس_ه_2_د_هتمل_إلى_دوكس_أضف_هتمل_إلى_سيل": "htmldocx.h2d.HtmlToDocx.add_html_to_cell",
    "هتملدوكس_ه_2_د_هتمل_إلى_دوكس_أضف_يماج_إلى_سيل": "htmldocx.h2d.HtmlToDocx.add_image_to_cell",
    "هتملدوكس_ه_2_د_هتمل_إلى_دوكس_انسخ_سيتينجس_فروم": "htmldocx.h2d.HtmlToDocx.copy_settings_from",
    "هتملدوكس_ه_2_د_هتمل_إلى_دوكس_بارس_قاموس_نص": "htmldocx.h2d.HtmlToDocx.parse_dict_string",
    "هتملدوكس_ه_2_د_هتمل_إلى_دوكس_بارس_هتمل_ملف": "htmldocx.h2d.HtmlToDocx.parse_html_file",
    "هتملدوكس_ه_2_د_هتمل_إلى_دوكس_بارس_هتمل_نص": "htmldocx.h2d.HtmlToDocx.parse_html_string",
    "هتملدوكس_ه_2_د_هتمل_إلى_دوكس_جلب_تابل_ديمينسيونس": "htmldocx.h2d.HtmlToDocx.get_table_dimensions",
    "هتملدوكس_ه_2_د_هتمل_إلى_دوكس_جلب_تابل_روس": "htmldocx.h2d.HtmlToDocx.get_table_rows",
    "هتملدوكس_ه_2_د_هتمل_إلى_دوكس_جلب_تابل_كولومنس": "htmldocx.h2d.HtmlToDocx.get_table_columns",
    "هتملدوكس_ه_2_د_هتمل_إلى_دوكس_جلب_تابليس": "htmldocx.h2d.HtmlToDocx.get_tables",
    "هتملدوكس_ه_2_د_هتمل_إلى_دوكس_جلب_سيل_هتمل": "htmldocx.h2d.HtmlToDocx.get_cell_html",
    "هتملدوكس_ه_2_د_هتمل_إلى_دوكس_شغّل_بروسيس": "htmldocx.h2d.HtmlToDocx.run_process",
    "هتملدوكس_ه_2_د_هتمل_إلى_دوكس_ضبط_ينيتيال_اترس": "htmldocx.h2d.HtmlToDocx.set_initial_attrs",
    "هتملدوكس_ه_2_د_هتمل_إلى_دوكس_هاندل_بيانات": "htmldocx.h2d.HtmlToDocx.handle_data",
    "هتملدوكس_ه_2_د_هتمل_إلى_دوكس_هاندل_تابل": "htmldocx.h2d.HtmlToDocx.handle_table",
    "هتملدوكس_ه_2_د_هتمل_إلى_دوكس_هاندل_ستارتاج": "htmldocx.h2d.HtmlToDocx.handle_starttag",
    "هتملدوكس_ه_2_د_هتمل_إلى_دوكس_هاندل_لي": "htmldocx.h2d.HtmlToDocx.handle_li",
    "هتملدوكس_ه_2_د_هتمل_إلى_دوكس_هاندل_لينك": "htmldocx.h2d.HtmlToDocx.handle_link",
    "هتملدوكس_ه_2_د_هتمل_إلى_دوكس_هاندل_يمج": "htmldocx.h2d.HtmlToDocx.handle_img",
    "هتملدوكس_ه_2_د_هتمل_إلى_دوكس_هاندل_يندتاج": "htmldocx.h2d.HtmlToDocx.handle_endtag",
    "هتملدوكس_ه_2_د_هتمل_إلى_دوكس_يجنور_نيستيد_تابليس": "htmldocx.h2d.HtmlToDocx.ignore_nested_tables",
    "هتملدوكس_ه_2_د_هل_ورل": "htmldocx.h2d.is_url",
}

HTMLDOCX_CONSTS = {
    "هتملدوكس_ه_2_د_LIST_يندينت": "htmldocx.h2d.LIST_INDENT",
    "هتملدوكس_ه_2_د_MAX_يندينت": "htmldocx.h2d.MAX_INDENT",
    "هتملدوكس_ه_2_د_يندينت": "htmldocx.h2d.INDENT",
}

IMPORT_MODULES = ['htmldocx', 'htmldocx.h2d']
IMPORT_CHECK = r"(?<![\w.])(?:htmldocx)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HTMLDOCX_HELP = [
    "# htmldocx - مكتبة htmldocx للغة APL",
]

_HTMLDOCX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _htmldocx_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HTMLDOCX_CONSTS:
        return HTMLDOCX_CONSTS[word]
    if word in HTMLDOCX_FUNCS:
        return HTMLDOCX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HTMLDOCX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HTMLDOCX_TOKEN.sub(_htmldocx_replace, text)
