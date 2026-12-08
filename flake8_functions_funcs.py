"""مولّد تلقائياً — مكتبة flake8_functions لـ APL.

مكتبة flake8_functions للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flake8_functions، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLAKE8_FUNCTIONS_FUNCS = {
    "فلاك_8_فونكتيونس_تشيكير_فونكتيون_تشيكير": "flake8_functions.checker.FunctionChecker",
    "فلاك_8_فونكتيونس_تشيكير_فونكتيون_تشيكير_أضف_خيارات": "flake8_functions.checker.FunctionChecker.add_options",
    "فلاك_8_فونكتيونس_تشيكير_فونكتيون_تشيكير_بارس_خيارات": "flake8_functions.checker.FunctionChecker.parse_options",
    "فلاك_8_فونكتيونس_تشيكير_فونكتيون_تشيكير_شغّل": "flake8_functions.checker.FunctionChecker.run",
    "فلاك_8_فونكتيونس_فونكتيون_ارجومينتس_اماونت_جلب_ارجومينتس_اماونت_خطأ": "flake8_functions.function_arguments_amount.get_arguments_amount_error",
    "فلاك_8_فونكتيونس_فونكتيون_ارجومينتس_اماونت_جلب_ارجومينتس_اماونت_فور": "flake8_functions.function_arguments_amount.get_arguments_amount_for",
    "فلاك_8_فونكتيونس_فونكتيون_بوريتي_تشيك_بوريتي_من_فونكتيونس": "flake8_functions.function_purity.check_purity_of_functions",
    "فلاك_8_فونكتيونس_فونكتيون_بوريتي_هل_فونكتيون_بور": "flake8_functions.function_purity.is_function_pure",
    "فلاك_8_فونكتيونس_فونكتيون_ريتورنس_اماونت_جلب_ريتورنس_اماونت_خطأ": "flake8_functions.function_returns_amount.get_returns_amount_error",
    "فلاك_8_فونكتيونس_فونكتيون_ريتورنس_اماونت_جلب_ريتورنس_اماونت_فور": "flake8_functions.function_returns_amount.get_returns_amount_for",
    "فلاك_8_فونكتيونس_فونكتيون_طول_جلب_طول_يرورس": "flake8_functions.function_length.get_length_errors",
    "فلاك_8_فونكتيونس_فونكتيون_طول_جلب_فونكتيون_آخر_رو": "flake8_functions.function_length.get_function_last_row",
    "فلاك_8_فونكتيونس_فونكتيون_طول_جلب_فونكتيون_بدء_رو": "flake8_functions.function_length.get_function_start_row",
}

FLAKE8_FUNCTIONS_CONSTS = {
    "فلاك_8_فونكتيونس_تشيكير_فونكتيون_تشيكير_افتراضي_MAX_فونكتيون_ارجومينتس_اماونت": "flake8_functions.checker.FunctionChecker.DEFAULT_MAX_FUNCTION_ARGUMENTS_AMOUNT",
    "فلاك_8_فونكتيونس_تشيكير_فونكتيون_تشيكير_افتراضي_MAX_فونكتيون_ريتورنس_اماونت": "flake8_functions.checker.FunctionChecker.DEFAULT_MAX_FUNCTION_RETURNS_AMOUNT",
    "فلاك_8_فونكتيونس_تشيكير_فونكتيون_تشيكير_افتراضي_MAX_فونكتيون_طول": "flake8_functions.checker.FunctionChecker.DEFAULT_MAX_FUNCTION_LENGTH",
}

IMPORT_MODULES = ['flake8_functions', 'flake8_functions.checker', 'flake8_functions.function_arguments_amount', 'flake8_functions.function_length', 'flake8_functions.function_purity', 'flake8_functions.function_returns_amount']
IMPORT_CHECK = r"(?<![\w.])(?:flake8_functions)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLAKE8_FUNCTIONS_HELP = [
    "# flake8_functions - مكتبة flake8_functions للغة APL",
]

_FLAKE8_FUNCTIONS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flake8_functions_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLAKE8_FUNCTIONS_CONSTS:
        return FLAKE8_FUNCTIONS_CONSTS[word]
    if word in FLAKE8_FUNCTIONS_FUNCS:
        return FLAKE8_FUNCTIONS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLAKE8_FUNCTIONS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLAKE8_FUNCTIONS_TOKEN.sub(_flake8_functions_replace, text)
