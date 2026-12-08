"""مولّد تلقائياً — مكتبة pytest_antilru لـ APL.

مكتبة pytest_antilru للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_antilru، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_ANTILRU_FUNCS = {
    "بيتيست_انتيلرو_مين_بيتيست_ادوبتيون": "pytest_antilru.main.pytest_addoption",
    "بيتيست_انتيلرو_مين_بيتيست_حمّل_ينيتيال_كونفتيستس": "pytest_antilru.main.pytest_load_initial_conftests",
    "بيتيست_انتيلرو_مين_بيتيست_رونتيست_تيردون": "pytest_antilru.main.pytest_runtest_teardown",
    "بيتيست_انتيلرو_مين_بيتيست_كوليكتيون": "pytest_antilru.main.pytest_collection",
    "بيتيست_انتيلرو_مين_بيتيست_ونكونفيجور": "pytest_antilru.main.pytest_unconfigure",
    "بيتيست_انتيلرو_مين_ذاكرة_مؤقتة_وسير_فونكتيون": "pytest_antilru.main.cache_user_function",
    "بيتيست_انتيلرو_مين_هل_مودول_كوفيريد": "pytest_antilru.main.is_module_covered",
}

PYTEST_ANTILRU_CONSTS = {
}

IMPORT_MODULES = ['pytest_antilru', 'pytest_antilru.main']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_antilru)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_ANTILRU_HELP = [
    "# pytest_antilru - مكتبة pytest_antilru للغة APL",
]

_PYTEST_ANTILRU_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_antilru_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_ANTILRU_CONSTS:
        return PYTEST_ANTILRU_CONSTS[word]
    if word in PYTEST_ANTILRU_FUNCS:
        return PYTEST_ANTILRU_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_ANTILRU_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_ANTILRU_TOKEN.sub(_pytest_antilru_replace, text)
