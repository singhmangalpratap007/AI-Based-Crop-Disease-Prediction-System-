"""
disease_info.py
---------------
Knowledge base for all 38 PlantVillage disease classes.
Keys must exactly match the strings in disease_classes.json (PlantVillage tfds labels).
"""

DISEASE_INFO: dict[str, dict] = {
    # ── APPLE ─────────────────────────────────────────────────────────────────
    "Apple___Apple_scab": {
        "display_name": "Apple Scab",
        "description": "Apple scab is a fungal disease caused by Venturia inaequalis. It produces olive-green to brown velvety lesions on leaves, fruit, and young shoots, causing premature leaf drop and fruit distortion.",
        "causes": [
            "Fungal pathogen Venturia inaequalis overwinters in fallen leaves",
            "Wet, cool spring weather (10–24 °C) promotes spore release",
            "Dense, poorly-ventilated canopy traps moisture",
        ],
        "treatment": [
            "Apply fungicides (captan, mancozeb, or myclobutanil) at bud-break and continue on a 7–10 day schedule",
            "Remove and destroy infected leaves and fruit immediately",
            "Prune to improve air circulation through the canopy",
        ],
        "prevention": [
            "Plant scab-resistant apple varieties (e.g., Liberty, Pristine)",
            "Rake and destroy fallen leaves in autumn to eliminate overwintering spores",
            "Apply a protective copper-based spray before bud-break each spring",
        ],
        "severity": "medium",
    },
    "Apple___Black_rot": {
        "display_name": "Apple Black Rot",
        "description": "Black rot, caused by Botryosphaeria obtusa, forms brown leaf spots with purple borders, cankers on branches, and rots fruit from the calyx end, eventually turning it black and mummified.",
        "causes": [
            "Fungus Botryosphaeria obtusa infects through wounds and natural openings",
            "Warm, wet conditions (21–30 °C) accelerate spore dispersal",
            "Stressed trees (drought, nutrient deficiency) are more susceptible",
        ],
        "treatment": [
            "Prune out all dead or cankered wood; disinfect tools between cuts",
            "Apply thiophanate-methyl or captan fungicide during the growing season",
            "Remove and discard mummified fruit from the tree and ground",
        ],
        "prevention": [
            "Maintain tree vigor with balanced fertilization and irrigation",
            "Avoid mechanical injuries that serve as entry points",
            "Apply dormant lime-sulfur spray before bud-break",
        ],
        "severity": "high",
    },
    "Apple___Cedar_apple_rust": {
        "display_name": "Cedar Apple Rust",
        "description": "Caused by the fungus Gymnosporangium juniperi-virginianae, this disease requires two host plants (cedar/juniper and apple). It causes bright orange-yellow spots on apple leaves and fruit.",
        "causes": [
            "Fungal pathogen Gymnosporangium juniperi-virginianae with alternating hosts",
            "Spores released from cedar galls during wet spring weather",
            "Proximity to infected Eastern red cedar or juniper trees",
        ],
        "treatment": [
            "Apply myclobutanil or mancozeb fungicide from pink bud stage through petal fall",
            "Remove nearby cedar or juniper trees hosting the fungus if feasible",
            "Prune heavily infected apple branches",
        ],
        "prevention": [
            "Plant rust-resistant apple varieties",
            "Avoid planting apple trees near Eastern red cedars or junipers",
            "Apply preventive fungicide sprays in early spring",
        ],
        "severity": "medium",
    },
    "Apple___healthy": {
        "display_name": "Healthy",
        "description": "The apple plant shows no signs of disease. Leaves are green, firm, and free from lesions, discoloration, or abnormal growth.",
        "causes": [],
        "treatment": ["No treatment needed. Continue regular monitoring."],
        "prevention": [
            "Maintain regular inspection schedule every 7–10 days",
            "Ensure balanced fertilization and adequate irrigation",
            "Practice good orchard sanitation by removing fallen leaves and fruit",
        ],
        "severity": "none",
    },

    # ── BLUEBERRY ─────────────────────────────────────────────────────────────
    "Blueberry___healthy": {
        "display_name": "Healthy",
        "description": "The blueberry plant appears healthy with no visible disease symptoms.",
        "causes": [],
        "treatment": ["No treatment needed."],
        "prevention": [
            "Maintain soil pH between 4.5–5.5 for optimal health",
            "Apply mulch to retain moisture and suppress weeds",
            "Inspect regularly for early signs of disease or pests",
        ],
        "severity": "none",
    },

    # ── CHERRY ────────────────────────────────────────────────────────────────
    "Cherry_(including_sour)___Powdery_mildew": {
        "display_name": "Cherry Powdery Mildew",
        "description": "Powdery mildew on cherry, caused by Podosphaera clandestina, appears as white powdery patches on young leaves, shoots, and fruit. Severely affected leaves curl upward and may drop early.",
        "causes": [
            "Fungus Podosphaera clandestina thrives in warm, dry weather with high humidity at night",
            "Dense planting reduces air circulation",
            "Excessive nitrogen promotes the succulent growth the fungus prefers",
        ],
        "treatment": [
            "Apply sulfur-based or potassium bicarbonate fungicide at first sign of infection",
            "Use systemic fungicides (myclobutanil, trifloxystrobin) for severe infections",
            "Remove and destroy infected shoots and leaves",
        ],
        "prevention": [
            "Choose mildew-resistant cherry varieties",
            "Prune to open canopy and improve airflow",
            "Avoid excess nitrogen fertilization",
        ],
        "severity": "medium",
    },
    "Cherry_(including_sour)___healthy": {
        "display_name": "Healthy",
        "description": "The cherry plant is in good health with no disease symptoms observed.",
        "causes": [],
        "treatment": ["No treatment needed."],
        "prevention": [
            "Monitor regularly during wet spring weather",
            "Maintain good sanitation — remove fallen leaves and fruit",
            "Ensure adequate spacing for air circulation",
        ],
        "severity": "none",
    },

    # ── CORN / MAIZE ──────────────────────────────────────────────────────────
    "Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot": {
        "display_name": "Gray Leaf Spot (Cercospora)",
        "description": "Gray leaf spot, caused by Cercospora zeae-maydis, produces rectangular, tan to gray lesions on corn leaves that run parallel to leaf veins. Heavy infection causes significant yield loss.",
        "causes": [
            "Fungus Cercospora zeae-maydis survives in infected crop residue",
            "Warm temperatures (25–30 °C) with prolonged high humidity favor spread",
            "Minimum-tillage systems leave infected residue on surface",
        ],
        "treatment": [
            "Apply foliar fungicides (strobilurin + triazole mixture) at early tassel stage",
            "Use azoxystrobin + propiconazole for best results",
            "Reduce plant population to improve air movement",
        ],
        "prevention": [
            "Plant resistant hybrid varieties",
            "Rotate with non-host crops (soybean, wheat) for at least one season",
            "Till infected crop residue into soil to accelerate decomposition",
        ],
        "severity": "high",
    },
    "Corn_(maize)___Common_rust_": {
        "display_name": "Common Rust",
        "description": "Common rust of corn, caused by Puccinia sorghi, forms circular to elongate, brick-red to brown pustules on both leaf surfaces. Heavy infection reduces photosynthesis and grain fill.",
        "causes": [
            "Fungal pathogen Puccinia sorghi spreads via wind-borne urediniospores",
            "Cool temperatures (16–23 °C) with high humidity promote infection",
            "Susceptible hybrid varieties",
        ],
        "treatment": [
            "Apply triazole fungicides (propiconazole, tebuconazole) when rust is first detected",
            "Spray before silking for maximum protection of yield-critical period",
            "Repeat application if disease pressure remains high",
        ],
        "prevention": [
            "Grow rust-resistant hybrids (most commercial hybrids have adequate resistance)",
            "Plant early to avoid peak rust pressure in mid-season",
            "Scout fields regularly especially after storms that carry spores",
        ],
        "severity": "medium",
    },
    "Corn_(maize)___Northern_Leaf_Blight": {
        "display_name": "Northern Leaf Blight",
        "description": "Northern leaf blight (NLB), caused by Exserohilum turcicum, produces long cigar-shaped gray-green to tan lesions on corn leaves. Lesions can coalesce, destroying large portions of the leaf.",
        "causes": [
            "Fungus Exserohilum turcicum overwinters on infected corn debris",
            "Moderate temperatures (18–27 °C) with leaf wetness for 6+ hours",
            "Susceptible hybrids and continuous corn",
        ],
        "treatment": [
            "Apply foliar fungicides containing azoxystrobin, pyraclostrobin, or propiconazole",
            "Time applications at the first signs of disease, before tassel",
            "Improve field drainage to reduce leaf wetness periods",
        ],
        "prevention": [
            "Use NLB-resistant hybrid varieties (Ht genes)",
            "Rotate crops to reduce pathogen inoculum in soil",
            "Deep-plow infected residue after harvest",
        ],
        "severity": "high",
    },
    "Corn_(maize)___healthy": {
        "display_name": "Healthy",
        "description": "The corn plant is healthy and shows no signs of fungal or bacterial infection.",
        "causes": [],
        "treatment": ["No treatment required."],
        "prevention": [
            "Scout fields weekly from V6 to tasseling",
            "Maintain balanced NPK fertilization",
            "Practice crop rotation to minimize disease carryover",
        ],
        "severity": "none",
    },

    # ── GRAPE ─────────────────────────────────────────────────────────────────
    "Grape___Black_rot": {
        "display_name": "Grape Black Rot",
        "description": "Grape black rot, caused by Guignardia bidwellii, infects all green parts of the vine. Fruit begins as brown spots, then turns black and hard (mummifies), making grapes inedible.",
        "causes": [
            "Fungus Guignardia bidwellii overwinters in mummified berries and infected canes",
            "Wet weather (>10 hours leaf wetness) at temperatures of 15–32 °C",
            "Infection is most destructive 2–6 weeks after bloom",
        ],
        "treatment": [
            "Apply mancozeb, captan, or myclobutanil at 7–10 day intervals from budbreak",
            "Remove all mummified berries from the vine and vineyard floor",
            "Cut out infected canes and shoots during pruning",
        ],
        "prevention": [
            "Ensure good air circulation with proper training and pruning",
            "Remove and destroy all infected material before bud-break",
            "Plant in well-drained, sunny locations",
        ],
        "severity": "high",
    },
    "Grape___Esca_(Black_Measles)": {
        "display_name": "Esca (Black Measles)",
        "description": "Esca is a wood disease complex caused by multiple fungal pathogens including Phaeomoniella chlamydospora. It causes interveinal leaf chlorosis and necrosis ('tiger-stripe'), berry spotting, and vine decline.",
        "causes": [
            "Complex of wood-rotting fungi entering through pruning wounds",
            "Old vines (>7 years) and hot, dry summers increase severity",
            "No effective cure once inside the wood",
        ],
        "treatment": [
            "Remove and burn severely affected vines to prevent spread",
            "Cut out affected cordons back to healthy wood",
            "Paint large pruning wounds with wound sealant or Trichoderma-based biocontrol",
        ],
        "prevention": [
            "Prune only during dry weather to reduce wound infection",
            "Apply Trichoderma harzianum or copper-based wound protectants immediately after pruning",
            "Delay pruning until late winter to reduce infection window",
        ],
        "severity": "high",
    },
    "Grape___Leaf_blight_(Isariopsis_Leaf_Spot)": {
        "display_name": "Grape Leaf Blight (Isariopsis Leaf Spot)",
        "description": "Isariopsis leaf spot, caused by Pseudocercospora vitis, produces irregular dark brown spots with a yellow halo on upper leaf surfaces. Heavily infected leaves drop prematurely, weakening the vine.",
        "causes": [
            "Fungus Pseudocercospora vitis spreads via conidia in warm, humid weather",
            "Leaf wetness periods exceeding 4 hours at 20–30 °C",
            "Poor canopy management leading to high humidity within foliage",
        ],
        "treatment": [
            "Apply copper oxychloride or mancozeb-based fungicides",
            "Spray both leaf surfaces for adequate coverage",
            "Repeat every 10–14 days during wet periods",
        ],
        "prevention": [
            "Thin canopy to improve light penetration and airflow",
            "Avoid overhead irrigation; use drip irrigation instead",
            "Remove fallen leaves to reduce inoculum",
        ],
        "severity": "medium",
    },
    "Grape___healthy": {
        "display_name": "Healthy",
        "description": "The grapevine leaf shows no signs of fungal, bacterial, or viral disease.",
        "causes": [],
        "treatment": ["No treatment needed."],
        "prevention": [
            "Train vines to allow maximum sunlight and air circulation",
            "Scout weekly during growing season",
            "Keep the vineyard floor clear of plant debris",
        ],
        "severity": "none",
    },

    # ── ORANGE ────────────────────────────────────────────────────────────────
    "Orange___Haunglongbing_(Citrus_greening)": {
        "display_name": "Citrus Greening (Huanglongbing)",
        "description": "HLB is the world's most destructive citrus disease, caused by the bacterium Candidatus Liberibacter asiaticus, spread by the Asian citrus psyllid. It causes mottled, asymmetric yellowing, misshapen bitter fruit, and eventually kills the tree.",
        "causes": [
            "Bacterial pathogen Candidatus Liberibacter asiaticus transmitted by Asian citrus psyllid (Diaphorina citri)",
            "There is no known cure once a tree is infected",
            "Disease spreads rapidly through psyllid populations and infected plant material",
        ],
        "treatment": [
            "Remove and destroy infected trees immediately to prevent spread",
            "Control Asian citrus psyllid with systemic insecticides (imidacloprid)",
            "Foliar nutrition programs (zinc, manganese, boron) may extend productive life of mildly infected trees",
        ],
        "prevention": [
            "Use only certified disease-free planting material",
            "Apply systemic insecticides to control psyllid vector populations",
            "Install physical barriers (fine mesh netting) in nurseries",
        ],
        "severity": "high",
    },

    # ── PEACH ─────────────────────────────────────────────────────────────────
    "Peach___Bacterial_spot": {
        "display_name": "Peach Bacterial Spot",
        "description": "Bacterial spot, caused by Xanthomonas arboricola pv. pruni, causes water-soaked spots on leaves that turn purple-brown with yellow halos. Fruit develops sunken dark spots that crack and become entry points for secondary rots.",
        "causes": [
            "Bacterium Xanthomonas arboricola pv. pruni overwinters in infected bark",
            "Warm, rainy weather (24–28 °C) with wind-driven rain spreads bacteria",
            "Young, actively growing tissue is most susceptible",
        ],
        "treatment": [
            "Apply copper-based bactericides (copper hydroxide) at petal fall and repeat every 7–10 days",
            "Oxytetracycline sprays can reduce bacterial populations",
            "Prune out heavily infected shoots during dry weather",
        ],
        "prevention": [
            "Plant resistant peach varieties",
            "Establish windbreaks to reduce rain-splash and wind injury",
            "Avoid overhead irrigation; use drip systems",
        ],
        "severity": "medium",
    },
    "Peach___healthy": {
        "display_name": "Healthy",
        "description": "The peach leaf is healthy with no visible disease symptoms.",
        "causes": [],
        "treatment": ["No treatment required."],
        "prevention": [
            "Apply dormant oil spray before bud-break to control overwintering pests",
            "Maintain adequate spacing for air circulation",
            "Conduct regular scouting during flowering and fruit development",
        ],
        "severity": "none",
    },

    # ── PEPPER ────────────────────────────────────────────────────────────────
    "Pepper,_bell___Bacterial_spot": {
        "display_name": "Bell Pepper Bacterial Spot",
        "description": "Bacterial spot on pepper, caused by Xanthomonas campestris pv. vesicatoria, produces small, water-soaked leaf spots that turn dark brown with yellow halos, and raised scabby spots on fruit.",
        "causes": [
            "Bacterium spread through infected seeds, transplants, and rain-splash",
            "Warm, humid conditions (24–30 °C) accelerate disease development",
            "Overhead irrigation promotes rapid spread",
        ],
        "treatment": [
            "Apply copper hydroxide + mancozeb tank mix every 5–7 days",
            "Remove infected plants or heavily infected leaves immediately",
            "Avoid working in the field when plants are wet",
        ],
        "prevention": [
            "Use certified disease-free, treated seeds",
            "Rotate with non-solanaceous crops for 2–3 years",
            "Switch to drip irrigation to keep foliage dry",
        ],
        "severity": "medium",
    },
    "Pepper,_bell___healthy": {
        "display_name": "Healthy",
        "description": "The bell pepper plant is healthy with no signs of bacterial or fungal infection.",
        "causes": [],
        "treatment": ["No treatment needed."],
        "prevention": [
            "Maintain soil pH between 6.0–6.8",
            "Avoid excessive nitrogen that produces soft, disease-prone tissue",
            "Scout twice weekly during humid weather",
        ],
        "severity": "none",
    },

    # ── POTATO ────────────────────────────────────────────────────────────────
    "Potato___Early_blight": {
        "display_name": "Potato Early Blight",
        "description": "Early blight, caused by Alternaria solani, produces dark brown concentric ring lesions ('target board' pattern) primarily on older leaves. It reduces photosynthetic area and can cause significant defoliation.",
        "causes": [
            "Fungus Alternaria solani survives in infected crop debris and soil",
            "Warm (24–29 °C), wet weather with alternating wet/dry cycles",
            "Nutrient-stressed or senescent plants are most vulnerable",
        ],
        "treatment": [
            "Apply chlorothalonil, mancozeb, or azoxystrobin fungicide every 7–10 days",
            "Begin spraying when first symptoms appear or preventively after heavy rain",
            "Ensure complete leaf coverage including lower surfaces",
        ],
        "prevention": [
            "Use certified, disease-free seed tubers",
            "Maintain adequate potassium and nitrogen fertility",
            "Rotate potatoes with non-solanaceous crops for 2–3 years",
        ],
        "severity": "medium",
    },
    "Potato___Late_blight": {
        "display_name": "Potato Late Blight",
        "description": "Late blight, caused by Phytophthora infestans, is the most destructive potato disease worldwide (responsible for the Irish Famine). It causes water-soaked, pale green to brown lesions on leaves and tuber rot in storage.",
        "causes": [
            "Oomycete pathogen Phytophthora infestans spreads through sporangia in rain-splash and wind",
            "Cool, moist conditions (10–21 °C) with prolonged leaf wetness are ideal for rapid spread",
            "Infected seed tubers are primary inoculum source",
        ],
        "treatment": [
            "Apply systemic fungicides (metalaxyl + mancozeb, cymoxanil + mancozeb) at first sign",
            "Switch fungicide classes to prevent resistance development",
            "Destroy severely infected plants and tubers immediately",
        ],
        "prevention": [
            "Plant certified, blight-free seed tubers",
            "Use late-blight resistant varieties (e.g., Sarpo Mira)",
            "Apply preventive copper-based or chlorothalonil sprays during cool, wet periods",
        ],
        "severity": "high",
    },
    "Potato___healthy": {
        "display_name": "Healthy",
        "description": "The potato plant is healthy with no visible disease symptoms on leaves or stems.",
        "causes": [],
        "treatment": ["No treatment required."],
        "prevention": [
            "Scout fields every 3–5 days during cool, wet weather",
            "Ensure good drainage to prevent waterlogging",
            "Hill properly to protect developing tubers",
        ],
        "severity": "none",
    },

    # ── RASPBERRY ─────────────────────────────────────────────────────────────
    "Raspberry___healthy": {
        "display_name": "Healthy",
        "description": "The raspberry plant is in good health with no signs of disease.",
        "causes": [],
        "treatment": ["No treatment needed."],
        "prevention": [
            "Remove old fruiting canes after harvest to prevent disease build-up",
            "Maintain good air circulation through proper training on wires",
            "Apply balanced fertilizer in spring",
        ],
        "severity": "none",
    },

    # ── SOYBEAN ───────────────────────────────────────────────────────────────
    "Soybean___healthy": {
        "display_name": "Healthy",
        "description": "The soybean plant shows no signs of disease or stress.",
        "causes": [],
        "treatment": ["No treatment needed."],
        "prevention": [
            "Rotate with non-leguminous crops to reduce soil-borne pathogens",
            "Scout regularly from V3 stage onward",
            "Maintain proper plant population for canopy closure",
        ],
        "severity": "none",
    },

    # ── SQUASH ────────────────────────────────────────────────────────────────
    "Squash___Powdery_mildew": {
        "display_name": "Squash Powdery Mildew",
        "description": "Powdery mildew on squash, caused by Podosphaera xanthii, forms white powdery colonies on leaf surfaces, petioles, and stems. Infected leaves turn yellow and die, reducing fruit size and quality.",
        "causes": [
            "Fungus Podosphaera xanthii thrives in warm, dry days and cool, humid nights",
            "Unlike most fungi, does not require free water — spreads in dry conditions",
            "Dense plantings and shaded conditions promote development",
        ],
        "treatment": [
            "Apply potassium bicarbonate, neem oil, or sulfur-based fungicide at first sign",
            "Use systemic fungicides (myclobutanil, trifloxystrobin) for severe infections",
            "Remove heavily infected leaves to reduce spore load",
        ],
        "prevention": [
            "Plant resistant squash varieties",
            "Space plants widely for maximum air circulation",
            "Avoid excess nitrogen fertilization",
        ],
        "severity": "medium",
    },

    # ── STRAWBERRY ────────────────────────────────────────────────────────────
    "Strawberry___Leaf_scorch": {
        "display_name": "Strawberry Leaf Scorch",
        "description": "Leaf scorch of strawberry, caused by Diplocarpon earlianum, produces small, irregular dark purple spots that expand and coalesce, giving leaves a scorched appearance. Severe infection causes defoliation.",
        "causes": [
            "Fungus Diplocarpon earlianum survives in infected leaves and plant debris",
            "Warm, rainy conditions (20–30 °C) with prolonged leaf wetness",
            "Overcrowded plantings with poor air circulation",
        ],
        "treatment": [
            "Apply captan or myclobutanil fungicide every 7–14 days during wet seasons",
            "Remove and destroy infected leaves from the field",
            "Renovate old beds showing heavy infection",
        ],
        "prevention": [
            "Plant certified, disease-free runners",
            "Use drip irrigation to keep foliage dry",
            "Renovate strawberry beds every 2–3 years",
        ],
        "severity": "medium",
    },
    "Strawberry___healthy": {
        "display_name": "Healthy",
        "description": "The strawberry plant is in good health with no signs of disease.",
        "causes": [],
        "treatment": ["No treatment needed."],
        "prevention": [
            "Remove old or dead leaves regularly",
            "Ensure beds have good drainage",
            "Mulch to prevent soil-splash onto foliage",
        ],
        "severity": "none",
    },

    # ── TOMATO ────────────────────────────────────────────────────────────────
    "Tomato___Bacterial_spot": {
        "display_name": "Tomato Bacterial Spot",
        "description": "Bacterial spot on tomato, caused by Xanthomonas vesicatoria, produces small, water-soaked dark spots on leaves, stems, and fruit. Infected fruit has raised, scabby spots that reduce marketability.",
        "causes": [
            "Bacterium spread through contaminated seeds and transplants",
            "Rain-splash and wind during warm, wet weather (24–30 °C) spreads the disease",
            "Overhead irrigation promotes rapid spread through the canopy",
        ],
        "treatment": [
            "Apply copper hydroxide + mancozeb mixture every 5–7 days",
            "Begin treatment at first sign; disease spreads rapidly in warm, wet weather",
            "Remove heavily infected plant parts and bury or burn them",
        ],
        "prevention": [
            "Use certified disease-free seeds; treat seeds with hot water (50 °C for 25 min)",
            "Switch from overhead to drip irrigation",
            "Rotate tomatoes with non-solanaceous crops for 2 years",
        ],
        "severity": "medium",
    },
    "Tomato___Early_blight": {
        "display_name": "Tomato Early Blight",
        "description": "Early blight on tomato, caused by Alternaria solani, produces dark brown concentric-ring ('bull's eye') spots, mainly on older lower leaves. Severe infection leads to yellowing, defoliation, and yield loss.",
        "causes": [
            "Fungus Alternaria solani survives on infected plant debris for 2+ years",
            "Warm (24–29 °C), wet conditions with alternating wetness cycles",
            "Nutritionally stressed or senescent plants are highly susceptible",
        ],
        "treatment": [
            "Apply chlorothalonil or azoxystrobin fungicide every 7–10 days from first sign",
            "Remove and destroy infected lower leaves",
            "Ensure adequate potassium fertility to reduce susceptibility",
        ],
        "prevention": [
            "Use certified, disease-free seeds and resistant varieties",
            "Stake plants and mulch soil surface to reduce splash inoculum",
            "Rotate crops for at least 2 years with non-solanaceous species",
        ],
        "severity": "medium",
    },
    "Tomato___Late_blight": {
        "display_name": "Tomato Late Blight",
        "description": "Late blight on tomato, caused by Phytophthora infestans, produces large, water-soaked, pale green lesions with white fungal growth on the underside. It can destroy an entire crop within days under favorable conditions.",
        "causes": [
            "Oomycete Phytophthora infestans spreads rapidly via sporangia in wind and rain-splash",
            "Cool, moist weather (10–21 °C) with over 90% relative humidity",
            "Infected transplants or volunteer plants as primary inoculum",
        ],
        "treatment": [
            "Apply metalaxyl-M + chlorothalonil or cymoxanil + mancozeb immediately at first sign",
            "Spray every 5–7 days during cool, wet weather",
            "Destroy infected plants immediately to stop spore production",
        ],
        "prevention": [
            "Use certified blight-free transplants only",
            "Apply preventive copper or chlorothalonil sprays during cool, rainy periods",
            "Avoid late-evening irrigation that keeps foliage wet overnight",
        ],
        "severity": "high",
    },
    "Tomato___Leaf_Mold": {
        "display_name": "Tomato Leaf Mold",
        "description": "Leaf mold, caused by Passalora fulva (formerly Fulvia fulva), produces pale green to yellow upper-leaf spots with olive-green to gray velvety mold on the underside. Common in greenhouses and high-tunnel crops.",
        "causes": [
            "Fungus Passalora fulva thrives in high humidity (>85%) and temperatures of 21–24 °C",
            "Poor ventilation in greenhouses concentrates humidity",
            "Spores are highly persistent in soil and on plant surfaces",
        ],
        "treatment": [
            "Reduce greenhouse humidity below 85% using ventilation and heating",
            "Apply chlorothalonil, mancozeb, or copper fungicide",
            "Remove infected leaves and bag them before removing from the greenhouse",
        ],
        "prevention": [
            "Use resistant tomato varieties (Cf genes)",
            "Ensure good ventilation in greenhouses and poly-houses",
            "Avoid overhead watering; use drip irrigation",
        ],
        "severity": "medium",
    },
    "Tomato___Septoria_leaf_spot": {
        "display_name": "Tomato Septoria Leaf Spot",
        "description": "Septoria leaf spot, caused by Septoria lycopersici, produces numerous small, circular spots with dark brown margins and pale grey centres, each bearing tiny black fruiting bodies. It begins on lower leaves and progresses upward.",
        "causes": [
            "Fungus Septoria lycopersici survives on infected debris and solanaceous weeds",
            "Warm (20–25 °C), rainy weather with frequent leaf wetness periods",
            "Soil-splash from rain or irrigation spreads spores to lower leaves",
        ],
        "treatment": [
            "Apply chlorothalonil, mancozeb, or copper-based fungicides every 7–10 days",
            "Remove infected lower leaves to slow upward progress",
            "Avoid working in wet fields to prevent mechanical spread",
        ],
        "prevention": [
            "Mulch soil surface to prevent rain-splash inoculum",
            "Stake or cage plants to keep foliage off the ground",
            "Remove and destroy all crop debris after harvest",
        ],
        "severity": "medium",
    },
    "Tomato___Spider_mites Two-spotted_spider_mite": {
        "display_name": "Two-Spotted Spider Mite",
        "description": "Two-spotted spider mites (Tetranychus urticae) are tiny arachnids that feed on leaf cells, causing stippling, yellowing, and bronzing. Severe infestations produce fine webbing and cause complete leaf death.",
        "causes": [
            "Tiny arachnid pests thrive in hot, dry conditions (27–38 °C, low humidity)",
            "Natural enemies are suppressed by broad-spectrum pesticide use",
            "Dusty field conditions and drought stress favour rapid population build-up",
        ],
        "treatment": [
            "Apply miticides (abamectin, bifenazate, spiromesifen) targeting eggs and adults",
            "Use insecticidal soap or neem oil for organic management",
            "Release predatory mites (Phytoseiulus persimilis) as biological control",
        ],
        "prevention": [
            "Maintain adequate irrigation to reduce plant water stress",
            "Minimise use of broad-spectrum insecticides that kill natural enemies",
            "Scout the underside of leaves weekly in hot, dry conditions",
        ],
        "severity": "medium",
    },
    "Tomato___Target_Spot": {
        "display_name": "Tomato Target Spot",
        "description": "Target spot of tomato, caused by Corynespora cassiicola, produces brown circular lesions with concentric rings on leaves, stems, and fruit. Fruit lesions are sunken and dark, reducing marketability.",
        "causes": [
            "Fungus Corynespora cassiicola survives in soil and infected debris",
            "High humidity and warm temperatures (24–30 °C) favour spread",
            "Dense canopy trapping moisture accelerates disease progress",
        ],
        "treatment": [
            "Apply azoxystrobin, chlorothalonil, or tebuconazole fungicides",
            "Prune lower leaves to improve canopy ventilation",
            "Remove and destroy infected plant material",
        ],
        "prevention": [
            "Ensure adequate plant spacing and canopy management",
            "Use drip irrigation to keep foliage dry",
            "Practice crop rotation with non-host crops",
        ],
        "severity": "medium",
    },
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus": {
        "display_name": "Tomato Yellow Leaf Curl Virus (TYLCV)",
        "description": "TYLCV is a whitefly-transmitted begomovirus. It causes severe upward leaf curling, yellowing of leaf margins, stunted growth, and poor fruit set. Infected plants rarely recover and must be removed.",
        "causes": [
            "Begomovirus transmitted by silverleaf whitefly (Bemisia tabaci) in a persistent manner",
            "High whitefly populations in warm regions (>25 °C) cause rapid spread",
            "No cure once a plant is infected",
        ],
        "treatment": [
            "Remove and destroy infected plants immediately to prevent whitefly acquisition",
            "Apply systemic insecticides (imidacloprid, thiamethoxam) to control whitefly vectors",
            "Use reflective mulches to repel whiteflies",
        ],
        "prevention": [
            "Plant TYLCV-resistant varieties (Ty-1, Ty-3 resistance genes)",
            "Install yellow sticky traps to monitor whitefly populations",
            "Use insect-proof netting (50-mesh) in high-risk areas",
        ],
        "severity": "high",
    },
    "Tomato___Tomato_mosaic_virus": {
        "display_name": "Tomato Mosaic Virus (ToMV)",
        "description": "Tomato mosaic virus causes a characteristic light and dark green mosaic pattern on leaves, often with distortion, puckering, and stunting. Fruit may show internal browning. It is mechanically transmitted and highly stable.",
        "causes": [
            "Tobamovirus transmitted mechanically through handling, tools, and infected seeds",
            "Extremely stable virus can persist in dry debris for years",
            "Smokers may introduce virus from tobacco to plants via hands",
        ],
        "treatment": [
            "No chemical cure. Remove and destroy infected plants",
            "Disinfect tools with 10% bleach solution or quaternary ammonium compounds",
            "Wash hands thoroughly before working with plants",
        ],
        "prevention": [
            "Use certified virus-free seed or heat-treat seeds (70 °C for 2 days)",
            "Grow resistant varieties (Tm-2² gene)",
            "Eliminate tobacco use near crops; do not smoke while working in the field",
        ],
        "severity": "high",
    },
    "Tomato___healthy": {
        "display_name": "Healthy",
        "description": "The tomato plant is in excellent health. Leaves are green, firm, and show no lesions, discoloration, or abnormal growth.",
        "causes": [],
        "treatment": ["No treatment needed."],
        "prevention": [
            "Scout plants twice weekly for early signs of disease or pests",
            "Maintain consistent irrigation and balanced fertilization",
            "Remove and dispose of lower leaves that touch the soil",
        ],
        "severity": "none",
    },
}


