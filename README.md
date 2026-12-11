# مكتبة drkv_ec2_utils_v2 للغة APL

مكتبة drkv_ec2_utils_v2 للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `drkv_ec2_utils_v2`.

## التثبيت

```
عمار مكتبة تحميل drkv_ec2_utils_v2
```

أو من داخل مشروعك:

```apl
استورد drkv_ec2_utils_v2
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `drkv_ec2_utils_v2`، فلازم تكون متسطبة:

```
pip install drkv_ec2_utils_v2
```

## الكلمات اللي بتضيفها

**22 عنصراً عربياً** (الدوال: 14، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دركف_يك_2_وتيلس_ف_2_يك_2_وتيلس_تشيك_اند_كاست_إعداد` | `drkv_ec2_utils_v2.ec2_utils.check_and_cast_config` | دالة |
| `دركف_يك_2_وتيلس_ف_2_يك_2_وتيلس_فاليدات_إعداد` | `drkv_ec2_utils_v2.ec2_utils.validate_config` | دالة |
| `دركف_يك_2_وتيلس_ف_2_يك_2_وتيلس_كاست` | `drkv_ec2_utils_v2.ec2_utils.cast` | دالة |
| `دركف_يك_2_وتيلس_ف_2_يك_2_وتيلس_يك_2_وتيلس` | `drkv_ec2_utils_v2.ec2_utils.Ec2Utils` | دالة |
| `دركف_يك_2_وتيلس_ف_2_يك_2_وتيلس_يك_2_وتيلس_استثناء_هاندلير` | `drkv_ec2_utils_v2.ec2_utils.Ec2Utils.exception_handler` | دالة |
| `دركف_يك_2_وتيلس_ف_2_يك_2_وتيلس_يك_2_وتيلس_بريبار_لوجير` | `drkv_ec2_utils_v2.ec2_utils.Ec2Utils.prepare_logger` | دالة |
| `دركف_يك_2_وتيلس_ف_2_يك_2_وتيلس_يك_2_وتيلس_جلب_إعداد` | `drkv_ec2_utils_v2.ec2_utils.Ec2Utils.get_config` | دالة |
| `دركف_يك_2_وتيلس_ف_2_يك_2_وتيلس_يك_2_وتيلس_جلب_اوس_كلينت` | `drkv_ec2_utils_v2.ec2_utils.Ec2Utils.get_aws_client` | دالة |
| `دركف_يك_2_وتيلس_ف_2_يك_2_وتيلس_يك_2_وتيلس_جلب_ترادير_كريدينتيال` | `drkv_ec2_utils_v2.ec2_utils.Ec2Utils.get_trader_credential` | دالة |
| `دركف_يك_2_وتيلس_ف_2_يك_2_وتيلس_يك_2_وتيلس_جلب_ديكريبتيد_باسورد` | `drkv_ec2_utils_v2.ec2_utils.Ec2Utils.get_decrypted_password` | دالة |
| `دركف_يك_2_وتيلس_ف_2_يك_2_وتيلس_يك_2_وتيلس_جلب_كونفيجس` | `drkv_ec2_utils_v2.ec2_utils.Ec2Utils.get_configs` | دالة |
| `دركف_يك_2_وتيلس_ف_2_يك_2_وتيلس_يك_2_وتيلس_صفّي_سيستيم_إعداد` | `drkv_ec2_utils_v2.ec2_utils.Ec2Utils.filter_system_config` | دالة |
| `دركف_يك_2_وتيلس_ف_2_يك_2_وتيلس_يك_2_وتيلس_ضبط_إعداد` | `drkv_ec2_utils_v2.ec2_utils.Ec2Utils.set_config` | دالة |
| `دركف_يك_2_وتيلس_ف_2_يك_2_وتيلس_يك_2_وتيلس_ينيتيات_تسجيل` | `drkv_ec2_utils_v2.ec2_utils.Ec2Utils.initiate_logging` | دالة |
| `دركف_يك_2_وتيلس_ف_2_يك_2_وتيلس_SSM` | `drkv_ec2_utils_v2.ec2_utils.SSM` | ثابت |
| `دركف_يك_2_وتيلس_ف_2_يك_2_وتيلس_بروسيس_ID` | `drkv_ec2_utils_v2.ec2_utils.PROCESS_ID` | ثابت |
| `دركف_يك_2_وتيلس_ف_2_يك_2_وتيلس_سيكريتس_ماناجير` | `drkv_ec2_utils_v2.ec2_utils.SECRETS_MANAGER` | ثابت |
| `دركف_يك_2_وتيلس_ف_2_يك_2_وتيلس_كوماند_ID` | `drkv_ec2_utils_v2.ec2_utils.COMMAND_ID` | ثابت |
| `دركف_يك_2_وتيلس_ف_2_يك_2_وتيلس_ينتينديد_STATE` | `drkv_ec2_utils_v2.ec2_utils.INTENDED_STATE` | ثابت |
| `دركف_يك_2_وتيلس_ف_2_يك_2_وتيلس_ينكريبتيون_IV` | `drkv_ec2_utils_v2.ec2_utils.ENCRYPTION_IV` | ثابت |
| `دركف_يك_2_وتيلس_ف_2_يك_2_وتيلس_ينكريبتيون_KEY` | `drkv_ec2_utils_v2.ec2_utils.ENCRYPTION_KEY` | ثابت |
| `دركف_يك_2_وتيلس_ف_2_يك_2_وتيلس_ينكودينج_ستشيم` | `drkv_ec2_utils_v2.ec2_utils.ENCODING_SCHEME` | ثابت |
