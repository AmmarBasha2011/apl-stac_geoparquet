"""مولّد تلقائياً — مكتبة stac_geoparquet لـ APL.

مكتبة stac_geoparquet للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية stac_geoparquet، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STAC_GEOPARQUET_FUNCS = {
    "ستاك_جيوباركويت_ارو_أنواع_ارو_تدفق_يكسبورتابل": "stac_geoparquet.arrow.types.ArrowStreamExportable",
    "ستاك_جيوباركويت_جسون_ريدير_اقرأ_جسون": "stac_geoparquet.json_reader.read_json",
    "ستاك_جيوباركويت_جسون_ريدير_اقرأ_جسون_مقطّع": "stac_geoparquet.json_reader.read_json_chunked",
    "ستاك_جيوباركويت_ستاك_جيوباركويت_إلى_جيوداتافرام": "stac_geoparquet.stac_geoparquet.to_geodataframe",
    "ستاك_جيوباركويت_ستاك_جيوباركويت_إلى_عنصر_كوليكتيون": "stac_geoparquet.stac_geoparquet.to_item_collection",
    "ستاك_جيوباركويت_ستاك_جيوباركويت_إلى_قاموس": "stac_geoparquet.stac_geoparquet.to_dict",
    "ستاك_جيوباركويت_وتيلس_اسيرت_لينك_يكوال": "stac_geoparquet.utils.assert_link_equal",
    "ستاك_جيوباركويت_وتيلس_اسيرت_يكوال": "stac_geoparquet.utils.assert_equal",
    "ستاك_جيوباركويت_وتيلس_اسيرت_يكوال_عنصر": "stac_geoparquet.utils.assert_equal_item",
    "ستاك_جيوباركويت_وتيلس_اسيرت_يكوال_يك": "stac_geoparquet.utils.assert_equal_ic",
    "ستاك_جيوباركويت_وتيلس_فيكس_يمبتي_مولتيبوليجون": "stac_geoparquet.utils.fix_empty_multipolygon",
}

STAC_GEOPARQUET_CONSTS = {
    "ستاك_جيوباركويت_إلى_باركويت_STAC_جيوباركويت_فيرسيون": "stac_geoparquet.to_parquet.STAC_GEOPARQUET_VERSION",
    "ستاك_جيوباركويت_إلى_باركويت_STAC_جيوباركويت_ميتاداتا_KEY": "stac_geoparquet.to_parquet.STAC_GEOPARQUET_METADATA_KEY",
    "ستاك_جيوباركويت_إلى_باركويت_افتراضي_باركويت_ستشيما_فيرسيون": "stac_geoparquet.to_parquet.DEFAULT_PARQUET_SCHEMA_VERSION",
    "ستاك_جيوباركويت_ارو_افتراضي_JSON_CHUNK_SIZE": "stac_geoparquet.arrow.DEFAULT_JSON_CHUNK_SIZE",
    "ستاك_جيوباركويت_ارو_افتراضي_باركويت_ستشيما_فيرسيون": "stac_geoparquet.arrow.DEFAULT_PARQUET_SCHEMA_VERSION",
    "ستاك_جيوباركويت_ستاك_جيوباركويت_SELF_LINK_كولومن": "stac_geoparquet.stac_geoparquet.SELF_LINK_COLUMN",
}

IMPORT_MODULES = ['stac_geoparquet', 'stac_geoparquet.arrow', 'stac_geoparquet.arrow.types', 'stac_geoparquet.json_reader', 'stac_geoparquet.stac_geoparquet', 'stac_geoparquet.to_parquet', 'stac_geoparquet.utils']
IMPORT_CHECK = r"(?<![\w.])(?:stac_geoparquet)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STAC_GEOPARQUET_HELP = [
    "# stac_geoparquet - مكتبة stac_geoparquet للغة APL",
]

_STAC_GEOPARQUET_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _stac_geoparquet_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STAC_GEOPARQUET_CONSTS:
        return STAC_GEOPARQUET_CONSTS[word]
    if word in STAC_GEOPARQUET_FUNCS:
        return STAC_GEOPARQUET_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STAC_GEOPARQUET_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STAC_GEOPARQUET_TOKEN.sub(_stac_geoparquet_replace, text)