def get_disease_info(class_name: str) -> dict:
    """
    Return the disease info dict for a given PlantVillage class name.
    Falls back to a generic entry if the class is not in the database.
    """
    if class_name in DISEASE_INFO:
        return DISEASE_INFO[class_name]

    # Generic fallback for unseen class names
    is_healthy = "healthy" in class_name.lower()
    parts = class_name.split("___")
    crop = parts[0].replace("_", " ").replace(",", "").strip()
    disease = parts[1].replace("_", " ").strip() if len(parts) > 1 else "Unknown"

    if is_healthy:
        return {
            "display_name": "Healthy",
            "description": f"The {crop} plant appears healthy with no visible disease symptoms.",
            "causes": [],
            "treatment": ["No treatment needed."],
            "prevention": [
                "Maintain regular monitoring schedule",
                "Ensure balanced fertilization and adequate irrigation",
            ],
            "severity": "none",
        }

    return {
        "display_name": disease.title(),
        "description": f"{disease.title()} detected on {crop}. Consult a local agricultural extension officer for detailed advice.",
        "causes": ["Pathogen infection under favorable environmental conditions"],
        "treatment": [
            "Consult local agricultural extension office for recommended fungicides/bactericides",
            "Remove and destroy infected plant material",
        ],
        "prevention": [
            "Practice crop rotation",
            "Use certified disease-free planting material",
            "Ensure good air circulation",
        ],
        "severity": "medium",
    }