"""User-interface strings and Arabic translation tables (pure data, no dependencies)."""

T = {
    "en": {
        "title": "Smart Clinic",
        "hero_h": "AI-assisted analysis of symptoms, X-rays and reports",
        "hero_p": "Supporting tools for your clinical team, in one page.",
        "disclaimer": "Educational demo only. Not a medical device.",
        "tab1": "Symptoms", "tab2": "Chest X-ray", "tab3": "Reports",
        "sentence": "Arabic sentence", "pick": "Pick symptoms",
        "write_symptoms": "Describe your symptoms in Arabic",
        "predict": "Predict disease", "loading_ar": "Loading Arabic model (first time is slow)...",
        "detected": "Detected symptoms", "none_detected": "No symptoms detected in the sentence.",
        "unreliable": "The Arabic model flagged {n} symptoms - its weights were probably not loaded correctly. Result is not reliable.",
        "pred_disease": "Predicted disease", "select_one": "Select at least one symptom.",
        "symptoms_label": "Symptoms (English names)",
        "upload_xray": "Upload a chest X-ray (PNG/JPG)", "analyze": "Analyze",
        "running": "Running E6 + E7 ensemble...", "flagged_h": "Flagged",
        "nothing": "nothing above threshold",
        "c_label": "Finding", "c_score": "Score", "c_thr": "Threshold", "c_flag": "Flagged",
        "auc": "Ensemble test macro-AUC",
        "report_h": "Analyze a radiology report",
        "report_in": "Paste the report text (English only)",
        "analyze_report": "Analyze report", "paste_first": "Please paste a report first.",
        "loading_rad": "Loading RadGraph + medSpaCy (first time is slow)...",
        "no_venv": "venv_rad not found. Create it first (see the setup steps).",
        "working": "Analyzing...",
        "present": "Present findings", "uncertain": "Uncertain",
        "negated": "Negated (not present)", "neg_unc": "Negated & uncertain",
        "all_findings": "All extracted findings",
        "browse": "Browse pre-computed results (3677 Indiana reports)",
        "report": "Report", "label": "Label",
        "ill1": "Describe how you feel", "ill2": "Upload a chest X-ray", "ill3": "Paste a radiology report",
        "report_summary": "Report summary",
        "s_present": "The report mentions {items}.",
        "s_unc": "It also raises the possibility of {items} (not confirmed).",
        "s_unc_only": "The report does not state any definite findings, but raises the possibility of {items}.",
        "s_none": "The report does not mention any clear positive findings.",
        "s_neg": "It rules out {items}.",
        "s_negunc": "{items} seems unlikely, but this is not certain.",
    },
    "ar": {
        "title": "العيادة الذكية",
        "hero_h": "تحليل الأعراض والأشعة والتقارير بدعم الذكاء الاصطناعي",
        "hero_p": "أدوات مساندة لفريقك الطبي، في صفحة واحدة.",
        "disclaimer": "للأغراض التعليمية فقط. ليس جهازًا طبيًا.",
        "tab1": "الأعراض", "tab2": "أشعة الصدر", "tab3": "التقارير",
        "sentence": "جملة بالعربي", "pick": "اختيار الأعراض",
        "write_symptoms": "اكتب أعراضك بالعربي",
        "predict": "توقّع المرض", "loading_ar": "جاري تحميل الموديل العربي (أول مرة بتاخد وقت)...",
        "detected": "الأعراض المكتشفة", "none_detected": "لم يتم اكتشاف أعراض في الجملة.",
        "unreliable": "الموديل العربي اكتشف {n} عرضًا، غالبًا لم يتم تحميل أوزانه صح. النتيجة غير موثوقة.",
        "pred_disease": "المرض المتوقع", "select_one": "اختر عرضًا واحدًا على الأقل.",
        "symptoms_label": "الأعراض (بأسمائها الإنجليزية)",
        "upload_xray": "ارفع أشعة صدر (PNG/JPG)", "analyze": "تحليل",
        "running": "جاري تشغيل موديلي E6 + E7...", "flagged_h": "الحالات المرصودة",
        "nothing": "لا شيء فوق الحد",
        "c_label": "الحالة", "c_score": "الدرجة", "c_thr": "الحد", "c_flag": "مرصودة",
        "auc": "متوسط AUC للموديلين على الاختبار",
        "report_h": "تحليل تقرير أشعة",
        "report_in": "الصق نص التقرير (بالإنجليزية فقط)",
        "analyze_report": "تحليل التقرير", "paste_first": "من فضلك الصق التقرير أولًا.",
        "loading_rad": "جاري تحميل RadGraph + medSpaCy (أول مرة بتاخد وقت)...",
        "no_venv": "لم يتم العثور على venv_rad. أنشئيه أولًا (راجعي خطوات التجهيز).",
        "working": "جاري التحليل...",
        "present": "الموجود", "uncertain": "غير مؤكد",
        "negated": "المنفي (غير موجود)", "neg_unc": "منفي وغير مؤكد",
        "all_findings": "كل النتائج المستخرجة",
        "browse": "تصفّح النتائج المحسوبة مسبقًا (3677 تقرير Indiana)",
        "report": "التقرير", "label": "التصنيف",
        "ill1": "اكتب إحساسك", "ill2": "ارفع أشعة الصدر", "ill3": "الصق تقرير الأشعة",
        "report_summary": "ملخص التقرير",
        "s_present": "يذكر التقرير وجود {items}.",
        "s_unc": "ويُحتمل أيضًا وجود {items} (غير مؤكد).",
        "s_unc_only": "لا يذكر التقرير نتائج مؤكدة، لكنه يشير إلى احتمال وجود {items}.",
        "s_none": "لا يذكر التقرير أي نتائج إيجابية واضحة.",
        "s_neg": "وينفي التقرير وجود {items}.",
        "s_negunc": "ويُرجَّح غياب {items} مع عدم التأكد.",
    },
}

