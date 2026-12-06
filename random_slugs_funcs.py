"""مولّد تلقائياً — مكتبة random_slugs لـ APL.

مكتبة random_slugs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية random_slugs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RANDOM_SLUGS_FUNCS = {
    "عشوائي_سلوجس_جينيرات_جلب_إجمالي_فريد_سلوجس": "random_slugs.generate.get_total_unique_slugs",
    "عشوائي_سلوجس_جينيرات_جينيرات_سلوج": "random_slugs.generate.generate_slug",
    "عشوائي_سلوجس_جينيرات_خيارات": "random_slugs.generate.Options",
    "عشوائي_سلوجس_جينيرات_عشوائي_سلوج_إعداد_خطأ": "random_slugs.generate.RandomSlugConfigError",
    "عشوائي_سلوجس_جينيرات_عشوائي_سلوجس_خطأ": "random_slugs.generate.RandomSlugsError",
    "عشوائي_سلوجس_جينيرات_فورمات_سلوج": "random_slugs.generate.format_slug",
    "عشوائي_سلوجس_كلمات_جلب_كلمات_حسب_كاتيجوري": "random_slugs.words.get_words_by_category",
    "عشوائي_سلوجس_كلمات_فوكابولاري": "random_slugs.words.Vocabulary",
}

RANDOM_SLUGS_CONSTS = {
    "عشوائي_سلوجس_جينيرات_افتراضي_رقم_OF_WORDS": "random_slugs.generate.DEFAULT_NUMBER_OF_WORDS",
    "عشوائي_سلوجس_جينيرات_افتراضي_فورمات_خيار": "random_slugs.generate.DEFAULT_FORMAT_OPTION",
}

IMPORT_MODULES = ['random_slugs', 'random_slugs.generate', 'random_slugs.words']
IMPORT_CHECK = r"(?<![\w.])(?:random_slugs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RANDOM_SLUGS_HELP = [
    "# random_slugs - مكتبة random_slugs للغة APL",
]

_RANDOM_SLUGS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _random_slugs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RANDOM_SLUGS_CONSTS:
        return RANDOM_SLUGS_CONSTS[word]
    if word in RANDOM_SLUGS_FUNCS:
        return RANDOM_SLUGS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RANDOM_SLUGS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RANDOM_SLUGS_TOKEN.sub(_random_slugs_replace, text)
