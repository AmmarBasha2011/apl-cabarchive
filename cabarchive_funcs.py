"""مولّد تلقائياً — مكتبة cabarchive لـ APL.

مكتبة cabarchive للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cabarchive، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CABARCHIVE_FUNCS = {
    "كابارتشيف_ارتشيف_كاب_ارتشيف": "cabarchive.archive.CabArchive",
    "كابارتشيف_ارتشيف_كاب_ارتشيف_بارس": "cabarchive.archive.CabArchive.parse",
    "كابارتشيف_ارتشيف_كاب_ارتشيف_جد_فيليس": "cabarchive.archive.CabArchive.find_files",
    "كابارتشيف_ارتشيف_كاب_ارتشيف_جد_ملف": "cabarchive.archive.CabArchive.find_file",
    "كابارتشيف_ارتشيف_كاب_ارتشيف_ساف": "cabarchive.archive.CabArchive.save",
    "كابارتشيف_بارسير_كاب_ارتشيف_بارسير": "cabarchive.parser.CabArchiveParser",
    "كابارتشيف_بارسير_كاب_ارتشيف_بارسير_بارس": "cabarchive.parser.CabArchiveParser.parse",
    "كابارتشيف_بارسير_كاب_ارتشيف_بارسير_بارس_كفداتا": "cabarchive.parser.CabArchiveParser.parse_cfdata",
    "كابارتشيف_بارسير_كاب_ارتشيف_بارسير_بارس_كفولدير": "cabarchive.parser.CabArchiveParser.parse_cffolder",
    "كابارتشيف_بارسير_كاب_ارتشيف_بارسير_بارس_كفيل": "cabarchive.parser.CabArchiveParser.parse_cffile",
    "كابارتشيف_تيست_ميسك_تيست_ينف_بارسير": "cabarchive.test_misc.TestInfParser",
    "كابارتشيف_تيست_ميسك_تيست_ينف_بارسير_تيست_إنشاء": "cabarchive.test_misc.TestInfParser.test_create",
    "كابارتشيف_تيست_ميسك_تيست_ينف_بارسير_تيست_إنشاء_كومبريسيد": "cabarchive.test_misc.TestInfParser.test_create_compressed",
    "كابارتشيف_تيست_ميسك_تيست_ينف_بارسير_تيست_تشيكسومس": "cabarchive.test_misc.TestInfParser.test_checksums",
    "كابارتشيف_تيست_ميسك_تيست_ينف_بارسير_تيست_دف_ثابت": "cabarchive.test_misc.TestInfParser.test_ddf_fixed",
    "كابارتشيف_تيست_ميسك_تيست_ينف_بارسير_تيست_زديكت": "cabarchive.test_misc.TestInfParser.test_zdict",
    "كابارتشيف_تيست_ميسك_تيست_ينف_بارسير_تيست_سيمبل": "cabarchive.test_misc.TestInfParser.test_simple",
    "كابارتشيف_تيست_ميسك_تيست_ينف_بارسير_تيست_قيم": "cabarchive.test_misc.TestInfParser.test_values",
    "كابارتشيف_تيست_ميسك_تيست_ينف_بارسير_تيست_كومبريسيد": "cabarchive.test_misc.TestInfParser.test_compressed",
    "كابارتشيف_تيست_ميسك_تيست_ينف_بارسير_تيست_لارج": "cabarchive.test_misc.TestInfParser.test_large",
    "كابارتشيف_تيست_ميسك_تيست_ينف_بارسير_تيست_لارج_كومبريسيد": "cabarchive.test_misc.TestInfParser.test_large_compressed",
    "كابارتشيف_تيست_ميسك_تيست_ينف_بارسير_تيست_مولتي_فولدير": "cabarchive.test_misc.TestInfParser.test_multi_folder",
    "كابارتشيف_تيست_ميسك_تيست_ينف_بارسير_تيست_وتف_8": "cabarchive.test_misc.TestInfParser.test_utf8",
    "كابارتشيف_كلي_مين": "cabarchive.cli.main",
    "كابارتشيف_ملف_كاب_ملف": "cabarchive.file.CabFile",
    "كابارتشيف_وريتير_جديد_كاب_ارتشيف_وريتير": "cabarchive.writer-new.CabArchiveWriter",
    "كابارتشيف_وريتير_جديد_كاب_ارتشيف_وريتير_اكتب": "cabarchive.writer-new.CabArchiveWriter.write",
    "كابارتشيف_وريتير_كاب_ارتشيف_وريتير": "cabarchive.writer.CabArchiveWriter",
    "كابارتشيف_وريتير_كاب_ارتشيف_وريتير_اكتب": "cabarchive.writer.CabArchiveWriter.write",
    "كابارتشيف_يرورس_كوروبتيون_خطأ": "cabarchive.errors.CorruptionError",
    "كابارتشيف_يرورس_نوت_سوبورتيد_خطأ": "cabarchive.errors.NotSupportedError",
}

CABARCHIVE_CONSTS = {
    "كابارتشيف_بارسير_FMT_كفداتا": "cabarchive.parser.FMT_CFDATA",
    "كابارتشيف_بارسير_FMT_كفهيدير": "cabarchive.parser.FMT_CFHEADER",
    "كابارتشيف_بارسير_FMT_كفهيدير_ريسيرف": "cabarchive.parser.FMT_CFHEADER_RESERVE",
    "كابارتشيف_بارسير_FMT_كفولدير": "cabarchive.parser.FMT_CFFOLDER",
    "كابارتشيف_بارسير_FMT_كفيل": "cabarchive.parser.FMT_CFFILE",
    "كابارتشيف_بارسير_TYPE_تشيكينج": "cabarchive.parser.TYPE_CHECKING",
    "كابارتشيف_بارسير_كومبريسيون_MASK_TYPE": "cabarchive.parser.COMPRESSION_MASK_TYPE",
    "كابارتشيف_بارسير_كومبريسيون_TYPE_LZX": "cabarchive.parser.COMPRESSION_TYPE_LZX",
    "كابارتشيف_بارسير_كومبريسيون_TYPE_MSZIP": "cabarchive.parser.COMPRESSION_TYPE_MSZIP",
    "كابارتشيف_بارسير_كومبريسيون_TYPE_NONE": "cabarchive.parser.COMPRESSION_TYPE_NONE",
    "كابارتشيف_بارسير_كومبريسيون_TYPE_كوانتوم": "cabarchive.parser.COMPRESSION_TYPE_QUANTUM",
    "كابارتشيف_وتيلس_FMT_كفداتا": "cabarchive.utils.FMT_CFDATA",
    "كابارتشيف_وتيلس_FMT_كفهيدير": "cabarchive.utils.FMT_CFHEADER",
    "كابارتشيف_وتيلس_FMT_كفهيدير_ريسيرف": "cabarchive.utils.FMT_CFHEADER_RESERVE",
    "كابارتشيف_وتيلس_FMT_كفولدير": "cabarchive.utils.FMT_CFFOLDER",
    "كابارتشيف_وتيلس_FMT_كفيل": "cabarchive.utils.FMT_CFFILE",
    "كابارتشيف_وريتير_FMT_كفداتا": "cabarchive.writer.FMT_CFDATA",
    "كابارتشيف_وريتير_FMT_كفهيدير": "cabarchive.writer.FMT_CFHEADER",
    "كابارتشيف_وريتير_FMT_كفولدير": "cabarchive.writer.FMT_CFFOLDER",
    "كابارتشيف_وريتير_FMT_كفيل": "cabarchive.writer.FMT_CFFILE",
    "كابارتشيف_وريتير_TYPE_تشيكينج": "cabarchive.writer.TYPE_CHECKING",
    "كابارتشيف_وريتير_جديد_FMT_كفداتا": "cabarchive.writer-new.FMT_CFDATA",
    "كابارتشيف_وريتير_جديد_FMT_كفهيدير": "cabarchive.writer-new.FMT_CFHEADER",
    "كابارتشيف_وريتير_جديد_FMT_كفولدير": "cabarchive.writer-new.FMT_CFFOLDER",
    "كابارتشيف_وريتير_جديد_FMT_كفيل": "cabarchive.writer-new.FMT_CFFILE",
    "كابارتشيف_وريتير_جديد_TYPE_تشيكينج": "cabarchive.writer-new.TYPE_CHECKING",
}

IMPORT_MODULES = ['cabarchive', 'cabarchive.archive', 'cabarchive.cli', 'cabarchive.errors', 'cabarchive.file', 'cabarchive.parser', 'cabarchive.test_misc', 'cabarchive.utils', 'cabarchive.writer', 'cabarchive.writer-new']
IMPORT_CHECK = r"(?<![\w.])(?:cabarchive)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CABARCHIVE_HELP = [
    "# cabarchive - مكتبة cabarchive للغة APL",
]

_CABARCHIVE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cabarchive_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CABARCHIVE_CONSTS:
        return CABARCHIVE_CONSTS[word]
    if word in CABARCHIVE_FUNCS:
        return CABARCHIVE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CABARCHIVE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CABARCHIVE_TOKEN.sub(_cabarchive_replace, text)
