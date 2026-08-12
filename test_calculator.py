import pytest
from CalculatorLogic import CalculatorLogic

@pytest.fixture
def calc():
    """إنشاء كائن جديد من الحاسبة قبل كل اختبار."""
    return CalculatorLogic()


# ==========================================
# 1. اختبارات إدخال وتعديل النص (UI State)
# ==========================================

def test_initial_state(calc):
    assert calc.expression == "0"


def test_append_digits(calc):
    calc.append_character("1")
    calc.append_character("2")
    assert calc.expression == "12"


def test_append_operators(calc):
    calc.append_character("5")
    calc.append_character("+")
    calc.append_character("3")
    assert calc.expression == "5+3"


def test_replace_operator_if_consecutive(calc):
    calc.append_character("5")
    calc.append_character("+")
    calc.append_character("*")  # يجب استبدال + بـ *
    assert calc.expression == "5*"


def test_clear(calc):
    calc.append_character("9")
    calc.append_character("+")
    assert calc.clear() == "0"
    assert calc.expression == "0"


def test_backspace(calc):
    calc.append_character("1")
    calc.append_character("2")
    calc.append_character("3")
    calc.backspace()
    assert calc.expression == "12"

    calc.backspace()
    calc.backspace()
    assert calc.expression == "0"  # الرجوع للحالة الافتراضية عند الفراغ


# ==========================================
# 2. اختبارات خوارزمية الحساب (evaluate_simple)
# ==========================================

def test_evaluate_basic_operations(calc):
    assert calc.evaluate_simple("10+5") == 15.0
    assert calc.evaluate_simple("10-4") == 6.0
    assert calc.evaluate_simple ("4*3") == 12.0
    assert calc.evaluate_simple("12/4") == 3.0


def test_evaluate_precedence(calc):
    # الضرب والقسمة قبل الجمع والطرح
    assert calc.evaluate_simple("2+3*4") == 14.0
    assert calc.evaluate_simple("10-6/2") == 7.0


def test_evaluate_negative_numbers(calc):
    # دعم الأعداد السالبة (Unary Minus)
    assert calc.evaluate_simple("-5+3") == -2.0
    assert calc.evaluate_simple("10*-2") == -20.0


def test_evaluate_parentheses(calc):
    # الأقواس لترجيح الأولوية
    assert calc.evaluate_simple("(2+3)*4") == 20.0
    assert calc.evaluate_simple("10/(5-3)") == 5.0


def test_evaluate_division_by_zero(calc):
    with pytest.raises(ZeroDivisionError):
        calc.evaluate_simple("5/0")


def test_evaluate_invalid_syntax(calc):
    with pytest.raises(ValueError):
        calc.evaluate_simple("5++3")

    with pytest.raises(ValueError):
        calc.evaluate_simple("(5+3")


# ==========================================
# 3. اختبارات العمليات الحسابية والنسبة المئوية
# ==========================================

def test_calculate_percentage(calc):
    calc.append_character("50")
    calc.append_character("%")  # ستحول إلى /100
    assert calc.calculate() == "0.5"


def test_calculate_resets_after_digit(calc):
    calc.append_character("5")
    calc.append_character("+")
    calc.append_character("5")
    calc.calculate()  # النتيجة 10

    # عند إدخال رقم جديد يجب إغلاق النتيجة القديمة والبدء برقم جديد
    calc.append_character("3")
    assert calc.expression == "3"


# ==========================================
# 4. اختبارات العمليات الأحادية (Unary Ops)
# ==========================================

def test_square_root(calc):
    calc.append_character("16")
    assert calc.square_root() == "4"


def test_square_root_negative_error(calc):
    calc.append_character("-9")
    assert calc.square_root() == "Error"


def test_square(calc):
    calc.append_character("5")
    assert calc.square() == "25"


def test_reciprocal(calc):
    calc.append_character("4")
    assert calc.reciprocal() == "0.25"


def test_reciprocal_zero_error(calc):
    calc.append_character("0")
    assert calc.reciprocal() == "Error"


def test_toggle_sign(calc):
    calc.append_character("7")
    assert calc.toggle_sign() == "-7"
    assert calc.toggle_sign() == "7"


# ==========================================
# 5. اختبارات معالجة الأخطاء والتنسيق
# ==========================================

def test_division_by_zero_handling(calc):
    calc.append_character("8")
    calc.append_character("/")
    calc.append_character("0")
    assert calc.calculate() == "Error"


def test_formatting_integers_and_floats(calc):
    # تحويل الأعداد الصحيحة من float إلى int في العرض
    assert calc._format_result(5.0) == "5"
    assert calc._format_result(5.25) == "5.25"