"""مولّد تلقائياً — مكتبة ajsonrpc لـ APL.

مكتبة ajsonrpc للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ajsonrpc، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AJSONRPC_FUNCS = {
    "اجسونربك_باكيند_تورنادو_جسونربك_تورنادو": "ajsonrpc.backend.tornado.JSONRPCTornado",
    "اجسونربك_باكيند_سانيك_جسونربك_سانيك": "ajsonrpc.backend.sanic.JSONRPCSanic",
    "اجسونربك_باكيند_كوارت_جسونربك_كوارت": "ajsonrpc.backend.quart.JSONRPCQuart",
    "اجسونربك_باكيند_كومون_كومون_باكيند": "ajsonrpc.backend.common.CommonBackend",
    "اجسونربك_باكيند_كومون_كومون_باكيند_أضف_فونكتيون": "ajsonrpc.backend.common.CommonBackend.add_function",
    "اجسونربك_باكيند_كومون_كومون_باكيند_أضف_كلاس": "ajsonrpc.backend.common.CommonBackend.add_class",
    "اجسونربك_باكيند_كومون_كومون_باكيند_أضف_وبجيكت": "ajsonrpc.backend.common.CommonBackend.add_object",
    "اجسونربك_ديسباتشير_ديسباتشير": "ajsonrpc.dispatcher.Dispatcher",
    "اجسونربك_ديسباتشير_ديسباتشير_أضف_بروتوتيب": "ajsonrpc.dispatcher.Dispatcher.add_prototype",
    "اجسونربك_ديسباتشير_ديسباتشير_أضف_فونكتيون": "ajsonrpc.dispatcher.Dispatcher.add_function",
    "اجسونربك_ديسباتشير_ديسباتشير_أضف_كلاس": "ajsonrpc.dispatcher.Dispatcher.add_class",
    "اجسونربك_ديسباتشير_ديسباتشير_أضف_وبجيكت": "ajsonrpc.dispatcher.Dispatcher.add_object",
    "اجسونربك_كور_جسونربك_20_استثناء": "ajsonrpc.core.JSONRPC20Exception",
    "اجسونربك_كور_جسونربك_20_باتش_ريسبونس": "ajsonrpc.core.JSONRPC20BatchResponse",
    "اجسونربك_كور_جسونربك_20_باتش_ريسبونس_أدرج": "ajsonrpc.core.JSONRPC20BatchResponse.insert",
    "اجسونربك_كور_جسونربك_20_باتش_ريكويست": "ajsonrpc.core.JSONRPC20BatchRequest",
    "اجسونربك_كور_جسونربك_20_باتش_ريكويست_أدرج": "ajsonrpc.core.JSONRPC20BatchRequest.insert",
    "اجسونربك_كور_جسونربك_20_بارس_خطأ": "ajsonrpc.core.JSONRPC20ParseError",
    "اجسونربك_كور_جسونربك_20_خطأ": "ajsonrpc.core.JSONRPC20Error",
    "اجسونربك_كور_جسونربك_20_خطأ_فاليدات_بودي": "ajsonrpc.core.JSONRPC20Error.validate_body",
    "اجسونربك_كور_جسونربك_20_خطأ_فاليدات_كود": "ajsonrpc.core.JSONRPC20Error.validate_code",
    "اجسونربك_كور_جسونربك_20_خطأ_فاليدات_ميساج": "ajsonrpc.core.JSONRPC20Error.validate_message",
    "اجسونربك_كور_جسونربك_20_ديسباتش_استثناء": "ajsonrpc.core.JSONRPC20DispatchException",
    "اجسونربك_كور_جسونربك_20_ريسبونس": "ajsonrpc.core.JSONRPC20Response",
    "اجسونربك_كور_جسونربك_20_ريسبونس_فاليدات_خطأ": "ajsonrpc.core.JSONRPC20Response.validate_error",
    "اجسونربك_كور_جسونربك_20_ريسبونس_فاليدات_يد": "ajsonrpc.core.JSONRPC20Response.validate_id",
    "اجسونربك_كور_جسونربك_20_ريسبونس_يد_وارنينج": "ajsonrpc.core.JSONRPC20ResponseIdWarning",
    "اجسونربك_كور_جسونربك_20_ريكويست": "ajsonrpc.core.JSONRPC20Request",
    "اجسونربك_كور_جسونربك_20_ريكويست_فاليدات_بارامس": "ajsonrpc.core.JSONRPC20Request.validate_params",
    "اجسونربك_كور_جسونربك_20_ريكويست_فاليدات_ميثود": "ajsonrpc.core.JSONRPC20Request.validate_method",
    "اجسونربك_كور_جسونربك_20_ريكويست_فاليدات_يد": "ajsonrpc.core.JSONRPC20Request.validate_id",
    "اجسونربك_كور_جسونربك_20_ريكويست_فروم_بودي": "ajsonrpc.core.JSONRPC20Request.from_body",
    "اجسونربك_كور_جسونربك_20_ريكويست_يد_وارنينج": "ajsonrpc.core.JSONRPC20RequestIdWarning",
    "اجسونربك_كور_جسونربك_20_سبيسيفيك_خطأ": "ajsonrpc.core.JSONRPC20SpecificError",
    "اجسونربك_كور_جسونربك_20_سيرفير_خطأ": "ajsonrpc.core.JSONRPC20ServerError",
    "اجسونربك_كور_جسونربك_20_ميثود_نوت_فاوند": "ajsonrpc.core.JSONRPC20MethodNotFound",
    "اجسونربك_كور_جسونربك_20_ينتيرنال_خطأ": "ajsonrpc.core.JSONRPC20InternalError",
    "اجسونربك_كور_جسونربك_20_ينفاليد_بارامس": "ajsonrpc.core.JSONRPC20InvalidParams",
    "اجسونربك_كور_جسونربك_20_ينفاليد_ريكويست": "ajsonrpc.core.JSONRPC20InvalidRequest",
    "اجسونربك_ماناجير_اسينك_جسونربك_ريسبونس_ماناجير": "ajsonrpc.manager.AsyncJSONRPCResponseManager",
    "اجسونربك_ماناجير_اسينك_جسونربك_ريسبونس_ماناجير_جلب_بيلود_فور_بيلود": "ajsonrpc.manager.AsyncJSONRPCResponseManager.get_payload_for_payload",
    "اجسونربك_ماناجير_اسينك_جسونربك_ريسبونس_ماناجير_جلب_ريسبونس_فور_بيلود": "ajsonrpc.manager.AsyncJSONRPCResponseManager.get_response_for_payload",
    "اجسونربك_ماناجير_اسينك_جسونربك_ريسبونس_ماناجير_جلب_ريسبونس_فور_ريكويست": "ajsonrpc.manager.AsyncJSONRPCResponseManager.get_response_for_request",
    "اجسونربك_ماناجير_اسينك_جسونربك_ريسبونس_ماناجير_جلب_ريسبونس_فور_ريكويست_بودي": "ajsonrpc.manager.AsyncJSONRPCResponseManager.get_response_for_request_body",
    "اجسونربك_وتيلس_هل_ينفاليد_بارامس": "ajsonrpc.utils.is_invalid_params",
}

AJSONRPC_CONSTS = {
    "اجسونربك_كور_جسونربك_20_بارس_خطأ_CODE": "ajsonrpc.core.JSONRPC20ParseError.CODE",
    "اجسونربك_كور_جسونربك_20_بارس_خطأ_ميساج": "ajsonrpc.core.JSONRPC20ParseError.MESSAGE",
    "اجسونربك_كور_جسونربك_20_سيرفير_خطأ_CODE": "ajsonrpc.core.JSONRPC20ServerError.CODE",
    "اجسونربك_كور_جسونربك_20_سيرفير_خطأ_ميساج": "ajsonrpc.core.JSONRPC20ServerError.MESSAGE",
    "اجسونربك_كور_جسونربك_20_ميثود_نوت_فاوند_CODE": "ajsonrpc.core.JSONRPC20MethodNotFound.CODE",
    "اجسونربك_كور_جسونربك_20_ميثود_نوت_فاوند_ميساج": "ajsonrpc.core.JSONRPC20MethodNotFound.MESSAGE",
    "اجسونربك_كور_جسونربك_20_ينتيرنال_خطأ_CODE": "ajsonrpc.core.JSONRPC20InternalError.CODE",
    "اجسونربك_كور_جسونربك_20_ينتيرنال_خطأ_ميساج": "ajsonrpc.core.JSONRPC20InternalError.MESSAGE",
    "اجسونربك_كور_جسونربك_20_ينفاليد_بارامس_CODE": "ajsonrpc.core.JSONRPC20InvalidParams.CODE",
    "اجسونربك_كور_جسونربك_20_ينفاليد_بارامس_ميساج": "ajsonrpc.core.JSONRPC20InvalidParams.MESSAGE",
    "اجسونربك_كور_جسونربك_20_ينفاليد_ريكويست_CODE": "ajsonrpc.core.JSONRPC20InvalidRequest.CODE",
    "اجسونربك_كور_جسونربك_20_ينفاليد_ريكويست_ميساج": "ajsonrpc.core.JSONRPC20InvalidRequest.MESSAGE",
}

IMPORT_MODULES = ['ajsonrpc', 'ajsonrpc.backend.common', 'ajsonrpc.backend.quart', 'ajsonrpc.backend.sanic', 'ajsonrpc.backend.tornado', 'ajsonrpc.core', 'ajsonrpc.dispatcher', 'ajsonrpc.manager', 'ajsonrpc.utils']
IMPORT_CHECK = r"(?<![\w.])(?:ajsonrpc)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AJSONRPC_HELP = [
    "# ajsonrpc - مكتبة ajsonrpc للغة APL",
]

_AJSONRPC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ajsonrpc_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AJSONRPC_CONSTS:
        return AJSONRPC_CONSTS[word]
    if word in AJSONRPC_FUNCS:
        return AJSONRPC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AJSONRPC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AJSONRPC_TOKEN.sub(_ajsonrpc_replace, text)
