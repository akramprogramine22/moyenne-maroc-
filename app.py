from flask import Flask, render_template, request

app = Flask(__name__)

# =====================================================
# مواد الجذع المشترك العلمي
# =====================================================
matieres_tronc = [
    {"nom": "Éducation islamique", "coef": 2},
    {"nom": "Arabe", "coef": 2},
    {"nom": "Français", "coef": 3},
    {"nom": "Deuxième langue étrangère", "coef": 3},
    {"nom": "Histoire-Géographie", "coef": 2},
    {"nom": "Philosophie", "coef": 2},
    {"nom": "Mathématiques", "coef": 4},
    {"nom": "Physique-Chimie", "coef": 4},
    {"nom": "SVT", "coef": 4},
    {"nom": "Informatique", "coef": 2},
    {"nom": "Éducation physique", "coef": 2},
    {"nom": "Assiduité et comportement", "coef": 1}
]
# =====================================================
# مواد الجذع المشترك آداب وعلوم إنسانية
# =====================================================
matieres_tronc_adab = [
    {"nom": "اللغة العربية", "coef": 4},
    {"nom": "اللغة الفرنسية", "coef": 4},
    {"nom": "التاريخ والجغرافيا", "coef": 4},
    {"nom": "اللغة الأجنبية الثانية", "coef": 3},
    {"nom": "الرياضيات", "coef": 2},
    {"nom": "علوم الحياة والأرض", "coef": 2},
    {"nom": "الإعلاميات", "coef": 2},
    {"nom": "التربية الإسلامية", "coef": 2},
    {"nom": "التربية البدنية", "coef": 2},
    {"nom": "الفلسفة", "coef": 2},
    {"nom": "الثقافة الفنية", "coef": 1}
]
# =====================================================
# الأولى باك علوم تجريبية - خيار فرنسية BIOF
# =====================================================
matieres_biof = [
    {"nom": "Mathématiques", "coef": 7},
    {"nom": "Physique-Chimie", "coef": 7},
    {"nom": "SVT", "coef": 7},
    {"nom": "Français", "coef": 4},
    {"nom": "Arabe", "coef": 2},
    {"nom": "Éducation islamique", "coef": 2},
    {"nom": "Histoire-Géographie", "coef": 2},
    {"nom": "Philosophie", "coef": 2},
    {"nom": "Deuxième langue étrangère", "coef": 2},
    {"nom": "Éducation physique", "coef": 1},
    {"nom": "Assiduité et conduite", "coef": 1}
]

# =====================================================
# الأولى باك علوم رياضية - خيار فرنسية BIOF
# =====================================================
matieres_math = [
    {"nom": "Mathématiques", "coef": 9},
    {"nom": "Physique-Chimie", "coef": 7},
    {"nom": "SVT", "coef": 3},
    {"nom": "Français", "coef": 4},
    {"nom": "Arabe", "coef": 2},
    {"nom": "Éducation islamique", "coef": 2},
    {"nom": "Histoire-Géographie", "coef": 2},
    {"nom": "Philosophie", "coef": 2},
    {"nom": "Anglais", "coef": 2},
    {"nom": "Traduction", "coef": 2},
    {"nom": "Éducation physique", "coef": 1},
    {"nom": "Assiduité et conduite", "coef": 1}
]

# =====================================================
# الأولى باك علوم اقتصادية
# =====================================================
matieres_eco = [
    {"nom": "Économie générale et statistiques", "coef": 6},
    {"nom": "Comptabilité et mathématiques financières", "coef": 4},
    {"nom": "Économie et organisation administrative des entreprises", "coef": 3},
    {"nom": "Mathématiques", "coef": 4},
    {"nom": "Droit", "coef": 1},
    {"nom": "Informatique de gestion", "coef": 1},
    {"nom": "Arabe", "coef": 2},
    {"nom": "Français", "coef": 3},
    {"nom": "Deuxième langue étrangère", "coef": 2},
    {"nom": "Histoire-Géographie", "coef": 3},
    {"nom": "Philosophie", "coef": 2},
    {"nom": "Éducation islamique", "coef": 2},
    {"nom": "Éducation physique", "coef": 1},
    {"nom": "Assiduité et conduite", "coef": 1}
]

