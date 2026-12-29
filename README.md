Last updated: 2026-12-08

# مكتبة flake8_functions للغة APL

مكتبة flake8_functions للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `flake8_functions`.

## التثبيت

```
عمار مكتبة تحميل flake8_functions
```

أو من داخل مشروعك:

```apl
استورد flake8_functions
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `flake8_functions`، فلازم تكون متسطبة:

```
pip install flake8-functions
```

## الكلمات اللي بتضيفها

**16 عنصراً عربياً** (الدوال: 13، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فلاك_8_فونكتيونس_تشيكير_فونكتيون_تشيكير` | `flake8_functions.checker.FunctionChecker` | دالة |
| `فلاك_8_فونكتيونس_تشيكير_فونكتيون_تشيكير_أضف_خيارات` | `flake8_functions.checker.FunctionChecker.add_options` | دالة |
| `فلاك_8_فونكتيونس_تشيكير_فونكتيون_تشيكير_بارس_خيارات` | `flake8_functions.checker.FunctionChecker.parse_options` | دالة |
| `فلاك_8_فونكتيونس_تشيكير_فونكتيون_تشيكير_شغّل` | `flake8_functions.checker.FunctionChecker.run` | دالة |
| `فلاك_8_فونكتيونس_فونكتيون_ارجومينتس_اماونت_جلب_ارجومينتس_اماونت_خطأ` | `flake8_functions.function_arguments_amount.get_arguments_amount_error` | دالة |
| `فلاك_8_فونكتيونس_فونكتيون_ارجومينتس_اماونت_جلب_ارجومينتس_اماونت_فور` | `flake8_functions.function_arguments_amount.get_arguments_amount_for` | دالة |
| `فلاك_8_فونكتيونس_فونكتيون_بوريتي_تشيك_بوريتي_من_فونكتيونس` | `flake8_functions.function_purity.check_purity_of_functions` | دالة |
| `فلاك_8_فونكتيونس_فونكتيون_بوريتي_هل_فونكتيون_بور` | `flake8_functions.function_purity.is_function_pure` | دالة |
| `فلاك_8_فونكتيونس_فونكتيون_ريتورنس_اماونت_جلب_ريتورنس_اماونت_خطأ` | `flake8_functions.function_returns_amount.get_returns_amount_error` | دالة |
| `فلاك_8_فونكتيونس_فونكتيون_ريتورنس_اماونت_جلب_ريتورنس_اماونت_فور` | `flake8_functions.function_returns_amount.get_returns_amount_for` | دالة |
| `فلاك_8_فونكتيونس_فونكتيون_طول_جلب_طول_يرورس` | `flake8_functions.function_length.get_length_errors` | دالة |
| `فلاك_8_فونكتيونس_فونكتيون_طول_جلب_فونكتيون_آخر_رو` | `flake8_functions.function_length.get_function_last_row` | دالة |
| `فلاك_8_فونكتيونس_فونكتيون_طول_جلب_فونكتيون_بدء_رو` | `flake8_functions.function_length.get_function_start_row` | دالة |
| `فلاك_8_فونكتيونس_تشيكير_فونكتيون_تشيكير_افتراضي_MAX_فونكتيون_ارجومينتس_اماونت` | `flake8_functions.checker.FunctionChecker.DEFAULT_MAX_FUNCTION_ARGUMENTS_AMOUNT` | ثابت |
| `فلاك_8_فونكتيونس_تشيكير_فونكتيون_تشيكير_افتراضي_MAX_فونكتيون_ريتورنس_اماونت` | `flake8_functions.checker.FunctionChecker.DEFAULT_MAX_FUNCTION_RETURNS_AMOUNT` | ثابت |
| `فلاك_8_فونكتيونس_تشيكير_فونكتيون_تشيكير_افتراضي_MAX_فونكتيون_طول` | `flake8_functions.checker.FunctionChecker.DEFAULT_MAX_FUNCTION_LENGTH` | ثابت |
