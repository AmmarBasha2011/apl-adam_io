"""مولّد تلقائياً — مكتبة adam_io لـ APL.

مكتبة adam_io للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية adam_io، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ADAM_IO_FUNCS = {
    "ادام_يو_ادام_ادام_6050_D": "adam_io.adam.Adam6050D",
    "ادام_يو_ادام_ادام_6050_D_اوتبوت": "adam_io.adam.Adam6050D.output",
    "ادام_يو_ادام_ادام_6050_D_عند": "adam_io.adam.Adam6050D.on",
    "ادام_يو_ادام_ادام_6050_D_وف": "adam_io.adam.Adam6050D.off",
    "ادام_يو_ادام_ادام_6050_D_ينبوت": "adam_io.adam.Adam6050D.input",
    "ادام_يو_ديجيتال_يو_ديجيتال_اوتبوت": "adam_io.digital_io.DigitalOutput",
    "ادام_يو_ديجيتال_يو_ديجيتال_اوتبوت_اري": "adam_io.digital_io.DigitalOutput.array",
    "ادام_يو_ديجيتال_يو_ديجيتال_اوتبوت_اس_قاموس": "adam_io.digital_io.DigitalOutput.as_dict",
    "ادام_يو_ديجيتال_يو_ديجيتال_اوتبوت_امسح": "adam_io.digital_io.DigitalOutput.clear",
    "ادام_يو_ديجيتال_يو_ديجيتال_اوتبوت_بارس": "adam_io.digital_io.DigitalOutput.parse",
    "ادام_يو_ديجيتال_يو_ديجيتال_ينبوت": "adam_io.digital_io.DigitalInput",
    "ادام_يو_ريكويستور_ريكويستور": "adam_io.requestor.Requestor",
    "ادام_يو_ريكويستور_ريكويستور_اوتبوت": "adam_io.requestor.Requestor.output",
    "ادام_يو_ريكويستور_ريكويستور_ينبوت": "adam_io.requestor.Requestor.input",
    "ادام_يو_وتيلس_URI": "adam_io.utils.URI",
    "ادام_يو_وتيلس_فاليد_يبف_4": "adam_io.utils.valid_ipv4",
}

ADAM_IO_CONSTS = {
    "ادام_يو_AF_INET": "adam_io.AF_INET",
    "ادام_يو_ادام_ادام_6050_D_DI_COUNT": "adam_io.adam.Adam6050D.DI_COUNT",
    "ادام_يو_ادام_ادام_6050_D_DO_COUNT": "adam_io.adam.Adam6050D.DO_COUNT",
    "ادام_يو_وتيلس_AF_INET": "adam_io.utils.AF_INET",
    "ادام_يو_وتيلس_URI_ALL": "adam_io.utils.URI.ALL",
    "ادام_يو_وتيلس_URI_VALUE": "adam_io.utils.URI.VALUE",
    "ادام_يو_وتيلس_URI_ديجيتال_INPUT": "adam_io.utils.URI.DIGITAL_INPUT",
    "ادام_يو_وتيلس_URI_ديجيتال_اوتبوت": "adam_io.utils.URI.DIGITAL_OUTPUT",
}

IMPORT_MODULES = ['adam_io', 'adam_io.adam', 'adam_io.digital_io', 'adam_io.requestor', 'adam_io.utils']
IMPORT_CHECK = r"(?<![\w.])(?:adam_io)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ADAM_IO_HELP = [
    "# adam_io - مكتبة adam_io للغة APL",
]

_ADAM_IO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _adam_io_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ADAM_IO_CONSTS:
        return ADAM_IO_CONSTS[word]
    if word in ADAM_IO_FUNCS:
        return ADAM_IO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ADAM_IO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ADAM_IO_TOKEN.sub(_adam_io_replace, text)
