"""مولّد تلقائياً — مكتبة dparse لـ APL.

مكتبة dparse للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dparse، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DPARSE_FUNCS = {
    "دبارس_بارسير_بارس": "dparse.parser.parse",
    "دبارس_بارسير_بارسير": "dparse.parser.Parser",
    "دبارس_بارسير_بارسير_بارس_فهرس_سيرفير": "dparse.parser.Parser.parse_index_server",
    "دبارس_بارسير_بارسير_بارس_هاشيس": "dparse.parser.Parser.parse_hashes",
    "دبارس_بارسير_بارسير_تكرار_أسطر": "dparse.parser.Parser.iter_lines",
    "دبارس_بارسير_بارسير_ريسولف_ملف": "dparse.parser.Parser.resolve_file",
    "دبارس_بارسير_بارسير_هل_ماركيد_سطر": "dparse.parser.Parser.is_marked_line",
    "دبارس_بارسير_بويتري_قفل_بارسير": "dparse.parser.PoetryLockParser",
    "دبارس_بارسير_بويتري_قفل_بارسير_بارس": "dparse.parser.PoetryLockParser.parse",
    "دبارس_بارسير_بيبروجيكت_تومل_بارسير": "dparse.parser.PyprojectTomlParser",
    "دبارس_بارسير_بيبروجيكت_تومل_بارسير_بارس": "dparse.parser.PyprojectTomlParser.parse",
    "دبارس_بارسير_بيبفيل_بارسير": "dparse.parser.PipfileParser",
    "دبارس_بارسير_بيبفيل_بارسير_بارس": "dparse.parser.PipfileParser.parse",
    "دبارس_بارسير_بيبفيل_قفل_بارسير": "dparse.parser.PipfileLockParser",
    "دبارس_بارسير_بيبفيل_قفل_بارسير_بارس": "dparse.parser.PipfileLockParser.parse",
    "دبارس_بارسير_توكس_INI_بارسير": "dparse.parser.ToxINIParser",
    "دبارس_بارسير_توكس_INI_بارسير_بارس": "dparse.parser.ToxINIParser.parse",
    "دبارس_بارسير_ريكويريمينتس_TXT_بارسير": "dparse.parser.RequirementsTXTParser",
    "دبارس_بارسير_ريكويريمينتس_TXT_بارسير_بارس": "dparse.parser.RequirementsTXTParser.parse",
    "دبارس_بارسير_ريكويريمينتس_TXT_سطر_بارسير": "dparse.parser.RequirementsTXTLineParser",
    "دبارس_بارسير_ريكويريمينتس_TXT_سطر_بارسير_بارس": "dparse.parser.RequirementsTXTLineParser.parse",
    "دبارس_بارسير_سيتوب_كفج_بارسير": "dparse.parser.SetupCfgParser",
    "دبارس_بارسير_سيتوب_كفج_بارسير_بارس": "dparse.parser.SetupCfgParser.parse",
    "دبارس_بارسير_سيتوبتولس_بارس_ريكويريمينتس_باكبورت": "dparse.parser.setuptools_parse_requirements_backport",
    "دبارس_بارسير_كوندا_YML_بارسير": "dparse.parser.CondaYMLParser",
    "دبارس_بارسير_كوندا_YML_بارسير_بارس": "dparse.parser.CondaYMLParser.parse",
    "دبارس_ديبيندينسيس_دبارس_JSON_ينكودير": "dparse.dependencies.DparseJSONEncoder",
    "دبارس_ديبيندينسيس_دبارس_JSON_ينكودير_افتراضي": "dparse.dependencies.DparseJSONEncoder.default",
    "دبارس_ديبيندينسيس_ديبيندينسي": "dparse.dependencies.Dependency",
    "دبارس_ديبيندينسيس_ديبيندينسي_ديسيرياليز": "dparse.dependencies.Dependency.deserialize",
    "دبارس_ديبيندينسيس_ديبيندينسي_سيرياليز": "dparse.dependencies.Dependency.serialize",
    "دبارس_ديبيندينسيس_ديبيندينسي_ملف": "dparse.dependencies.DependencyFile",
    "دبارس_ديبيندينسيس_ديبيندينسي_ملف_بارس": "dparse.dependencies.DependencyFile.parse",
    "دبارس_ديبيندينسيس_ديبيندينسي_ملف_جسون": "dparse.dependencies.DependencyFile.json",
    "دبارس_ديبيندينسيس_ديبيندينسي_ملف_ديسيرياليز": "dparse.dependencies.DependencyFile.deserialize",
    "دبارس_ديبيندينسيس_ديبيندينسي_ملف_سيرياليز": "dparse.dependencies.DependencyFile.serialize",
    "دبارس_وبداتير_بيبفيل_قفل_وبداتير": "dparse.updater.PipfileLockUpdater",
    "دبارس_وبداتير_بيبفيل_قفل_وبداتير_حدّث": "dparse.updater.PipfileLockUpdater.update",
    "دبارس_وبداتير_بيبفيل_وبداتير": "dparse.updater.PipfileUpdater",
    "دبارس_وبداتير_بيبفيل_وبداتير_حدّث": "dparse.updater.PipfileUpdater.update",
    "دبارس_وبداتير_توكس_INI_وبداتير": "dparse.updater.ToxINIUpdater",
    "دبارس_وبداتير_ريكويريمينتس_TXT_وبداتير": "dparse.updater.RequirementsTXTUpdater",
    "دبارس_وبداتير_ريكويريمينتس_TXT_وبداتير_حدّث": "dparse.updater.RequirementsTXTUpdater.update",
    "دبارس_وبداتير_سيتوب_CFG_وبداتير": "dparse.updater.SetupCFGUpdater",
    "دبارس_وبداتير_كوندا_YML_وبداتير": "dparse.updater.CondaYMLUpdater",
    "دبارس_يرورس_مالفورميد_ديبيندينسي_ملف_خطأ": "dparse.errors.MalformedDependencyFileError",
    "دبارس_يرورس_ونكنون_ديبيندينسي_ملف_خطأ": "dparse.errors.UnknownDependencyFileError",
}

DPARSE_CONSTS = {
    "دبارس_بارسير_HASH_REGEX": "dparse.parser.HASH_REGEX",
    "دبارس_ريجيكس_HASH_REGEX": "dparse.regex.HASH_REGEX",
    "دبارس_وبداتير_ريكويريمينتس_TXT_وبداتير_SUB_REGEX": "dparse.updater.RequirementsTXTUpdater.SUB_REGEX",
    "دبارس_وبداتير_كوندا_YML_وبداتير_SUB_REGEX": "dparse.updater.CondaYMLUpdater.SUB_REGEX",
}

IMPORT_MODULES = ['dparse', 'dparse.dependencies', 'dparse.errors', 'dparse.parser', 'dparse.regex', 'dparse.updater']
IMPORT_CHECK = r"(?<![\w.])(?:dparse)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DPARSE_HELP = [
    "# dparse - مكتبة dparse للغة APL",
]

_DPARSE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dparse_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DPARSE_CONSTS:
        return DPARSE_CONSTS[word]
    if word in DPARSE_FUNCS:
        return DPARSE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DPARSE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DPARSE_TOKEN.sub(_dparse_replace, text)