# =====================================================
# الأولى باك علوم التدبير المحاسباتي
# =====================================================
matieres_gestion = [
    {"nom": "Comptabilité et mathématiques financières", "coef": 4},
    {"nom": "Économie et organisation des entreprises", "coef": 4},
    {"nom": "Statistiques", "coef": 2},
    {"nom": "Mathématiques financières", "coef": 1},
    {"nom": "Mathématiques", "coef": 3},
    {"nom": "Droit", "coef": 1},
    {"nom": "Techniques d’expression et de communication", "coef": 3},
    {"nom": "Français", "coef": 3},
    {"nom": "Arabe", "coef": 2},
    {"nom": "Éducation islamique", "coef": 1},
    {"nom": "Histoire-Géographie", "coef": 2},
    {"nom": "Deuxième langue étrangère", "coef": 2},
    {"nom": "Travaux pratiques (informatique)", "coef": 2},
    {"nom": "Éducation physique", "coef": 4},
    {"nom": "Conduite et assiduité", "coef": 1}
]


# =====================================================
# الأولى باك آداب
# =====================================================
matieres_lettres = [
    {"nom": "Arabe", "coef": 4},
    {"nom": "Français", "coef": 4},
    {"nom": "Deuxième langue étrangère", "coef": 4},
    {"nom": "Histoire-Géographie", "coef": 4},
    {"nom": "Philosophie", "coef": 4},
    {"nom": "Éducation islamique", "coef": 2},
    {"nom": "Mathématiques", "coef": 1},
    {"nom": "SVT", "coef": 1},
    {"nom": "Éducation physique", "coef": 1},
    {"nom": "Culture artistique", "coef": 1}
]

# =====================================================
# الأولى باك علوم تجريبية - خيار العربية
# ملاحظة: المعاملات هنا أولية ويجب التأكد منها من المؤسسة
# =====================================================
matieres_se_ar = [
    {"nom": "الرياضيات", "coef": 7},
    {"nom": "الفيزياء والكيمياء", "coef": 7},
    {"nom": "علوم الحياة والأرض", "coef": 7},
    {"nom": "اللغة الفرنسية", "coef": 4},
    {"nom": "اللغة العربية", "coef": 2},
    {"nom": "اللغة الأجنبية الثانية", "coef": 2},
    {"nom": "التاريخ والجغرافيا", "coef": 2},
    {"nom": "الترجمة", "coef": 2},
    {"nom": "التربية الإسلامية", "coef": 2},
    {"nom": "الفلسفة", "coef": 2},
    {"nom": "التربية البدنية", "coef": 1},
    {"nom": "المواظبة والسلوك", "coef": 1}
]

# =====================================================
# مواد الإعدادي - الفرنسية
# =====================================================
matieres_college_fr = [
    {"nom": "Arabe", "coef": 5},
    {"nom": "Français", "coef": 5},
    {"nom": "Mathématiques", "coef": 5},
    {"nom": "Histoire-Géographie", "coef": 3},
    {"nom": "Sciences de la Vie et de la Terre", "coef": 3},
    {"nom": "Éducation Islamique", "coef": 2},
    {"nom": "Éducation Physique", "coef": 2},
    {"nom": "Éducation Plastique", "coef": 1},
    {"nom": "Informatique", "coef": 1},
    {"nom": "Éducation Familiale", "coef": 1}
]

# =====================================================
# مواد الإعدادي - العربية
# =====================================================
matieres_college_ar = [
    {"nom": "اللغة العربية", "coef": 5},
    {"nom": "اللغة الفرنسية", "coef": 5},
    {"nom": "الرياضيات", "coef": 5},
    {"nom": "الاجتماعيات", "coef": 3},
    {"nom": "علوم الحياة والأرض", "coef": 3},
    {"nom": "التربية الإسلامية", "coef": 2},
    {"nom": "التربية البدنية", "coef": 2},
    {"nom": "التربية التشكيلية", "coef": 1},
    {"nom": "الإعلاميات", "coef": 1},
    {"nom": "التربية الأسرية", "coef": 1}
]

# =====================================================
# الثانية باك - العلوم الفيزيائية بالعربية
# =====================================================
matieres_2bac_pc_ar = [
    {"nom": "التربية الإسلامية", "coef": 2},
    {"nom": "اللغة العربية", "coef": 2},
    {"nom": "اللغة الأجنبية الأولى", "coef": 4},
    {"nom": "اللغة الأجنبية الثانية", "coef": 2},
    {"nom": "الفلسفة", "coef": 2},
    {"nom": "الرياضيات", "coef": 7},
    {"nom": "الفيزياء والكيمياء", "coef": 7},
    {"nom": "علوم الحياة والأرض", "coef": 5},
    {"nom": "التربية البدنية", "coef": 4},
    {"nom": "الانضباط والسلوك", "coef": 1}
]

