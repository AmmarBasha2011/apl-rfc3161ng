"""مولّد تلقائياً — مكتبة rfc3161ng لـ APL.

مكتبة rfc3161ng للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rfc3161ng، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RFC3161NG_FUNCS = {
    "رفك_3161_نج_أنواع_PKI_ستاتوس": "rfc3161ng.types.PKIStatus",
    "رفك_3161_نج_أنواع_PKI_ستاتوس_معلومات": "rfc3161ng.types.PKIStatusInfo",
    "رفك_3161_نج_أنواع_PKI_فري_نص": "rfc3161ng.types.PKIFreeText",
    "رفك_3161_نج_أنواع_PKI_فيلور_معلومات": "rfc3161ng.types.PKIFailureInfo",
    "رفك_3161_نج_أنواع_TSA_بوليسي_يد": "rfc3161ng.types.TSAPolicyId",
    "رفك_3161_نج_أنواع_TST_معلومات": "rfc3161ng.types.TSTInfo",
    "رفك_3161_نج_أنواع_اكوراسي": "rfc3161ng.types.Accuracy",
    "رفك_3161_نج_أنواع_انوثير_اسم": "rfc3161ng.types.AnotherName",
    "رفك_3161_نج_أنواع_جينيرال_اسم": "rfc3161ng.types.GeneralName",
    "رفك_3161_نج_أنواع_ميساج_يمبرينت": "rfc3161ng.types.MessageImprint",
    "رفك_3161_نج_أنواع_وقت_ستامب_توكين": "rfc3161ng.types.TimeStampToken",
    "رفك_3161_نج_أنواع_وقت_ستامب_ريسب": "rfc3161ng.types.TimeStampResp",
    "رفك_3161_نج_أنواع_وقت_ستامب_ريق": "rfc3161ng.types.TimeStampReq",
    "رفك_3161_نج_ابي_بيانات_إلى_ديجيست": "rfc3161ng.api.data_to_digest",
    "رفك_3161_نج_ابي_تشيك_تيميستامب": "rfc3161ng.api.check_timestamp",
    "رفك_3161_نج_ابي_تيميستامبينج_خطأ": "rfc3161ng.api.TimestampingError",
    "رفك_3161_نج_ابي_جلب_تيميستامب": "rfc3161ng.api.get_timestamp",
    "رفك_3161_نج_ابي_جلب_هاش_فروم_ويد": "rfc3161ng.api.get_hash_from_oid",
    "رفك_3161_نج_ابي_جلب_هاش_كلاس_فروم_ويد": "rfc3161ng.api.get_hash_class_from_oid",
    "رفك_3161_نج_ابي_جلب_هاش_ويد": "rfc3161ng.api.get_hash_oid",
    "رفك_3161_نج_ابي_جينيراليزيدتيم_إلى_وتك_تاريخ_ووقت": "rfc3161ng.api.generalizedtime_to_utc_datetime",
    "رفك_3161_نج_ابي_حمّل_سيرتيفيكات": "rfc3161ng.api.load_certificate",
    "رفك_3161_نج_ابي_ديكود_تيميستامب_ريسبونس": "rfc3161ng.api.decode_timestamp_response",
    "رفك_3161_نج_ابي_ديكود_تيميستامب_ريكويست": "rfc3161ng.api.decode_timestamp_request",
    "رفك_3161_نج_ابي_ريموت_تيميستامبير": "rfc3161ng.api.RemoteTimestamper",
    "رفك_3161_نج_ابي_ريموت_تيميستامبير_تشيك": "rfc3161ng.api.RemoteTimestamper.check",
    "رفك_3161_نج_ابي_ريموت_تيميستامبير_تشيك_ريسبونس": "rfc3161ng.api.RemoteTimestamper.check_response",
    "رفك_3161_نج_ابي_ريموت_تيميستامبير_تيميستامب": "rfc3161ng.api.RemoteTimestamper.timestamp",
    "رفك_3161_نج_ابي_ماك_تيميستامب_ريكويست": "rfc3161ng.api.make_timestamp_request",
    "رفك_3161_نج_ابي_ينكود_تيميستامب_ريسبونس": "rfc3161ng.api.encode_timestamp_response",
    "رفك_3161_نج_ابي_ينكود_تيميستامب_ريكويست": "rfc3161ng.api.encode_timestamp_request",
}

RFC3161NG_CONSTS = {
    "رفك_3161_نج_أنواع_MAX": "rfc3161ng.types.MAX",
    "رفك_3161_نج_فيرسيون": "rfc3161ng.VERSION",
}

IMPORT_MODULES = ['rfc3161ng', 'rfc3161ng.api', 'rfc3161ng.types']
IMPORT_CHECK = r"(?<![\w.])(?:rfc3161ng)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RFC3161NG_HELP = [
    "# rfc3161ng - مكتبة rfc3161ng للغة APL",
]

_RFC3161NG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rfc3161ng_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RFC3161NG_CONSTS:
        return RFC3161NG_CONSTS[word]
    if word in RFC3161NG_FUNCS:
        return RFC3161NG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RFC3161NG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RFC3161NG_TOKEN.sub(_rfc3161ng_replace, text)