AR_DISEASE = [  # keyword (letters only, lower case) -> Arabic name
    ("fungal", "عدوى فطرية"), ("allergy", "حساسية"), ("gerd", "ارتجاع المريء"),
    ("cholestasis", "ركود صفراوي مزمن"), ("drugreaction", "تفاعل دوائي"),
    ("peptic", "قرحة هضمية"), ("aids", "الإيدز"), ("diabetes", "السكري"),
    ("gastroenteritis", "التهاب المعدة والأمعاء"), ("asthma", "الربو القصبي"),
    ("hypertension", "ارتفاع ضغط الدم"), ("migraine", "الصداع النصفي"),
    ("cervical", "خشونة الفقرات العنقية"), ("paralysis", "شلل (نزيف دماغي)"),
    ("jaundice", "اليرقان"), ("malaria", "الملاريا"), ("chickenpox", "الجديري المائي"),
    ("dengue", "حمى الضنك"), ("typhoid", "التيفود"), ("alcoholic", "التهاب الكبد الكحولي"),
    ("hepatitisa", "التهاب الكبد A"), ("hepatitisb", "التهاب الكبد B"),
    ("hepatitisc", "التهاب الكبد C"), ("hepatitisd", "التهاب الكبد D"),
    ("hepatitise", "التهاب الكبد E"), ("tuberculosis", "السل"), ("commoncold", "نزلة برد"),
    ("pneumonia", "التهاب رئوي"), ("hemorrhoid", "البواسير"), ("hemmorhoid", "البواسير"),
    ("piles", "البواسير"), ("heartattack", "نوبة قلبية"), ("varicose", "دوالي"),
    ("hypothyroidism", "قصور الغدة الدرقية"), ("hyperthyroidism", "فرط نشاط الغدة الدرقية"),
    ("hypoglycemia", "هبوط السكر"), ("osteoarth", "خشونة المفاصل"),
    ("arthritis", "التهاب المفاصل"), ("vertigo", "دوار الوضعة"), ("acne", "حب الشباب"),
    ("urinarytract", "التهاب المسالك البولية"), ("psoriasis", "الصدفية"),
    ("impetigo", "القوباء"),
]

AR_XRAY = {
    "atelectasis": "انخماص رئوي", "cardiomegaly": "تضخم القلب", "consolidation": "تكثّف رئوي",
    "edema": "وذمة رئوية", "effusion": "انصباب جنبي", "emphysema": "انتفاخ الرئة",
    "fibrosis": "تليّف", "hernia": "فتق", "infiltration": "ارتشاح", "mass": "كتلة",
    "nodule": "عقدة", "pleuralthickening": "سماكة جنبية", "pneumonia": "التهاب رئوي",
    "pneumothorax": "استرواح صدري",
}