# =====================================================
# الثانية باك - علوم الحياة والأرض بالعربية
# =====================================================
matieres_2bac_svt_ar = [
    {"nom": "التربية الإسلامية", "coef": 2},
    {"nom": "اللغة العربية", "coef": 2},
    {"nom": "اللغة الأجنبية الأولى", "coef": 4},
    {"nom": "اللغة الأجنبية الثانية", "coef": 2},
    {"nom": "الفلسفة", "coef": 2},
    {"nom": "الرياضيات", "coef": 7},
    {"nom": "الفيزياء والكيمياء", "coef": 5},
    {"nom": "علوم الحياة والأرض", "coef": 7},
    {"nom": "التربية البدنية", "coef": 4},
    {"nom": "الانضباط والسلوك", "coef": 1}
]

# =====================================================
# الثانية باك - العلوم الرياضية أ بالعربية
# =====================================================
matieres_2bac_math_a_ar = [
    {"nom": "التربية الإسلامية", "coef": 2},
    {"nom": "اللغة العربية", "coef": 2},
    {"nom": "اللغة الأجنبية الأولى", "coef": 4},
    {"nom": "اللغة الأجنبية الثانية", "coef": 2},
    {"nom": "الفلسفة", "coef": 2},
    {"nom": "الرياضيات", "coef": 9},
    {"nom": "الفيزياء والكيمياء", "coef": 7},
    {"nom": "علوم الحياة والأرض", "coef": 3},
    {"nom": "التربية البدنية", "coef": 4},
    {"nom": "الانضباط والسلوك", "coef": 1}
]

# =====================================================
# الثانية باك - العلوم الاقتصادية بالعربية
# =====================================================
matieres_2bac_eco_ar = [
    {"nom": "التربية الإسلامية", "coef": 2},
    {"nom": "اللغة العربية", "coef": 2},
    {"nom": "اللغة الأجنبية الأولى", "coef": 3},
    {"nom": "اللغة الأجنبية الثانية", "coef": 2},
    {"nom": "الفلسفة", "coef": 2},
    {"nom": "التاريخ والجغرافيا", "coef": 3},
    {"nom": "الرياضيات", "coef": 4},
    {"nom": "الاقتصاد العام والإحصاء", "coef": 6},
    {"nom": "اقتصاد وتنظيم المقاولات", "coef": 3},
    {"nom": "المحاسبة والرياضيات المالية", "coef": 4},
    {"nom": "القانون", "coef": 4},
    {"nom": "الإعلاميات التدبيرية", "coef": 4},
    {"nom": "التربية البدنية", "coef": 4},
    {"nom": "الانضباط والسلوك", "coef": 1}
]

# =====================================================
# الثانية باك - علوم التدبير المحاسباتي بالعربية
# =====================================================
matieres_2bac_gestion_ar = [
    {"nom": "التربية الإسلامية", "coef": 2},
    {"nom": "اللغة العربية", "coef": 2},
    {"nom": "اللغة الأجنبية الأولى", "coef": 3},
    {"nom": "اللغة الأجنبية الثانية", "coef": 2},
    {"nom": "الفلسفة", "coef": 2},
    {"nom": "التاريخ والجغرافيا", "coef": 2},
    {"nom": "الرياضيات", "coef": 4},
    {"nom": "الاقتصاد العام والإحصاء", "coef": 3},
    {"nom": "اقتصاد وتنظيم المقاولات", "coef": 6},
    {"nom": "المحاسبة والرياضيات المالية", "coef": 6},
    {"nom": "القانون", "coef": 4},
    {"nom": "الإعلاميات التدبيرية", "coef": 4},
    {"nom": "التربية البدنية", "coef": 4},
    {"nom": "الانضباط والسلوك", "coef": 1}
]

