"""مولّد تلقائياً — مكتبة cppheaderparser لـ APL.

مكتبة CppHeaderParser للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية CppHeaderParser، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CPPHEADERPARSER_FUNCS = {
    "كب_هيدير_بارسير_كب_هيدير_بارسير_ت_خطأ": "CppHeaderParser.CppHeaderParser.t_error",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_ت_كومينت_سينجليلين": "CppHeaderParser.CppHeaderParser.t_COMMENT_SINGLELINE",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_ت_كومينت_مولتيلين": "CppHeaderParser.CppHeaderParser.t_COMMENT_MULTILINE",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_ت_نيولين": "CppHeaderParser.CppHeaderParser.t_NEWLINE",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_تاج_نص": "CppHeaderParser.CppHeaderParser.TagStr",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_تاج_نص_لينينو": "CppHeaderParser.CppHeaderParser.TagStr.lineno",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_تراك_برينت": "CppHeaderParser.CppHeaderParser.trace_print",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_خطأ_برينت": "CppHeaderParser.CppHeaderParser.error_print",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_ديبوج_برينت": "CppHeaderParser.CppHeaderParser.debug_print",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_ديتيكت_لينينو": "CppHeaderParser.CppHeaderParser.detect_lineno",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_ريسولفير": "CppHeaderParser.CppHeaderParser.Resolver",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_ريسولفير_جويس_كتيبيس_نوع": "CppHeaderParser.CppHeaderParser.Resolver.guess_ctypes_type",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_ريسولفير_ريسولف_نوع": "CppHeaderParser.CppHeaderParser.Resolver.resolve_type",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_ريسولفير_فيناليز_فارس": "CppHeaderParser.CppHeaderParser.Resolver.finalize_vars",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_ريسولفير_كور_ناميسباك": "CppHeaderParser.CppHeaderParser.Resolver.cur_namespace",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_ريسولفير_كورينت_ناميسباك": "CppHeaderParser.CppHeaderParser.Resolver.current_namespace",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_ريسولفير_كونكريت_تيبيديف": "CppHeaderParser.CppHeaderParser.Resolver.concrete_typedef",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_ريسولفير_ينيتيكسترا": "CppHeaderParser.CppHeaderParser.Resolver.initextra",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_ستاندارديز_فوندامينتال": "CppHeaderParser.CppHeaderParser.standardize_fundamental",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_صفّي_اوت_اتريبوت_كيورد": "CppHeaderParser.CppHeaderParser.filter_out_attribute_keyword",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_كب_اتحاد": "CppHeaderParser.CppHeaderParser.CppUnion",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_كب_اتحاد_ترانسفورم_إلى_اتحاد_مفاتيح": "CppHeaderParser.CppHeaderParser.CppUnion.transform_to_union_keys",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_كب_اتحاد_شو": "CppHeaderParser.CppHeaderParser.CppUnion.show",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_كب_بارس_خطأ": "CppHeaderParser.CppHeaderParser.CppParseError",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_كب_ستروكت": "CppHeaderParser.CppHeaderParser.CppStruct",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_كب_فاريابل": "CppHeaderParser.CppHeaderParser.CppVariable",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_كب_كلاس": "CppHeaderParser.CppHeaderParser.CppClass",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_كب_كلاس_جلب_بور_فيرتوال_ميثودس": "CppHeaderParser.CppHeaderParser.CppClass.get_pure_virtual_methods",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_كب_كلاس_جلب_كل_بور_فيرتوال_ميثودس": "CppHeaderParser.CppHeaderParser.CppClass.get_all_pure_virtual_methods",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_كب_كلاس_جلب_كل_ميثود_ناميس": "CppHeaderParser.CppHeaderParser.CppClass.get_all_method_names",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_كب_كلاس_جلب_كل_ميثودس": "CppHeaderParser.CppHeaderParser.CppClass.get_all_methods",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_كب_كلاس_جلب_ميثود_ناميس": "CppHeaderParser.CppHeaderParser.CppClass.get_method_names",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_كب_كلاس_شو": "CppHeaderParser.CppHeaderParser.CppClass.show",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_كب_ميثود": "CppHeaderParser.CppHeaderParser.CppMethod",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_كب_ميثود_شو": "CppHeaderParser.CppHeaderParser.CppMethod.show",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_كب_هيدير": "CppHeaderParser.CppHeaderParser.CppHeader",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_كب_هيدير_إلى_JSON": "CppHeaderParser.CppHeaderParser.CppHeader.toJSON",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_كب_هيدير_ستريب_بارينت_مفاتيح": "CppHeaderParser.CppHeaderParser.CppHeader.strip_parent_keys",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_كب_هيدير_شو": "CppHeaderParser.CppHeaderParser.CppHeader.show",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_كب_هيدير_يفالوات_ستاك": "CppHeaderParser.CppHeaderParser.CppHeader.evaluate_stack",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_كب_هيدير_يفالوات_ينوم_ستاك": "CppHeaderParser.CppHeaderParser.CppHeader.evaluate_enum_stack",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_كب_ينوم": "CppHeaderParser.CppHeaderParser.CppEnum",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_لينينو": "CppHeaderParser.CppHeaderParser.lineno",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_هل_بروبيرتي_ناميستاك": "CppHeaderParser.CppHeaderParser.is_property_namestack",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_هل_فوندامينتال": "CppHeaderParser.CppHeaderParser.is_fundamental",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_هل_فونكتيون_بوينتير_ستاك": "CppHeaderParser.CppHeaderParser.is_function_pointer_stack",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_هل_ميثود_ناميستاك": "CppHeaderParser.CppHeaderParser.is_method_namestack",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_هل_ناميسباك": "CppHeaderParser.CppHeaderParser.is_namespace",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_هل_ينوم_ناميستاك": "CppHeaderParser.CppHeaderParser.is_enum_namestack",
    "كب_هيدير_بارسير_كب_هيدير_بارسير_وارنينج_برينت": "CppHeaderParser.CppHeaderParser.warning_print",
}

CPPHEADERPARSER_CONSTS = {
}

IMPORT_MODULES = ['CppHeaderParser', 'CppHeaderParser.CppHeaderParser']
IMPORT_CHECK = r"(?<![\w.])(?:CppHeaderParser)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CPPHEADERPARSER_HELP = [
    "# cppheaderparser - مكتبة CppHeaderParser للغة APL",
]

_CPPHEADERPARSER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cppheaderparser_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CPPHEADERPARSER_CONSTS:
        return CPPHEADERPARSER_CONSTS[word]
    if word in CPPHEADERPARSER_FUNCS:
        return CPPHEADERPARSER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CPPHEADERPARSER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CPPHEADERPARSER_TOKEN.sub(_cppheaderparser_replace, text)
