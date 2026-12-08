# مكتبة cabarchive للغة APL

مكتبة cabarchive للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cabarchive`.

## التثبيت

```
عمار مكتبة تحميل cabarchive
```

أو من داخل مشروعك:

```apl
استورد cabarchive
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cabarchive`، فلازم تكون متسطبة:

```
pip install cabarchive
```

## الكلمات اللي بتضيفها

**57 عنصراً عربياً** (الدوال: 31، الثوابت: 26).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كابارتشيف_ارتشيف_كاب_ارتشيف` | `cabarchive.archive.CabArchive` | دالة |
| `كابارتشيف_ارتشيف_كاب_ارتشيف_بارس` | `cabarchive.archive.CabArchive.parse` | دالة |
| `كابارتشيف_ارتشيف_كاب_ارتشيف_جد_فيليس` | `cabarchive.archive.CabArchive.find_files` | دالة |
| `كابارتشيف_ارتشيف_كاب_ارتشيف_جد_ملف` | `cabarchive.archive.CabArchive.find_file` | دالة |
| `كابارتشيف_ارتشيف_كاب_ارتشيف_ساف` | `cabarchive.archive.CabArchive.save` | دالة |
| `كابارتشيف_بارسير_كاب_ارتشيف_بارسير` | `cabarchive.parser.CabArchiveParser` | دالة |
| `كابارتشيف_بارسير_كاب_ارتشيف_بارسير_بارس` | `cabarchive.parser.CabArchiveParser.parse` | دالة |
| `كابارتشيف_بارسير_كاب_ارتشيف_بارسير_بارس_كفداتا` | `cabarchive.parser.CabArchiveParser.parse_cfdata` | دالة |
| `كابارتشيف_بارسير_كاب_ارتشيف_بارسير_بارس_كفولدير` | `cabarchive.parser.CabArchiveParser.parse_cffolder` | دالة |
| `كابارتشيف_بارسير_كاب_ارتشيف_بارسير_بارس_كفيل` | `cabarchive.parser.CabArchiveParser.parse_cffile` | دالة |
| `كابارتشيف_تيست_ميسك_تيست_ينف_بارسير` | `cabarchive.test_misc.TestInfParser` | دالة |
| `كابارتشيف_تيست_ميسك_تيست_ينف_بارسير_تيست_إنشاء` | `cabarchive.test_misc.TestInfParser.test_create` | دالة |
| `كابارتشيف_تيست_ميسك_تيست_ينف_بارسير_تيست_إنشاء_كومبريسيد` | `cabarchive.test_misc.TestInfParser.test_create_compressed` | دالة |
| `كابارتشيف_تيست_ميسك_تيست_ينف_بارسير_تيست_تشيكسومس` | `cabarchive.test_misc.TestInfParser.test_checksums` | دالة |
| `كابارتشيف_تيست_ميسك_تيست_ينف_بارسير_تيست_دف_ثابت` | `cabarchive.test_misc.TestInfParser.test_ddf_fixed` | دالة |
| `كابارتشيف_تيست_ميسك_تيست_ينف_بارسير_تيست_زديكت` | `cabarchive.test_misc.TestInfParser.test_zdict` | دالة |
| `كابارتشيف_تيست_ميسك_تيست_ينف_بارسير_تيست_سيمبل` | `cabarchive.test_misc.TestInfParser.test_simple` | دالة |
| `كابارتشيف_تيست_ميسك_تيست_ينف_بارسير_تيست_قيم` | `cabarchive.test_misc.TestInfParser.test_values` | دالة |
| `كابارتشيف_تيست_ميسك_تيست_ينف_بارسير_تيست_كومبريسيد` | `cabarchive.test_misc.TestInfParser.test_compressed` | دالة |
| `كابارتشيف_تيست_ميسك_تيست_ينف_بارسير_تيست_لارج` | `cabarchive.test_misc.TestInfParser.test_large` | دالة |
| `كابارتشيف_تيست_ميسك_تيست_ينف_بارسير_تيست_لارج_كومبريسيد` | `cabarchive.test_misc.TestInfParser.test_large_compressed` | دالة |
| `كابارتشيف_تيست_ميسك_تيست_ينف_بارسير_تيست_مولتي_فولدير` | `cabarchive.test_misc.TestInfParser.test_multi_folder` | دالة |
| `كابارتشيف_تيست_ميسك_تيست_ينف_بارسير_تيست_وتف_8` | `cabarchive.test_misc.TestInfParser.test_utf8` | دالة |
| `كابارتشيف_كلي_مين` | `cabarchive.cli.main` | دالة |
| `كابارتشيف_ملف_كاب_ملف` | `cabarchive.file.CabFile` | دالة |
| `كابارتشيف_وريتير_جديد_كاب_ارتشيف_وريتير` | `cabarchive.writer-new.CabArchiveWriter` | دالة |
| `كابارتشيف_وريتير_جديد_كاب_ارتشيف_وريتير_اكتب` | `cabarchive.writer-new.CabArchiveWriter.write` | دالة |
| `كابارتشيف_وريتير_كاب_ارتشيف_وريتير` | `cabarchive.writer.CabArchiveWriter` | دالة |
| `كابارتشيف_وريتير_كاب_ارتشيف_وريتير_اكتب` | `cabarchive.writer.CabArchiveWriter.write` | دالة |
| `كابارتشيف_يرورس_كوروبتيون_خطأ` | `cabarchive.errors.CorruptionError` | دالة |
| `كابارتشيف_يرورس_نوت_سوبورتيد_خطأ` | `cabarchive.errors.NotSupportedError` | دالة |
| `كابارتشيف_بارسير_FMT_كفداتا` | `cabarchive.parser.FMT_CFDATA` | ثابت |
| `كابارتشيف_بارسير_FMT_كفهيدير` | `cabarchive.parser.FMT_CFHEADER` | ثابت |
| `كابارتشيف_بارسير_FMT_كفهيدير_ريسيرف` | `cabarchive.parser.FMT_CFHEADER_RESERVE` | ثابت |
| `كابارتشيف_بارسير_FMT_كفولدير` | `cabarchive.parser.FMT_CFFOLDER` | ثابت |
| `كابارتشيف_بارسير_FMT_كفيل` | `cabarchive.parser.FMT_CFFILE` | ثابت |
| `كابارتشيف_بارسير_TYPE_تشيكينج` | `cabarchive.parser.TYPE_CHECKING` | ثابت |
| `كابارتشيف_بارسير_كومبريسيون_MASK_TYPE` | `cabarchive.parser.COMPRESSION_MASK_TYPE` | ثابت |
| `كابارتشيف_بارسير_كومبريسيون_TYPE_LZX` | `cabarchive.parser.COMPRESSION_TYPE_LZX` | ثابت |
| `كابارتشيف_بارسير_كومبريسيون_TYPE_MSZIP` | `cabarchive.parser.COMPRESSION_TYPE_MSZIP` | ثابت |
| `كابارتشيف_بارسير_كومبريسيون_TYPE_NONE` | `cabarchive.parser.COMPRESSION_TYPE_NONE` | ثابت |
| `كابارتشيف_بارسير_كومبريسيون_TYPE_كوانتوم` | `cabarchive.parser.COMPRESSION_TYPE_QUANTUM` | ثابت |
| `كابارتشيف_وتيلس_FMT_كفداتا` | `cabarchive.utils.FMT_CFDATA` | ثابت |
| `كابارتشيف_وتيلس_FMT_كفهيدير` | `cabarchive.utils.FMT_CFHEADER` | ثابت |
| `كابارتشيف_وتيلس_FMT_كفهيدير_ريسيرف` | `cabarchive.utils.FMT_CFHEADER_RESERVE` | ثابت |
| `كابارتشيف_وتيلس_FMT_كفولدير` | `cabarchive.utils.FMT_CFFOLDER` | ثابت |
| `كابارتشيف_وتيلس_FMT_كفيل` | `cabarchive.utils.FMT_CFFILE` | ثابت |
| `كابارتشيف_وريتير_FMT_كفداتا` | `cabarchive.writer.FMT_CFDATA` | ثابت |
| `كابارتشيف_وريتير_FMT_كفهيدير` | `cabarchive.writer.FMT_CFHEADER` | ثابت |
| `كابارتشيف_وريتير_FMT_كفولدير` | `cabarchive.writer.FMT_CFFOLDER` | ثابت |
| `كابارتشيف_وريتير_FMT_كفيل` | `cabarchive.writer.FMT_CFFILE` | ثابت |
| `كابارتشيف_وريتير_TYPE_تشيكينج` | `cabarchive.writer.TYPE_CHECKING` | ثابت |
| `كابارتشيف_وريتير_جديد_FMT_كفداتا` | `cabarchive.writer-new.FMT_CFDATA` | ثابت |
| `كابارتشيف_وريتير_جديد_FMT_كفهيدير` | `cabarchive.writer-new.FMT_CFHEADER` | ثابت |
| `كابارتشيف_وريتير_جديد_FMT_كفولدير` | `cabarchive.writer-new.FMT_CFFOLDER` | ثابت |
| `كابارتشيف_وريتير_جديد_FMT_كفيل` | `cabarchive.writer-new.FMT_CFFILE` | ثابت |
| `كابارتشيف_وريتير_جديد_TYPE_تشيكينج` | `cabarchive.writer-new.TYPE_CHECKING` | ثابت |