# =====================================================
# الثانية باك - الآداب بالعربية
# =====================================================
matieres_2bac_lettres_ar = [
    {"nom": "التربية الإسلامية", "coef": 2},
    {"nom": "اللغة العربية وآدابها", "coef": 4},
    {"nom": "اللغة الأجنبية الأولى", "coef": 4},
    {"nom": "اللغة الأجنبية الثانية", "coef": 4},
    {"nom": "الفلسفة", "coef": 3},
    {"nom": "التاريخ والجغرافيا", "coef": 3},
    {"nom": "الرياضيات", "coef": 1},
    {"nom": "التربية البدنية", "coef": 4},
    {"nom": "الانضباط والسلوك", "coef": 1}
]

# =====================================================
# الثانية باك - العلوم الإنسانية بالعربية
# =====================================================
matieres_2bac_humaines_ar = [
    {"nom": "التربية الإسلامية", "coef": 2},
    {"nom": "اللغة العربية والأدب", "coef": 3},
    {"nom": "اللغة الأجنبية الأولى", "coef": 4},
    {"nom": "اللغة الأجنبية الثانية", "coef": 3},
    {"nom": "الفلسفة", "coef": 4},
    {"nom": "التاريخ والجغرافيا", "coef": 4},
    {"nom": "الرياضيات", "coef": 1},
    {"nom": "التربية البدنية", "coef": 4},
    {"nom": "الانضباط والسلوك", "coef": 1}
]

# =====================================================
# 2ème Bac - Sciences physiques
# =====================================================
matieres_2bac_pc_fr = [
    {"nom": "Mathématiques", "coef": 7},
    {"nom": "Physique-Chimie", "coef": 7},
    {"nom": "Sciences de la Vie et de la Terre", "coef": 5},
    {"nom": "Philosophie", "coef": 2},
    {"nom": "Anglais", "coef": 2},
    {"nom": "Arabe", "coef": 2},
    {"nom": "Français", "coef": 4},
    {"nom": "Éducation Islamique", "coef": 2},
    {"nom": "Traduction", "coef": 4},
    {"nom": "Éducation Physique", "coef": 4},
    {"nom": "Assiduité et conduite", "coef": 1}
]

# =====================================================
# 2ème Bac - Sciences de la vie et de la terre
# =====================================================
matieres_2bac_svt_fr = [
    {"nom": "Mathématiques", "coef": 7},
    {"nom": "Physique-Chimie", "coef": 5},
    {"nom": "Sciences de la Vie et de la Terre", "coef": 7},
    {"nom": "Philosophie", "coef": 2},
    {"nom": "Anglais", "coef": 2},
    {"nom": "Arabe", "coef": 2},
    {"nom": "Français", "coef": 4},
    {"nom": "Éducation Islamique", "coef": 2},
    {"nom": "Traduction", "coef": 4},
    {"nom": "Éducation Physique", "coef": 4},
    {"nom": "Assiduité et conduite", "coef": 1}
]

# =====================================================
# 2ème Bac - Sciences mathématiques A
# =====================================================
matieres_2bac_math_a_fr = [
    {"nom": "Mathématiques", "coef": 9},
    {"nom": "Physique-Chimie", "coef": 7},
    {"nom": "Sciences de la Vie et de la Terre", "coef": 3},
    {"nom": "Philosophie", "coef": 2},
    {"nom": "Anglais", "coef": 2},
    {"nom": "Arabe", "coef": 2},
    {"nom": "Français", "coef": 4},
    {"nom": "Éducation Islamique", "coef": 2},
    {"nom": "Traduction", "coef": 4},
    {"nom": "Éducation Physique", "coef": 4},
    {"nom": "Assiduité et conduite", "coef": 1}
]

# =====================================================
# 2ème Bac - Sciences mathématiques B
# =====================================================
matieres_2bac_math_b_fr = [
    {"nom": "Mathématiques", "coef": 9},
    {"nom": "Physique-Chimie", "coef": 7},
    {"nom": "Sciences de l'ingénieur", "coef": 3},
    {"nom": "Philosophie", "coef": 2},
    {"nom": "Anglais", "coef": 2},
    {"nom": "Arabe", "coef": 2},
    {"nom": "Français", "coef": 4},
    {"nom": "Éducation Islamique", "coef": 2},
    {"nom": "Traduction", "coef": 4},
    {"nom": "Éducation Physique", "coef": 4},
    {"nom": "Assiduité et conduite", "coef": 1}
]

