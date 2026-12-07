"""مولّد تلقائياً — مكتبة apiverve_companylookup لـ APL.

مكتبة apiverve_companylookup للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية apiverve_companylookup، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

APIVERVE_COMPANYLOOKUP_FUNCS = {
    "ابيفيرف_كومبانيلوكوب_ابي_كلينت_فاليداتيون_خطأ": "apiverve_companylookup.apiClient.ValidationError",
    "ابيفيرف_كومبانيلوكوب_ابي_كلينت_كومبانيلوكوب_API_كلينت": "apiverve_companylookup.apiClient.CompanylookupAPIClient",
    "ابيفيرف_كومبانيلوكوب_ابي_كلينت_كومبانيلوكوب_API_كلينت_أغلق": "apiverve_companylookup.apiClient.CompanylookupAPIClient.close",
    "ابيفيرف_كومبانيلوكوب_ابي_كلينت_كومبانيلوكوب_API_كلينت_خطأ": "apiverve_companylookup.apiClient.CompanylookupAPIClientError",
    "ابيفيرف_كومبانيلوكوب_ابي_كلينت_كومبانيلوكوب_API_كلينت_يكسيكوت": "apiverve_companylookup.apiClient.CompanylookupAPIClient.execute",
    "ابيفيرف_كومبانيلوكوب_يكسيبتيونس_كومبانيلوكوب_كومباني_لوكوب_API_خطأ": "apiverve_companylookup.exceptions.CompanylookupCompanyLookupAPIError",
}

APIVERVE_COMPANYLOOKUP_CONSTS = {
}

IMPORT_MODULES = ['apiverve_companylookup', 'apiverve_companylookup.apiClient', 'apiverve_companylookup.exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:apiverve_companylookup)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

APIVERVE_COMPANYLOOKUP_HELP = [
    "# apiverve_companylookup - مكتبة apiverve_companylookup للغة APL",
]

_APIVERVE_COMPANYLOOKUP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _apiverve_companylookup_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in APIVERVE_COMPANYLOOKUP_CONSTS:
        return APIVERVE_COMPANYLOOKUP_CONSTS[word]
    if word in APIVERVE_COMPANYLOOKUP_FUNCS:
        return APIVERVE_COMPANYLOOKUP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def APIVERVE_COMPANYLOOKUP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _APIVERVE_COMPANYLOOKUP_TOKEN.sub(_apiverve_companylookup_replace, text)
