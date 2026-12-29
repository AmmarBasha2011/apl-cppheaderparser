Last updated: 2026-12-11

# مكتبة cppheaderparser للغة APL

مكتبة CppHeaderParser للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `CppHeaderParser`.

## التثبيت

```
عمار مكتبة تحميل cppheaderparser
```

أو من داخل مشروعك:

```apl
استورد CppHeaderParser
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `CppHeaderParser`، فلازم تكون متسطبة:

```
pip install CppHeaderParser
```

## الكلمات اللي بتضيفها

**50 عنصراً عربياً** (الدوال: 50، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كب_هيدير_بارسير_كب_هيدير_بارسير_ت_خطأ` | `CppHeaderParser.CppHeaderParser.t_error` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_ت_كومينت_سينجليلين` | `CppHeaderParser.CppHeaderParser.t_COMMENT_SINGLELINE` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_ت_كومينت_مولتيلين` | `CppHeaderParser.CppHeaderParser.t_COMMENT_MULTILINE` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_ت_نيولين` | `CppHeaderParser.CppHeaderParser.t_NEWLINE` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_تاج_نص` | `CppHeaderParser.CppHeaderParser.TagStr` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_تاج_نص_لينينو` | `CppHeaderParser.CppHeaderParser.TagStr.lineno` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_تراك_برينت` | `CppHeaderParser.CppHeaderParser.trace_print` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_خطأ_برينت` | `CppHeaderParser.CppHeaderParser.error_print` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_ديبوج_برينت` | `CppHeaderParser.CppHeaderParser.debug_print` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_ديتيكت_لينينو` | `CppHeaderParser.CppHeaderParser.detect_lineno` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_ريسولفير` | `CppHeaderParser.CppHeaderParser.Resolver` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_ريسولفير_جويس_كتيبيس_نوع` | `CppHeaderParser.CppHeaderParser.Resolver.guess_ctypes_type` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_ريسولفير_ريسولف_نوع` | `CppHeaderParser.CppHeaderParser.Resolver.resolve_type` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_ريسولفير_فيناليز_فارس` | `CppHeaderParser.CppHeaderParser.Resolver.finalize_vars` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_ريسولفير_كور_ناميسباك` | `CppHeaderParser.CppHeaderParser.Resolver.cur_namespace` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_ريسولفير_كورينت_ناميسباك` | `CppHeaderParser.CppHeaderParser.Resolver.current_namespace` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_ريسولفير_كونكريت_تيبيديف` | `CppHeaderParser.CppHeaderParser.Resolver.concrete_typedef` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_ريسولفير_ينيتيكسترا` | `CppHeaderParser.CppHeaderParser.Resolver.initextra` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_ستاندارديز_فوندامينتال` | `CppHeaderParser.CppHeaderParser.standardize_fundamental` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_صفّي_اوت_اتريبوت_كيورد` | `CppHeaderParser.CppHeaderParser.filter_out_attribute_keyword` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_كب_اتحاد` | `CppHeaderParser.CppHeaderParser.CppUnion` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_كب_اتحاد_ترانسفورم_إلى_اتحاد_مفاتيح` | `CppHeaderParser.CppHeaderParser.CppUnion.transform_to_union_keys` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_كب_اتحاد_شو` | `CppHeaderParser.CppHeaderParser.CppUnion.show` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_كب_بارس_خطأ` | `CppHeaderParser.CppHeaderParser.CppParseError` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_كب_ستروكت` | `CppHeaderParser.CppHeaderParser.CppStruct` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_كب_فاريابل` | `CppHeaderParser.CppHeaderParser.CppVariable` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_كب_كلاس` | `CppHeaderParser.CppHeaderParser.CppClass` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_كب_كلاس_جلب_بور_فيرتوال_ميثودس` | `CppHeaderParser.CppHeaderParser.CppClass.get_pure_virtual_methods` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_كب_كلاس_جلب_كل_بور_فيرتوال_ميثودس` | `CppHeaderParser.CppHeaderParser.CppClass.get_all_pure_virtual_methods` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_كب_كلاس_جلب_كل_ميثود_ناميس` | `CppHeaderParser.CppHeaderParser.CppClass.get_all_method_names` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_كب_كلاس_جلب_كل_ميثودس` | `CppHeaderParser.CppHeaderParser.CppClass.get_all_methods` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_كب_كلاس_جلب_ميثود_ناميس` | `CppHeaderParser.CppHeaderParser.CppClass.get_method_names` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_كب_كلاس_شو` | `CppHeaderParser.CppHeaderParser.CppClass.show` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_كب_ميثود` | `CppHeaderParser.CppHeaderParser.CppMethod` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_كب_ميثود_شو` | `CppHeaderParser.CppHeaderParser.CppMethod.show` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_كب_هيدير` | `CppHeaderParser.CppHeaderParser.CppHeader` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_كب_هيدير_إلى_JSON` | `CppHeaderParser.CppHeaderParser.CppHeader.toJSON` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_كب_هيدير_ستريب_بارينت_مفاتيح` | `CppHeaderParser.CppHeaderParser.CppHeader.strip_parent_keys` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_كب_هيدير_شو` | `CppHeaderParser.CppHeaderParser.CppHeader.show` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_كب_هيدير_يفالوات_ستاك` | `CppHeaderParser.CppHeaderParser.CppHeader.evaluate_stack` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_كب_هيدير_يفالوات_ينوم_ستاك` | `CppHeaderParser.CppHeaderParser.CppHeader.evaluate_enum_stack` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_كب_ينوم` | `CppHeaderParser.CppHeaderParser.CppEnum` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_لينينو` | `CppHeaderParser.CppHeaderParser.lineno` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_هل_بروبيرتي_ناميستاك` | `CppHeaderParser.CppHeaderParser.is_property_namestack` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_هل_فوندامينتال` | `CppHeaderParser.CppHeaderParser.is_fundamental` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_هل_فونكتيون_بوينتير_ستاك` | `CppHeaderParser.CppHeaderParser.is_function_pointer_stack` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_هل_ميثود_ناميستاك` | `CppHeaderParser.CppHeaderParser.is_method_namestack` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_هل_ناميسباك` | `CppHeaderParser.CppHeaderParser.is_namespace` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_هل_ينوم_ناميستاك` | `CppHeaderParser.CppHeaderParser.is_enum_namestack` | دالة |
| `كب_هيدير_بارسير_كب_هيدير_بارسير_وارنينج_برينت` | `CppHeaderParser.CppHeaderParser.warning_print` | دالة |