# =====================================================
# 2ème Bac - Sciences économiques
# =====================================================
matieres_2bac_eco_fr = [
    {"nom": "Économie générale et statistiques", "coef": 6},
    {"nom": "Mathématiques", "coef": 4},
    {"nom": "Comptabilité et mathématiques financières", "coef": 4},
    {"nom": "Économie et organisation administrative des entreprises", "coef": 3},
    {"nom": "Philosophie", "coef": 2},
    {"nom": "Anglais", "coef": 2},
    {"nom": "Arabe", "coef": 2},
    {"nom": "Français", "coef": 3},
    {"nom": "Éducation Islamique", "coef": 2},
    {"nom": "Histoire-Géographie", "coef": 3},
    {"nom": "Droit", "coef": 4},
    {"nom": "Informatique de gestion", "coef": 4},
    {"nom": "Éducation Physique", "coef": 4},
    {"nom": "Assiduité et conduite", "coef": 1}
]

# =====================================================
# 2ème Bac - Sciences de gestion comptable
# =====================================================
matieres_2bac_gestion_fr = [
    {"nom": "Comptabilité et mathématiques financières", "coef": 6},
    {"nom": "Économie et organisation administrative des entreprises", "coef": 6},
    {"nom": "Mathématiques", "coef": 4},
    {"nom": "Économie générale et statistiques", "coef": 3},
    {"nom": "Philosophie", "coef": 2},
    {"nom": "Anglais", "coef": 2},
    {"nom": "Arabe", "coef": 2},
    {"nom": "Français", "coef": 3},
    {"nom": "Éducation Islamique", "coef": 2},
    {"nom": "Histoire-Géographie", "coef": 2},
    {"nom": "Droit", "coef": 4},
    {"nom": "Informatique de gestion", "coef": 4},
    {"nom": "Éducation Physique", "coef": 4},
    {"nom": "Assiduité et conduite", "coef": 1}
]

# =====================================================
# 2ème Bac - Sciences et technologies électriques
# =====================================================
matieres_2bac_ste_fr = [
    {"nom": "Sciences de l'ingénieur", "coef": 8},
    {"nom": "Mathématiques", "coef": 7},
    {"nom": "Physique-Chimie", "coef": 5},
    {"nom": "Philosophie", "coef": 2},
    {"nom": "Anglais", "coef": 2},
    {"nom": "Arabe", "coef": 2},
    {"nom": "Français", "coef": 4},
    {"nom": "Éducation Islamique", "coef": 2},
    {"nom": "Éducation Physique", "coef": 4},
    {"nom": "Assiduité et conduite", "coef": 1}
]

# =====================================================
# 2ème Bac - Sciences et technologies mécaniques
# =====================================================
matieres_2bac_stm_fr = [
    {"nom": "Sciences de l'ingénieur", "coef": 8},
    {"nom": "Mathématiques", "coef": 7},
    {"nom": "Physique-Chimie", "coef": 5},
    {"nom": "Philosophie", "coef": 2},
    {"nom": "Anglais", "coef": 2},
    {"nom": "Arabe", "coef": 2},
    {"nom": "Français", "coef": 4},
    {"nom": "Éducation Islamique", "coef": 2},
    {"nom": "Éducation Physique", "coef": 4},
    {"nom": "Assiduité et conduite", "coef": 1}
]

# =====================================================
# 2ème Bac - Lettres
# =====================================================
matieres_2bac_lettres_fr = [
    {"nom": "Arabe", "coef": 4},
    {"nom": "Anglais", "coef": 4},
    {"nom": "Histoire-Géographie", "coef": 3},
    {"nom": "Philosophie", "coef": 3},
    {"nom": "Français", "coef": 4},
    {"nom": "Éducation Islamique", "coef": 2},
    {"nom": "Mathématiques", "coef": 1},
    {"nom": "Éducation Physique", "coef": 4},
    {"nom": "Assiduité et conduite", "coef": 1}
]

