
import re


def ترجمة_الكود(code):
    # حماية النصوص والتعليقات من التغيير
    pattern = r"""("(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|#[^\n]*|(?<!\w)(?:غير ذلك|صدر|لو|إذا|اذا|جمد)(?!\w)|،)"""

    def تحويل(match):
        token = match.group()

        if token == "لو":
            return "if"
        elif token in ("إذا", "اذا"):
            return "if"
        elif token == "جمد":
            return "lambda"
        elif token == "،":
            return ","
        elif token == "صدر":
            return "import"
        elif token == "غير ذلك":
            return "else"

        return token

    return re.sub(pattern, تحويل, code)


def تشغيل_المشروع(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            arabic_code = file.read()

        translated_code = ترجمة_الكود(arabic_code)

        namespace = globals().copy()
        namespace["__name__"] = "__main__"
        namespace["__file__"] = file_path

        compiled_code = compile(
            translated_code,
            file_path,
            "exec"
        )

        exec(compiled_code, namespace)

    except IndentationError as error:
        print("خطأ في المسافات البادئة!")
        print(f"السطر: {error.lineno}")
        print(f"التفاصيل: {error.msg}")

    except SyntaxError as error:
        print("خطأ في كتابة الكود!")
        print(f"السطر: {error.lineno}")
        print(f"التفاصيل: {error.msg}")

    except NameError as error:
        print("اسم متغير أو دالة غير معروف!")
        print(f"التفاصيل: {error}")

    except Exception as error:
        print("حدث خطأ أثناء تشغيل البرنامج!")
        print(f"نوع الخطأ: {type(error).__name__}")
        print(f"التفاصيل: {error}")


def سجل(text):
    """إخراج النص على الطرفية"""
    print(text)


def احفظ(data):
    """إرجاع الناتج"""
    return data


def عندما_يضغط_الزر(button_name, event_action):
    """واجهة أولية للتعامل مع أحداث الأزرار"""
    print(f"[System] Monitoring keyboard button: '{button_name}'")


def ادخل(السؤال):
    """طلب إدخال قيمة من المستخدم"""
    return input(السؤال)
