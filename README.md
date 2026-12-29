Last updated: 2026-12-08

# مكتبة mermod للغة APL

مكتبة mermod للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mermod`.

## التثبيت

```
عمار مكتبة تحميل mermod
```

أو من داخل مشروعك:

```apl
استورد mermod
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mermod`، فلازم تكون متسطبة:

```
pip install mermod
```

## الكلمات اللي بتضيفها

**36 عنصراً عربياً** (الدوال: 32، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ميرمود_ميرجينج_إنشاء_عشوائي_ينتيرليفيد_ماسكس` | `mermod.merging.create_random_interleaved_masks` | دالة |
| `ميرمود_ميرجينج_ابلي_تيس_ين_بلاك` | `mermod.merging.apply_ties_in_place` | دالة |
| `ميرمود_ميرجينج_بريبار_باتشيس` | `mermod.merging.prepare_batches` | دالة |
| `ميرمود_ميرجينج_تشيك_يف_فريد` | `mermod.merging.check_if_unique` | دالة |
| `ميرمود_ميرجينج_جد_دوبليكاتيس` | `mermod.merging.find_duplicates` | دالة |
| `ميرمود_ميرجينج_جلب_أول_قيمة` | `mermod.merging.get_first_value` | دالة |
| `ميرمود_ميرجينج_جلب_برونيد_ديف` | `mermod.merging.get_pruned_diff` | دالة |
| `ميرمود_ميرجينج_جلب_تينسور_حجم_مب` | `mermod.merging.get_tensor_size_mb` | دالة |
| `ميرمود_ميرجينج_جلب_جوينت_برونيد_ديف` | `mermod.merging.get_joint_pruned_diff` | دالة |
| `ميرمود_ميرجينج_جلب_راند` | `mermod.merging.get_rand` | دالة |
| `ميرمود_ميرجينج_جلب_راندبيرم` | `mermod.merging.get_randperm` | دالة |
| `ميرمود_ميرجينج_جلب_يمبتي_هف_فهرس` | `mermod.merging.get_empty_hf_index` | دالة |
| `ميرمود_ميرجينج_حدّث_هف_فهرس_ين_بلاك` | `mermod.merging.update_hf_index_in_place` | دالة |
| `ميرمود_ميرجينج_سجل_سد` | `mermod.merging.log_sd` | دالة |
| `ميرمود_ميرجينج_قسّم_إلى_باتشيس` | `mermod.merging.partition_to_batches` | دالة |
| `ميرمود_ميرجينج_كل_تاسكس_فيكتورس_زيرو` | `mermod.merging.all_tasks_vectors_zero` | دالة |
| `ميرمود_ميرجينج_ماسك_عشوائي` | `mermod.merging.mask_random` | دالة |
| `ميرمود_ميرجينج_ميرج` | `mermod.merging.merge` | دالة |
| `ميرمود_ميرجينج_ميرج_إلى_أساس_سد` | `mermod.merging.merge_to_base_sd` | دالة |
| `ميرمود_وتيلس_احذف_سد` | `mermod.utils.delete_sd` | دالة |
| `ميرمود_وتيلس_بروجريس_بار` | `mermod.utils.ProgressBar` | دالة |
| `ميرمود_وتيلس_بروجريس_بار_حدّث` | `mermod.utils.ProgressBar.update` | دالة |
| `ميرمود_وتيلس_جلب_جبو_ريسيرفيد_ميموري_جب` | `mermod.utils.get_gpu_reserved_memory_gb` | دالة |
| `ميرمود_وتيلس_جلب_كبو_ريسيرفيد_ميموري_جب` | `mermod.utils.get_cpu_reserved_memory_gb` | دالة |
| `ميرمود_وتيلس_سجل_ميموري` | `mermod.utils.log_memory` | دالة |
| `ميرمود_وتيلس_فري_ميموري` | `mermod.utils.free_memory` | دالة |
| `ميرمود_يو_جلب_سد_نوع` | `mermod.io.get_sd_type` | دالة |
| `ميرمود_يو_جلب_ويغت_ناميس` | `mermod.io.get_weight_names` | دالة |
| `ميرمود_يو_حمّل_بارتيال_سد` | `mermod.io.load_partial_sd` | دالة |
| `ميرمود_يو_ساف_بارتيال_سد` | `mermod.io.save_partial_sd` | دالة |
| `ميرمود_يو_مكدير_تمب` | `mermod.io.mkdir_tmp` | دالة |
| `ميرمود_يو_ميرج_بارتيال_سدس` | `mermod.io.merge_partial_sds` | دالة |
| `ميرمود_يو_HF_MODEL_INDEX_FNAME` | `mermod.io.HF_MODEL_INDEX_FNAME` | ثابت |
| `ميرمود_يو_فورمات_HF` | `mermod.io.FORMAT_HF` | ثابت |
| `ميرمود_يو_فورمات_PT` | `mermod.io.FORMAT_PT` | ثابت |
| `ميرمود_يو_فورمات_سافيتينسورس` | `mermod.io.FORMAT_SAFETENSORS` | ثابت |