# =====================================================
# 2ème Bac - Sciences humaines
# =====================================================
matieres_2bac_humaines_fr = [
    {"nom": "Histoire-Géographie", "coef": 4},
    {"nom": "Philosophie", "coef": 4},
    {"nom": "Arabe", "coef": 3},
    {"nom": "Anglais", "coef": 3},
    {"nom": "Français", "coef": 4},
    {"nom": "Éducation Islamique", "coef": 2},
    {"nom": "Mathématiques", "coef": 1},
    {"nom": "Éducation Physique", "coef": 4},
    {"nom": "Assiduité et conduite", "coef": 1}
]


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/matieres", methods=["POST"])
def matieres():
    niveau = request.form.get("niveau", "")
    filiere = request.form.get("filiere", "")
    option_langue = (
        request.form.get("option_langue")
        or request.form.get("option")
        or request.form.get("langue")
        or ""
    )

    liste_matieres = []
    message = ""

    # =====================================================
    # الجذع المشترك
    # =====================================================
    if niveau == "Tronc Commun":
        if filiere == "Sciences":
            liste_matieres = matieres_tronc
        elif filiere == "Lettres":
            liste_matieres = matieres_tronc_adab
        else:
            message = "المرجو اختيار الشعبة."

    # الأولى باك
    elif niveau == "1ère Bac":
        if filiere == "Sciences expérimentales":
            liste_matieres = matieres_biof
        elif filiere == "Sciences mathématiques":
            liste_matieres = matieres_math
        elif filiere == "Sciences économiques":
            liste_matieres = matieres_eco
        elif filiere == "Sciences de gestion comptable":
            liste_matieres = matieres_gestion
        elif filiere == "Lettres" or filiere == "Sciences humaines":
            liste_matieres = matieres_lettres
        elif filiere == "Sciences expérimentales (Arabe)":
            liste_matieres = matieres_se_ar
        else:
            message = "لم تتم إضافة مواد هذه الشعبة بعد."

    # باقي المستويات والشعب لم تكتمل لوائحها بعد
    
    # =====================================================
    # الثانية باك
    # =====================================================
    elif niveau == "2ème Bac":
        if option_langue == "Arabe":
            if filiere == "العلوم الفيزيائية":
                liste_matieres = matieres_2bac_pc_ar

            elif filiere == "علوم الحياة والأرض":
                liste_matieres = matieres_2bac_svt_ar

            elif filiere == "العلوم الرياضية أ":
                liste_matieres = matieres_2bac_math_a_ar

            elif filiere == "العلوم الاقتصادية":
                liste_matieres = matieres_2bac_eco_ar

            elif filiere == "علوم التدبير المحاسباتي":
                liste_matieres = matieres_2bac_gestion_ar

            elif filiere == "الآداب":
                liste_matieres = matieres_2bac_lettres_ar

            elif filiere == "العلوم الإنسانية":
                liste_matieres = matieres_2bac_humaines_ar

            else:
                message = "المرجو اختيار الشعبة الصحيحة."

        elif option_langue == "Français":
            if filiere == "Sciences physiques":
                liste_matieres = matieres_2bac_pc_fr

            elif filiere == "Sciences de la vie et de la terre":
                liste_matieres = matieres_2bac_svt_fr

            elif filiere == "Sciences mathématiques A":
                liste_matieres = matieres_2bac_math_a_fr

            elif filiere == "Sciences mathématiques B":
                liste_matieres = matieres_2bac_math_b_fr

            elif filiere == "Sciences économiques":
                liste_matieres = matieres_2bac_eco_fr

            elif filiere == "Sciences de gestion comptable":
                liste_matieres = matieres_2bac_gestion_fr

            elif filiere == "Sciences et technologies électriques":
                liste_matieres = matieres_2bac_ste_fr

            elif filiere == "Sciences et technologies mécaniques":
                liste_matieres = matieres_2bac_stm_fr

            elif filiere == "Lettres":
                liste_matieres = matieres_2bac_lettres_fr

            elif filiere == "Sciences humaines":
                liste_matieres = matieres_2bac_humaines_fr

            else:
                message = "لم تتم إضافة مواد هذه الشعبة بعد."

        else:
            message = "المرجو اختيار اللغة."


    # =====================================================
    # الإعدادي - Collège
    # =====================================================
    elif niveau == "Collège":
        if option_langue == "Français":
            liste_matieres = matieres_college_fr
        elif option_langue == "Arabe":
            liste_matieres = matieres_college_ar
        else:
            message = "المرجو اختيار اللغة."

    else:
        message = "المرجو اختيار المستوى والشعبة."

    return render_template(
        "matieres.html",
        niveau=niveau,
        filiere=filiere,
        matieres=liste_matieres,
        message=message
    )


if __name__ == "__main__":
    app.run(debug=True)