SAMPLE_REPORT = (
    "INDICATION: Cough and fever.\n"
    "FINDINGS: The heart is normal in size. There is a small left pleural effusion. "
    "Possible consolidation in the right lower lobe. No pneumothorax.\n"
    "IMPRESSION: Small left pleural effusion. Possible right lower lobe pneumonia."
)

RAD_AR = {  # term -> (Arabic, gender m/f)
    "pleural effusion": ("انصباب جنبي", "m"), "effusion": ("انصباب جنبي", "m"),
    "effusions": ("انصباب جنبي", "m"), "cardiomegaly": ("تضخم القلب", "m"),
    "enlarged heart": ("تضخم القلب", "m"), "pneumothorax": ("استرواح صدري", "m"),
    "pneumonia": ("التهاب رئوي", "m"), "consolidation": ("تكثّف رئوي", "m"),
    "atelectasis": ("انخماص رئوي", "m"), "edema": ("وذمة", "f"),
    "pulmonary edema": ("وذمة رئوية", "f"), "opacity": ("عتامة", "f"),
    "opacities": ("عتامات", "f"), "airspace disease": ("مرض الحيز الهوائي", "m"),
    "infiltrate": ("ارتشاح", "m"), "infiltrates": ("ارتشاحات", "f"),
    "infiltration": ("ارتشاح", "m"), "nodule": ("عقدة", "f"), "nodules": ("عقيدات", "f"),
    "mass": ("كتلة", "f"), "fibrosis": ("تليّف", "m"), "scarring": ("ندبات", "f"),
    "scar": ("ندبة", "f"), "emphysema": ("انتفاخ الرئة", "m"),
    "hyperinflation": ("فرط انتفاخ الرئتين", "m"), "hernia": ("فتق", "m"),
    "hiatal hernia": ("فتق حجابي", "m"), "pleural thickening": ("سماكة جنبية", "f"),
    "granuloma": ("ورم حبيبي", "m"), "granulomas": ("أورام حبيبية", "f"),
    "calcification": ("تكلّس", "m"), "calcifications": ("تكلّسات", "f"),
    "calcified granuloma": ("ورم حبيبي متكلّس", "m"),
    "degenerative changes": ("تغيرات تنكسية", "f"), "scoliosis": ("جنف", "m"),
    "kyphosis": ("حدب", "m"), "osteophytes": ("نابتات عظمية", "f"),
    "atherosclerosis": ("تصلب شرايين", "m"), "tortuous aorta": ("تعرّج الأبهر", "m"),
    "fracture": ("كسر", "m"), "emphysematous changes": ("تغيرات انتفاخية", "f"),
    "heart": ("القلب", "m"), "lung": ("الرئة", "f"), "lungs": ("الرئتان", "f"),
}

SIZE_AR = {"small": ("صغير", "صغيرة"), "mild": ("خفيف", "خفيفة"), "moderate": ("متوسط", "متوسطة"),
           "large": ("كبير", "كبيرة"), "trace": ("طفيف", "طفيفة"), "minimal": ("طفيف", "طفيفة"),
           "tiny": ("صغير جدًا", "صغيرة جدًا"), "severe": ("شديد", "شديدة")}

SIDE_AR = {"left": ("أيسر", "يسرى"), "right": ("أيمن", "يمنى"), "bilateral": ("ثنائي", "ثنائية")}

IGNORE_W = {"the", "a", "an", "of", "in", "at", "and", "with", "possible", "probable", "likely"}

DROP_W = set(IGNORE_W) | set(SIZE_AR) | set(SIDE_AR) | {
    "normal", "unremarkable", "clear", "stable", "intact", "unchanged", "within", "limits",
    "size", "no", "not", "acute", "chronic", "new", "old", "lower", "upper", "middle", "lobe",
    "lobes", "zone", "zones", "heart", "lung", "lungs", "chest", "cardiac", "silhouette",
    "mediastinum", "mediastinal", "pleural", "pulmonary", "hemithorax", "bony", "structures"}
