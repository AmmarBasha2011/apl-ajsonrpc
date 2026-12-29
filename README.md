Last updated: 2026-12-04

# مكتبة ajsonrpc للغة APL

مكتبة ajsonrpc للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ajsonrpc`.

## التثبيت

```
عمار مكتبة تحميل ajsonrpc
```

أو من داخل مشروعك:

```apl
استورد ajsonrpc
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ajsonrpc`، فلازم تكون متسطبة:

```
pip install ajsonrpc
```

## الكلمات اللي بتضيفها

**57 عنصراً عربياً** (الدوال: 45، الثوابت: 12).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اجسونربك_باكيند_تورنادو_جسونربك_تورنادو` | `ajsonrpc.backend.tornado.JSONRPCTornado` | دالة |
| `اجسونربك_باكيند_سانيك_جسونربك_سانيك` | `ajsonrpc.backend.sanic.JSONRPCSanic` | دالة |
| `اجسونربك_باكيند_كوارت_جسونربك_كوارت` | `ajsonrpc.backend.quart.JSONRPCQuart` | دالة |
| `اجسونربك_باكيند_كومون_كومون_باكيند` | `ajsonrpc.backend.common.CommonBackend` | دالة |
| `اجسونربك_باكيند_كومون_كومون_باكيند_أضف_فونكتيون` | `ajsonrpc.backend.common.CommonBackend.add_function` | دالة |
| `اجسونربك_باكيند_كومون_كومون_باكيند_أضف_كلاس` | `ajsonrpc.backend.common.CommonBackend.add_class` | دالة |
| `اجسونربك_باكيند_كومون_كومون_باكيند_أضف_وبجيكت` | `ajsonrpc.backend.common.CommonBackend.add_object` | دالة |
| `اجسونربك_ديسباتشير_ديسباتشير` | `ajsonrpc.dispatcher.Dispatcher` | دالة |
| `اجسونربك_ديسباتشير_ديسباتشير_أضف_بروتوتيب` | `ajsonrpc.dispatcher.Dispatcher.add_prototype` | دالة |
| `اجسونربك_ديسباتشير_ديسباتشير_أضف_فونكتيون` | `ajsonrpc.dispatcher.Dispatcher.add_function` | دالة |
| `اجسونربك_ديسباتشير_ديسباتشير_أضف_كلاس` | `ajsonrpc.dispatcher.Dispatcher.add_class` | دالة |
| `اجسونربك_ديسباتشير_ديسباتشير_أضف_وبجيكت` | `ajsonrpc.dispatcher.Dispatcher.add_object` | دالة |
| `اجسونربك_كور_جسونربك_20_استثناء` | `ajsonrpc.core.JSONRPC20Exception` | دالة |
| `اجسونربك_كور_جسونربك_20_باتش_ريسبونس` | `ajsonrpc.core.JSONRPC20BatchResponse` | دالة |
| `اجسونربك_كور_جسونربك_20_باتش_ريسبونس_أدرج` | `ajsonrpc.core.JSONRPC20BatchResponse.insert` | دالة |
| `اجسونربك_كور_جسونربك_20_باتش_ريكويست` | `ajsonrpc.core.JSONRPC20BatchRequest` | دالة |
| `اجسونربك_كور_جسونربك_20_باتش_ريكويست_أدرج` | `ajsonrpc.core.JSONRPC20BatchRequest.insert` | دالة |
| `اجسونربك_كور_جسونربك_20_بارس_خطأ` | `ajsonrpc.core.JSONRPC20ParseError` | دالة |
| `اجسونربك_كور_جسونربك_20_خطأ` | `ajsonrpc.core.JSONRPC20Error` | دالة |
| `اجسونربك_كور_جسونربك_20_خطأ_فاليدات_بودي` | `ajsonrpc.core.JSONRPC20Error.validate_body` | دالة |
| `اجسونربك_كور_جسونربك_20_خطأ_فاليدات_كود` | `ajsonrpc.core.JSONRPC20Error.validate_code` | دالة |
| `اجسونربك_كور_جسونربك_20_خطأ_فاليدات_ميساج` | `ajsonrpc.core.JSONRPC20Error.validate_message` | دالة |
| `اجسونربك_كور_جسونربك_20_ديسباتش_استثناء` | `ajsonrpc.core.JSONRPC20DispatchException` | دالة |
| `اجسونربك_كور_جسونربك_20_ريسبونس` | `ajsonrpc.core.JSONRPC20Response` | دالة |
| `اجسونربك_كور_جسونربك_20_ريسبونس_فاليدات_خطأ` | `ajsonrpc.core.JSONRPC20Response.validate_error` | دالة |
| `اجسونربك_كور_جسونربك_20_ريسبونس_فاليدات_يد` | `ajsonrpc.core.JSONRPC20Response.validate_id` | دالة |
| `اجسونربك_كور_جسونربك_20_ريسبونس_يد_وارنينج` | `ajsonrpc.core.JSONRPC20ResponseIdWarning` | دالة |
| `اجسونربك_كور_جسونربك_20_ريكويست` | `ajsonrpc.core.JSONRPC20Request` | دالة |
| `اجسونربك_كور_جسونربك_20_ريكويست_فاليدات_بارامس` | `ajsonrpc.core.JSONRPC20Request.validate_params` | دالة |
| `اجسونربك_كور_جسونربك_20_ريكويست_فاليدات_ميثود` | `ajsonrpc.core.JSONRPC20Request.validate_method` | دالة |
| `اجسونربك_كور_جسونربك_20_ريكويست_فاليدات_يد` | `ajsonrpc.core.JSONRPC20Request.validate_id` | دالة |
| `اجسونربك_كور_جسونربك_20_ريكويست_فروم_بودي` | `ajsonrpc.core.JSONRPC20Request.from_body` | دالة |
| `اجسونربك_كور_جسونربك_20_ريكويست_يد_وارنينج` | `ajsonrpc.core.JSONRPC20RequestIdWarning` | دالة |
| `اجسونربك_كور_جسونربك_20_سبيسيفيك_خطأ` | `ajsonrpc.core.JSONRPC20SpecificError` | دالة |
| `اجسونربك_كور_جسونربك_20_سيرفير_خطأ` | `ajsonrpc.core.JSONRPC20ServerError` | دالة |
| `اجسونربك_كور_جسونربك_20_ميثود_نوت_فاوند` | `ajsonrpc.core.JSONRPC20MethodNotFound` | دالة |
| `اجسونربك_كور_جسونربك_20_ينتيرنال_خطأ` | `ajsonrpc.core.JSONRPC20InternalError` | دالة |
| `اجسونربك_كور_جسونربك_20_ينفاليد_بارامس` | `ajsonrpc.core.JSONRPC20InvalidParams` | دالة |
| `اجسونربك_كور_جسونربك_20_ينفاليد_ريكويست` | `ajsonrpc.core.JSONRPC20InvalidRequest` | دالة |
| `اجسونربك_ماناجير_اسينك_جسونربك_ريسبونس_ماناجير` | `ajsonrpc.manager.AsyncJSONRPCResponseManager` | دالة |
| `اجسونربك_ماناجير_اسينك_جسونربك_ريسبونس_ماناجير_جلب_بيلود_فور_بيلود` | `ajsonrpc.manager.AsyncJSONRPCResponseManager.get_payload_for_payload` | دالة |
| `اجسونربك_ماناجير_اسينك_جسونربك_ريسبونس_ماناجير_جلب_ريسبونس_فور_بيلود` | `ajsonrpc.manager.AsyncJSONRPCResponseManager.get_response_for_payload` | دالة |
| `اجسونربك_ماناجير_اسينك_جسونربك_ريسبونس_ماناجير_جلب_ريسبونس_فور_ريكويست` | `ajsonrpc.manager.AsyncJSONRPCResponseManager.get_response_for_request` | دالة |
| `اجسونربك_ماناجير_اسينك_جسونربك_ريسبونس_ماناجير_جلب_ريسبونس_فور_ريكويست_بودي` | `ajsonrpc.manager.AsyncJSONRPCResponseManager.get_response_for_request_body` | دالة |
| `اجسونربك_وتيلس_هل_ينفاليد_بارامس` | `ajsonrpc.utils.is_invalid_params` | دالة |
| `اجسونربك_كور_جسونربك_20_بارس_خطأ_CODE` | `ajsonrpc.core.JSONRPC20ParseError.CODE` | ثابت |
| `اجسونربك_كور_جسونربك_20_بارس_خطأ_ميساج` | `ajsonrpc.core.JSONRPC20ParseError.MESSAGE` | ثابت |
| `اجسونربك_كور_جسونربك_20_سيرفير_خطأ_CODE` | `ajsonrpc.core.JSONRPC20ServerError.CODE` | ثابت |
| `اجسونربك_كور_جسونربك_20_سيرفير_خطأ_ميساج` | `ajsonrpc.core.JSONRPC20ServerError.MESSAGE` | ثابت |
| `اجسونربك_كور_جسونربك_20_ميثود_نوت_فاوند_CODE` | `ajsonrpc.core.JSONRPC20MethodNotFound.CODE` | ثابت |
| `اجسونربك_كور_جسونربك_20_ميثود_نوت_فاوند_ميساج` | `ajsonrpc.core.JSONRPC20MethodNotFound.MESSAGE` | ثابت |
| `اجسونربك_كور_جسونربك_20_ينتيرنال_خطأ_CODE` | `ajsonrpc.core.JSONRPC20InternalError.CODE` | ثابت |
| `اجسونربك_كور_جسونربك_20_ينتيرنال_خطأ_ميساج` | `ajsonrpc.core.JSONRPC20InternalError.MESSAGE` | ثابت |
| `اجسونربك_كور_جسونربك_20_ينفاليد_بارامس_CODE` | `ajsonrpc.core.JSONRPC20InvalidParams.CODE` | ثابت |
| `اجسونربك_كور_جسونربك_20_ينفاليد_بارامس_ميساج` | `ajsonrpc.core.JSONRPC20InvalidParams.MESSAGE` | ثابت |
| `اجسونربك_كور_جسونربك_20_ينفاليد_ريكويست_CODE` | `ajsonrpc.core.JSONRPC20InvalidRequest.CODE` | ثابت |
| `اجسونربك_كور_جسونربك_20_ينفاليد_ريكويست_ميساج` | `ajsonrpc.core.JSONRPC20InvalidRequest.MESSAGE` | ثابت |
