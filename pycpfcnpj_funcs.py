"""مولّد تلقائياً — مكتبة pycpfcnpj لـ APL.

مكتبة pycpfcnpj للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pycpfcnpj، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYCPFCNPJ_FUNCS = {
    "بيكبفكنبج_جين_كبف": "pycpfcnpj.gen.cpf",
    "بيكبفكنبج_جين_كبف_ويث_بونكتواتيون": "pycpfcnpj.gen.cpf_with_punctuation",
    "بيكبفكنبج_جين_كنبج": "pycpfcnpj.gen.cnpj",
    "بيكبفكنبج_جين_كنبج_ويث_بونكتواتيون": "pycpfcnpj.gen.cnpj_with_punctuation",
    "بيكبفكنبج_كالكولاتيون_كالكولات_أول_ديجيت": "pycpfcnpj.calculation.calculate_first_digit",
    "بيكبفكنبج_كالكولاتيون_كالكولات_ثانية_ديجيت": "pycpfcnpj.calculation.calculate_second_digit",
    "بيكبفكنبج_كالكولاتيون_كونفيرت_الفانوميريك_إلى_نوميريك_قيم": "pycpfcnpj.calculation.convert_alphanumeric_to_numeric_values",
    "بيكبفكنبج_كبفكنبج_فاليدات": "pycpfcnpj.cpfcnpj.validate",
    "بيكبفكنبج_كومباتيبل_امسح_بونكتواتيون": "pycpfcnpj.compatible.clear_punctuation",
    "بيكبفكنبج_كومباتيبل_تشيك_سبيسيال_تشاراكتيرس": "pycpfcnpj.compatible.check_special_characters",
}

PYCPFCNPJ_CONSTS = {
    "بيكبفكنبج_كالكولاتيون_ديفيسور": "pycpfcnpj.calculation.DIVISOR",
}

IMPORT_MODULES = ['pycpfcnpj', 'pycpfcnpj.calculation', 'pycpfcnpj.compatible', 'pycpfcnpj.cpfcnpj', 'pycpfcnpj.gen']
IMPORT_CHECK = r"(?<![\w.])(?:pycpfcnpj)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYCPFCNPJ_HELP = [
    "# pycpfcnpj - مكتبة pycpfcnpj للغة APL",
]

_PYCPFCNPJ_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pycpfcnpj_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYCPFCNPJ_CONSTS:
        return PYCPFCNPJ_CONSTS[word]
    if word in PYCPFCNPJ_FUNCS:
        return PYCPFCNPJ_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYCPFCNPJ_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYCPFCNPJ_TOKEN.sub(_pycpfcnpj_replace, text)
