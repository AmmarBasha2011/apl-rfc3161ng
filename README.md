Last updated: 2026-12-06

# مكتبة rfc3161ng للغة APL

مكتبة rfc3161ng للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `rfc3161ng`.

## التثبيت

```
عمار مكتبة تحميل rfc3161ng
```

أو من داخل مشروعك:

```apl
استورد rfc3161ng
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `rfc3161ng`، فلازم تكون متسطبة:

```
pip install rfc3161ng
```

## الكلمات اللي بتضيفها

**33 عنصراً عربياً** (الدوال: 31، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `رفك_3161_نج_أنواع_PKI_ستاتوس` | `rfc3161ng.types.PKIStatus` | دالة |
| `رفك_3161_نج_أنواع_PKI_ستاتوس_معلومات` | `rfc3161ng.types.PKIStatusInfo` | دالة |
| `رفك_3161_نج_أنواع_PKI_فري_نص` | `rfc3161ng.types.PKIFreeText` | دالة |
| `رفك_3161_نج_أنواع_PKI_فيلور_معلومات` | `rfc3161ng.types.PKIFailureInfo` | دالة |
| `رفك_3161_نج_أنواع_TSA_بوليسي_يد` | `rfc3161ng.types.TSAPolicyId` | دالة |
| `رفك_3161_نج_أنواع_TST_معلومات` | `rfc3161ng.types.TSTInfo` | دالة |
| `رفك_3161_نج_أنواع_اكوراسي` | `rfc3161ng.types.Accuracy` | دالة |
| `رفك_3161_نج_أنواع_انوثير_اسم` | `rfc3161ng.types.AnotherName` | دالة |
| `رفك_3161_نج_أنواع_جينيرال_اسم` | `rfc3161ng.types.GeneralName` | دالة |
| `رفك_3161_نج_أنواع_ميساج_يمبرينت` | `rfc3161ng.types.MessageImprint` | دالة |
| `رفك_3161_نج_أنواع_وقت_ستامب_توكين` | `rfc3161ng.types.TimeStampToken` | دالة |
| `رفك_3161_نج_أنواع_وقت_ستامب_ريسب` | `rfc3161ng.types.TimeStampResp` | دالة |
| `رفك_3161_نج_أنواع_وقت_ستامب_ريق` | `rfc3161ng.types.TimeStampReq` | دالة |
| `رفك_3161_نج_ابي_بيانات_إلى_ديجيست` | `rfc3161ng.api.data_to_digest` | دالة |
| `رفك_3161_نج_ابي_تشيك_تيميستامب` | `rfc3161ng.api.check_timestamp` | دالة |
| `رفك_3161_نج_ابي_تيميستامبينج_خطأ` | `rfc3161ng.api.TimestampingError` | دالة |
| `رفك_3161_نج_ابي_جلب_تيميستامب` | `rfc3161ng.api.get_timestamp` | دالة |
| `رفك_3161_نج_ابي_جلب_هاش_فروم_ويد` | `rfc3161ng.api.get_hash_from_oid` | دالة |
| `رفك_3161_نج_ابي_جلب_هاش_كلاس_فروم_ويد` | `rfc3161ng.api.get_hash_class_from_oid` | دالة |
| `رفك_3161_نج_ابي_جلب_هاش_ويد` | `rfc3161ng.api.get_hash_oid` | دالة |
| `رفك_3161_نج_ابي_جينيراليزيدتيم_إلى_وتك_تاريخ_ووقت` | `rfc3161ng.api.generalizedtime_to_utc_datetime` | دالة |
| `رفك_3161_نج_ابي_حمّل_سيرتيفيكات` | `rfc3161ng.api.load_certificate` | دالة |
| `رفك_3161_نج_ابي_ديكود_تيميستامب_ريسبونس` | `rfc3161ng.api.decode_timestamp_response` | دالة |
| `رفك_3161_نج_ابي_ديكود_تيميستامب_ريكويست` | `rfc3161ng.api.decode_timestamp_request` | دالة |
| `رفك_3161_نج_ابي_ريموت_تيميستامبير` | `rfc3161ng.api.RemoteTimestamper` | دالة |
| `رفك_3161_نج_ابي_ريموت_تيميستامبير_تشيك` | `rfc3161ng.api.RemoteTimestamper.check` | دالة |
| `رفك_3161_نج_ابي_ريموت_تيميستامبير_تشيك_ريسبونس` | `rfc3161ng.api.RemoteTimestamper.check_response` | دالة |
| `رفك_3161_نج_ابي_ريموت_تيميستامبير_تيميستامب` | `rfc3161ng.api.RemoteTimestamper.timestamp` | دالة |
| `رفك_3161_نج_ابي_ماك_تيميستامب_ريكويست` | `rfc3161ng.api.make_timestamp_request` | دالة |
| `رفك_3161_نج_ابي_ينكود_تيميستامب_ريسبونس` | `rfc3161ng.api.encode_timestamp_response` | دالة |
| `رفك_3161_نج_ابي_ينكود_تيميستامب_ريكويست` | `rfc3161ng.api.encode_timestamp_request` | دالة |
| `رفك_3161_نج_أنواع_MAX` | `rfc3161ng.types.MAX` | ثابت |
| `رفك_3161_نج_فيرسيون` | `rfc3161ng.VERSION` | ثابت |
