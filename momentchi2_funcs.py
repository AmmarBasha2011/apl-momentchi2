"""مولّد تلقائياً — مكتبة momentchi2 لـ APL.

مكتبة momentchi2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية momentchi2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MOMENTCHI2_FUNCS = {
    "مومينتشي_2_ميثودس_سو": "momentchi2.methods.sw",
    "مومينتشي_2_ميثودس_لب_4": "momentchi2.methods.lpb4",
    "مومينتشي_2_ميثودس_هب": "momentchi2.methods.hbe",
    "مومينتشي_2_ميثودس_وف": "momentchi2.methods.wf",
    "مومينتشي_2_وتيليتيس_تشيك_X_كل_بوسيتيف": "momentchi2.utilities.checkXAllPositive",
    "مومينتشي_2_وتيليتيس_تشيك_كويف_كل_بوسيتيف": "momentchi2.utilities.checkCoeffAllPositive",
    "مومينتشي_2_وتيليتيس_جلب_VDM_ب_فيك": "momentchi2.utilities.get_VDM_b_vec",
    "مومينتشي_2_وتيليتيس_جلب_X_خطأ": "momentchi2.utilities.getXError",
    "مومينتشي_2_وتيليتيس_جلب_أساس_فيكتور": "momentchi2.utilities.get_base_vector",
    "مومينتشي_2_وتيليتيس_جلب_ريل_بولي_روتس": "momentchi2.utilities.get_real_poly_roots",
    "مومينتشي_2_وتيليتيس_جلب_ستيلد_بولي_كويف": "momentchi2.utilities.get_Stilde_poly_coeff",
    "مومينتشي_2_وتيليتيس_جلب_فانديرموند": "momentchi2.utilities.get_vandermonde",
    "مومينتشي_2_وتيليتيس_جلب_كومولانت_فيك_فيكتوريسيد": "momentchi2.utilities.get_cumulant_vec_vectorised",
    "مومينتشي_2_وتيليتيس_جلب_كويف_خطأ": "momentchi2.utilities.getCoeffError",
    "مومينتشي_2_وتيليتيس_جلب_لامبداتيلد_1": "momentchi2.utilities.get_lambdatilde_1",
    "مومينتشي_2_وتيليتيس_جلب_لامبداتيلد_ب": "momentchi2.utilities.get_lambdatilde_p",
    "مومينتشي_2_وتيليتيس_جلب_مومينتس_فروم_كومولانتس": "momentchi2.utilities.get_moments_from_cumulants",
    "مومينتشي_2_وتيليتيس_جلب_ميكسيد_بفال_فيك": "momentchi2.utilities.get_mixed_pval_vec",
    "مومينتشي_2_وتيليتيس_جلب_ويغتيد_مجموع_من_تشي_سكواريد_مومينتس": "momentchi2.utilities.get_weighted_sum_of_chi_squared_moments",
    "مومينتشي_2_وتيليتيس_جلب_يث_كويف_من_ستيلد_بولي": "momentchi2.utilities.get_ith_coeff_of_Stilde_poly",
    "مومينتشي_2_وتيليتيس_جين_اند_سولف_VDM_سيستيم": "momentchi2.utilities.gen_and_solve_VDM_system",
    "مومينتشي_2_وتيليتيس_حدّث_مومينتس": "momentchi2.utilities.update_moments",
    "مومينتشي_2_وتيليتيس_ديت_فرق_نمات": "momentchi2.utilities.det_deltaNmat",
    "مومينتشي_2_وتيليتيس_فرق_نمات_ابليد": "momentchi2.utilities.deltaNmat_applied",
    "مومينتشي_2_وتيليتيس_مجموع_من_بويرس": "momentchi2.utilities.sum_of_powers",
}

MOMENTCHI2_CONSTS = {
}

IMPORT_MODULES = ['momentchi2', 'momentchi2.methods', 'momentchi2.utilities']
IMPORT_CHECK = r"(?<![\w.])(?:momentchi2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MOMENTCHI2_HELP = [
    "# momentchi2 - مكتبة momentchi2 للغة APL",
]

_MOMENTCHI2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _momentchi2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MOMENTCHI2_CONSTS:
        return MOMENTCHI2_CONSTS[word]
    if word in MOMENTCHI2_FUNCS:
        return MOMENTCHI2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MOMENTCHI2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MOMENTCHI2_TOKEN.sub(_momentchi2_replace, text)
