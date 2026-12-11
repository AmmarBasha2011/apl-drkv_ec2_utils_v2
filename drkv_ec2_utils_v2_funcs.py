"""مولّد تلقائياً — مكتبة drkv_ec2_utils_v2 لـ APL.

مكتبة drkv_ec2_utils_v2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية drkv_ec2_utils_v2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DRKV_EC2_UTILS_V2_FUNCS = {
    "دركف_يك_2_وتيلس_ف_2_يك_2_وتيلس_تشيك_اند_كاست_إعداد": "drkv_ec2_utils_v2.ec2_utils.check_and_cast_config",
    "دركف_يك_2_وتيلس_ف_2_يك_2_وتيلس_فاليدات_إعداد": "drkv_ec2_utils_v2.ec2_utils.validate_config",
    "دركف_يك_2_وتيلس_ف_2_يك_2_وتيلس_كاست": "drkv_ec2_utils_v2.ec2_utils.cast",
    "دركف_يك_2_وتيلس_ف_2_يك_2_وتيلس_يك_2_وتيلس": "drkv_ec2_utils_v2.ec2_utils.Ec2Utils",
    "دركف_يك_2_وتيلس_ف_2_يك_2_وتيلس_يك_2_وتيلس_استثناء_هاندلير": "drkv_ec2_utils_v2.ec2_utils.Ec2Utils.exception_handler",
    "دركف_يك_2_وتيلس_ف_2_يك_2_وتيلس_يك_2_وتيلس_بريبار_لوجير": "drkv_ec2_utils_v2.ec2_utils.Ec2Utils.prepare_logger",
    "دركف_يك_2_وتيلس_ف_2_يك_2_وتيلس_يك_2_وتيلس_جلب_إعداد": "drkv_ec2_utils_v2.ec2_utils.Ec2Utils.get_config",
    "دركف_يك_2_وتيلس_ف_2_يك_2_وتيلس_يك_2_وتيلس_جلب_اوس_كلينت": "drkv_ec2_utils_v2.ec2_utils.Ec2Utils.get_aws_client",
    "دركف_يك_2_وتيلس_ف_2_يك_2_وتيلس_يك_2_وتيلس_جلب_ترادير_كريدينتيال": "drkv_ec2_utils_v2.ec2_utils.Ec2Utils.get_trader_credential",
    "دركف_يك_2_وتيلس_ف_2_يك_2_وتيلس_يك_2_وتيلس_جلب_ديكريبتيد_باسورد": "drkv_ec2_utils_v2.ec2_utils.Ec2Utils.get_decrypted_password",
    "دركف_يك_2_وتيلس_ف_2_يك_2_وتيلس_يك_2_وتيلس_جلب_كونفيجس": "drkv_ec2_utils_v2.ec2_utils.Ec2Utils.get_configs",
    "دركف_يك_2_وتيلس_ف_2_يك_2_وتيلس_يك_2_وتيلس_صفّي_سيستيم_إعداد": "drkv_ec2_utils_v2.ec2_utils.Ec2Utils.filter_system_config",
    "دركف_يك_2_وتيلس_ف_2_يك_2_وتيلس_يك_2_وتيلس_ضبط_إعداد": "drkv_ec2_utils_v2.ec2_utils.Ec2Utils.set_config",
    "دركف_يك_2_وتيلس_ف_2_يك_2_وتيلس_يك_2_وتيلس_ينيتيات_تسجيل": "drkv_ec2_utils_v2.ec2_utils.Ec2Utils.initiate_logging",
}

DRKV_EC2_UTILS_V2_CONSTS = {
    "دركف_يك_2_وتيلس_ف_2_يك_2_وتيلس_SSM": "drkv_ec2_utils_v2.ec2_utils.SSM",
    "دركف_يك_2_وتيلس_ف_2_يك_2_وتيلس_بروسيس_ID": "drkv_ec2_utils_v2.ec2_utils.PROCESS_ID",
    "دركف_يك_2_وتيلس_ف_2_يك_2_وتيلس_سيكريتس_ماناجير": "drkv_ec2_utils_v2.ec2_utils.SECRETS_MANAGER",
    "دركف_يك_2_وتيلس_ف_2_يك_2_وتيلس_كوماند_ID": "drkv_ec2_utils_v2.ec2_utils.COMMAND_ID",
    "دركف_يك_2_وتيلس_ف_2_يك_2_وتيلس_ينتينديد_STATE": "drkv_ec2_utils_v2.ec2_utils.INTENDED_STATE",
    "دركف_يك_2_وتيلس_ف_2_يك_2_وتيلس_ينكريبتيون_IV": "drkv_ec2_utils_v2.ec2_utils.ENCRYPTION_IV",
    "دركف_يك_2_وتيلس_ف_2_يك_2_وتيلس_ينكريبتيون_KEY": "drkv_ec2_utils_v2.ec2_utils.ENCRYPTION_KEY",
    "دركف_يك_2_وتيلس_ف_2_يك_2_وتيلس_ينكودينج_ستشيم": "drkv_ec2_utils_v2.ec2_utils.ENCODING_SCHEME",
}

IMPORT_MODULES = ['drkv_ec2_utils_v2', 'drkv_ec2_utils_v2.ec2_utils']
IMPORT_CHECK = r"(?<![\w.])(?:drkv_ec2_utils_v2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DRKV_EC2_UTILS_V2_HELP = [
    "# drkv_ec2_utils_v2 - مكتبة drkv_ec2_utils_v2 للغة APL",
]

_DRKV_EC2_UTILS_V2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _drkv_ec2_utils_v2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DRKV_EC2_UTILS_V2_CONSTS:
        return DRKV_EC2_UTILS_V2_CONSTS[word]
    if word in DRKV_EC2_UTILS_V2_FUNCS:
        return DRKV_EC2_UTILS_V2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DRKV_EC2_UTILS_V2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DRKV_EC2_UTILS_V2_TOKEN.sub(_drkv_ec2_utils_v2_replace, text)
