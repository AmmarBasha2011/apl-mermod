"""مولّد تلقائياً — مكتبة mermod لـ APL.

مكتبة mermod للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mermod، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MERMOD_FUNCS = {
    "ميرمود_ميرجينج_إنشاء_عشوائي_ينتيرليفيد_ماسكس": "mermod.merging.create_random_interleaved_masks",
    "ميرمود_ميرجينج_ابلي_تيس_ين_بلاك": "mermod.merging.apply_ties_in_place",
    "ميرمود_ميرجينج_بريبار_باتشيس": "mermod.merging.prepare_batches",
    "ميرمود_ميرجينج_تشيك_يف_فريد": "mermod.merging.check_if_unique",
    "ميرمود_ميرجينج_جد_دوبليكاتيس": "mermod.merging.find_duplicates",
    "ميرمود_ميرجينج_جلب_أول_قيمة": "mermod.merging.get_first_value",
    "ميرمود_ميرجينج_جلب_برونيد_ديف": "mermod.merging.get_pruned_diff",
    "ميرمود_ميرجينج_جلب_تينسور_حجم_مب": "mermod.merging.get_tensor_size_mb",
    "ميرمود_ميرجينج_جلب_جوينت_برونيد_ديف": "mermod.merging.get_joint_pruned_diff",
    "ميرمود_ميرجينج_جلب_راند": "mermod.merging.get_rand",
    "ميرمود_ميرجينج_جلب_راندبيرم": "mermod.merging.get_randperm",
    "ميرمود_ميرجينج_جلب_يمبتي_هف_فهرس": "mermod.merging.get_empty_hf_index",
    "ميرمود_ميرجينج_حدّث_هف_فهرس_ين_بلاك": "mermod.merging.update_hf_index_in_place",
    "ميرمود_ميرجينج_سجل_سد": "mermod.merging.log_sd",
    "ميرمود_ميرجينج_قسّم_إلى_باتشيس": "mermod.merging.partition_to_batches",
    "ميرمود_ميرجينج_كل_تاسكس_فيكتورس_زيرو": "mermod.merging.all_tasks_vectors_zero",
    "ميرمود_ميرجينج_ماسك_عشوائي": "mermod.merging.mask_random",
    "ميرمود_ميرجينج_ميرج": "mermod.merging.merge",
    "ميرمود_ميرجينج_ميرج_إلى_أساس_سد": "mermod.merging.merge_to_base_sd",
    "ميرمود_وتيلس_احذف_سد": "mermod.utils.delete_sd",
    "ميرمود_وتيلس_بروجريس_بار": "mermod.utils.ProgressBar",
    "ميرمود_وتيلس_بروجريس_بار_حدّث": "mermod.utils.ProgressBar.update",
    "ميرمود_وتيلس_جلب_جبو_ريسيرفيد_ميموري_جب": "mermod.utils.get_gpu_reserved_memory_gb",
    "ميرمود_وتيلس_جلب_كبو_ريسيرفيد_ميموري_جب": "mermod.utils.get_cpu_reserved_memory_gb",
    "ميرمود_وتيلس_سجل_ميموري": "mermod.utils.log_memory",
    "ميرمود_وتيلس_فري_ميموري": "mermod.utils.free_memory",
    "ميرمود_يو_جلب_سد_نوع": "mermod.io.get_sd_type",
    "ميرمود_يو_جلب_ويغت_ناميس": "mermod.io.get_weight_names",
    "ميرمود_يو_حمّل_بارتيال_سد": "mermod.io.load_partial_sd",
    "ميرمود_يو_ساف_بارتيال_سد": "mermod.io.save_partial_sd",
    "ميرمود_يو_مكدير_تمب": "mermod.io.mkdir_tmp",
    "ميرمود_يو_ميرج_بارتيال_سدس": "mermod.io.merge_partial_sds",
}

MERMOD_CONSTS = {
    "ميرمود_يو_HF_MODEL_INDEX_FNAME": "mermod.io.HF_MODEL_INDEX_FNAME",
    "ميرمود_يو_فورمات_HF": "mermod.io.FORMAT_HF",
    "ميرمود_يو_فورمات_PT": "mermod.io.FORMAT_PT",
    "ميرمود_يو_فورمات_سافيتينسورس": "mermod.io.FORMAT_SAFETENSORS",
}

IMPORT_MODULES = ['mermod', 'mermod.io', 'mermod.merging', 'mermod.utils']
IMPORT_CHECK = r"(?<![\w.])(?:mermod)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MERMOD_HELP = [
    "# mermod - مكتبة mermod للغة APL",
]

_MERMOD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mermod_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MERMOD_CONSTS:
        return MERMOD_CONSTS[word]
    if word in MERMOD_FUNCS:
        return MERMOD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MERMOD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MERMOD_TOKEN.sub(_mermod_replace, text)
