import sqlite3
import json

DISEASE_DATA = [
    {
        "name": "Apple___Apple_scab",
        "plant_name": "Apple",
        "disease_name": "Apple Scab",
        "image_url":"Apple_Scub.JPG",
        "description": "A common fungal disease that affects apple and crabapple trees, caused by the fungus Venturia inaequalis. It thrives in cool, wet spring weather.",
        "symptoms": [
            "Olive-green to brown spots on leaves, fruit, and twigs.",
            "Spots on leaves may have a velvety texture and can cause leaves to yellow and drop.",
            "Infected fruit develops dark, scabby spots and may crack or become deformed."
        ],
        "organic_treatments": [
            "Apply sulfur-based or copper-based organic fungicides.",
            "Prune infected branches and remove fallen leaves to reduce fungal spores.",
            "Ensure good air circulation by pruning the canopy."
        ],
        "chemical_treatments": [
            "Apply fungicides containing myclobutanil, captan, or mancozeb.",
            "Follow a strict spray schedule starting from early spring.",
            "Alternate between different fungicide groups to prevent resistance."
        ],
        "prevention": [
            "Plant resistant apple varieties.",
            "Rake and destroy fallen leaves in autumn to eliminate overwintering fungi.",
            "Water at the base of the tree to keep foliage dry."
        ]
    },
    {
        "name": "Apple___Black_rot",
        "plant_name": "Apple",
        "disease_name": "Black Rot",
        "image_url":"Apple_Rot.JPG",
        "description": "A fungal disease caused by Botryosphaeria obtusa that affects apple trees, causing leaf spot, cankers, and fruit rot.",
        "symptoms": [
            "Small, purple spots on leaves that enlarge into 'frogeye' spots with tan centers.",
            "Sunken, reddish-brown cankers on branches.",
            "Firm, brown to black rot on fruit, often starting at the blossom end."
        ],
        "organic_treatments": [
            "Prune out dead or cankered wood during dormancy.",
            "Remove and destroy mummified fruit and fallen leaves.",
            "Apply copper or sulfur sprays during the dormant season."
        ],
        "chemical_treatments": [
            "Apply fungicides like captan, thiophanate-methyl, or strobilurins.",
            "Begin sprays at silver tip and continue through the growing season.",
            "Ensure thorough coverage of all parts of the tree."
        ],
        "prevention": [
            "Maintain tree health through proper fertilization and watering.",
            "Avoid injuring the tree, as wounds provide entry points for the fungus.",
            "Control insects that can create wounds."
        ]
    },
    {
        "name": "Apple___Cedar_apple_rust",
        "plant_name": "Apple",
        "disease_name": "Cedar Apple Rust",
        "image_url":"Cedar_Apple_Rust.JPG",
        "description": "A fungal disease caused by Gymnosporangium juniperi-virginianae that requires both an apple or crabapple and a juniper or cedar to complete its life cycle.",
        "symptoms": [
            "Bright yellow-orange spots on apple leaves, often with a reddish border.",
            "Small, tube-like structures (aecia) may appear on the underside of leaf spots.",
            "Raised, orange lesions on fruit."
        ],
        "organic_treatments": [
            "Apply sulfur or copper-based fungicides.",
            "Remove nearby juniper and cedar trees if possible.",
            "Prune out galls from juniper hosts during late winter."
        ],
        "chemical_treatments": [
            "Apply fungicides containing myclobutanil or mancozeb.",
            "Time applications from pink bud stage through early summer.",
            "Fungicides are primarily preventive, not curative."
        ],
        "prevention": [
            "Plant rust-resistant apple varieties.",
            "Avoid planting apple trees near Eastern red cedar or other juniper species.",
            "Monitor juniper hosts for galls and remove them before they release spores."
        ]
    },
    {
        "name": "Apple___healthy",
        "plant_name": "Apple",
        "disease_name": "Healthy",
        "image_url":"Apple_Healthy.JPG",
        "description": "The apple tree appears to be in good health, with no visible signs of disease or pest infestation.",
        "symptoms": ["Vibrant green leaves.", "No spots, discoloration, or unusual growths.", "Strong, healthy-looking stems and fruit."],
        "organic_treatments": ["Maintain regular monitoring and good cultural practices."],
        "chemical_treatments": ["No treatment necessary."],
        "prevention": ["Continue with a good watering and fertilization schedule.", "Prune regularly to maintain good air circulation.", "Monitor for early signs of stress or disease."]
    },
    {
        "name": "Blueberry___healthy",
        "plant_name": "Blueberry",
        "disease_name": "Healthy",
        "image_url":"Blueberry_Healthy.JPG",
        "description": "The blueberry plant shows no signs of disease. The leaves are well-formed and have a healthy color.",
        "symptoms": ["Uniformly colored green leaves.", "No spots, wilting, or powdery residue.", "Healthy new growth is visible."],
        "organic_treatments": ["Maintain good cultural practices."],
        "chemical_treatments": ["No treatment necessary."],
        "prevention": ["Ensure acidic soil (pH 4.5-5.5).", "Provide consistent moisture and good drainage.", "Mulch to retain soil moisture and suppress weeds."]
    },
    {
        "name": "Cherry___Powdery_mildew",
        "plant_name": "Cherry",
        "disease_name": "Powdery Mildew",
        "image_url":"Cherry_Powdery_mildew.JPG",
        "description": "A fungal disease that affects cherry trees, appearing as white powdery spots on leaves and shoots. It thrives in warm, humid conditions.",
        "symptoms": [
            "White, powdery patches on the surface of leaves, shoots, and sometimes fruit.",
            "Leaves may become distorted, curled, or stunted.",
            "Affected shoots may die back."
        ],
        "organic_treatments": [
            "Apply horticultural oils, neem oil, or sulfur-based fungicides.",
            "Prune out infected shoots to improve air circulation.",
            "Spray with a solution of potassium bicarbonate."
        ],
        "chemical_treatments": [
            "Apply fungicides containing myclobutanil, propiconazole, or tebuconazole.",
            "Begin treatment at the first sign of disease.",
            "Ensure thorough coverage of all leaf surfaces."
        ],
        "prevention": [
            "Plant resistant cherry varieties.",
            "Prune trees to improve air circulation and sunlight penetration.",
            "Avoid excessive nitrogen fertilization, which encourages susceptible new growth."
        ]
    },
    {
        "name": "Cherry___healthy",
        "plant_name": "Cherry",
        "disease_name": "Healthy",
        "image_url":"Cherry_Healthy.JPG",
        "description": "The cherry tree appears to be healthy and free from common diseases like powdery mildew or brown rot.",
        "symptoms": ["Glossy, dark green leaves.", "No white residue or brown spots.", "Healthy fruit development."],
        "organic_treatments": ["Maintain good cultural practices."],
        "chemical_treatments": ["No treatment necessary."],
        "prevention": ["Ensure proper pruning for good air flow.", "Clean up fallen fruit and leaves at the end of the season.", "Protect against common pests that can spread disease."]
    },
    {
        "name": "Corn___Cercospora_leaf_spot Gray_leaf_spot",
        "plant_name": "Corn",
        "disease_name": "Gray Leaf Spot (Cercospora)",
        "image_url":"Coen_Cercospora.JPG",
        "description": "A fungal disease caused by Cercospora zeae-maydis that is one of the most significant yield-limiting diseases of corn worldwide.",
        "symptoms": [
            "Small, rectangular, tan to brown lesions that run parallel to the leaf veins.",
            "Lesions are initially small but can elongate and merge, covering large areas of the leaf.",
            "In severe cases, leaves wither and die prematurely."
        ],
        "organic_treatments": [
            "Practice crop rotation with non-host crops like soybeans or alfalfa.",
            "Till the soil to bury infected crop residue.",
            "Limited organic fungicide options; focus is on prevention."
        ],
        "chemical_treatments": [
            "Apply fungicides containing strobilurins (e.g., azoxystrobin) or triazoles (e.g., propiconazole).",
            "Scout fields and apply fungicides around the tasseling stage if disease is present.",
            "Ensure good coverage, especially on the upper leaves."
        ],
        "prevention": [
            "Select corn hybrids with genetic resistance to Gray Leaf Spot.",
            "Manage crop residue to reduce fungal inoculum.",
            "Avoid continuous corn planting in the same field."
        ]
    },
    {
        "name": "Corn___Common_rust",
        "plant_name": "Corn",
        "disease_name": "Common Rust",
        "image_url":"Corn_Common_Rust.JPG",
        "description": "A fungal disease caused by Puccinia sorghi that produces characteristic rust-colored pustules on corn leaves.",
        "symptoms": [
            "Small, cinnamon-brown, powdery pustules on both upper and lower leaf surfaces.",
            "Pustules are typically circular to elongated.",
            "Infected tissue around pustules may yellow or die."
        ],
        "organic_treatments": [
            "Most modern hybrids have good resistance, so treatment is often unnecessary.",
            "Focus on prevention through hybrid selection.",
            "Ensure good plant nutrition to help tolerate minor infections."
        ],
        "chemical_treatments": [
            "Fungicide application is rarely economically justified for common rust.",
            "If severe on susceptible hybrids, fungicides used for Gray Leaf Spot can be effective.",
            "Scout fields to determine disease severity before considering treatment."
        ],
        "prevention": [
            "Plant corn hybrids with high levels of resistance.",
            "Common rust typically does not cause significant yield loss in resistant field corn.",
            "Manage irrigation to avoid prolonged leaf wetness."
        ]
    },
    {
        "name": "Corn___Northern_Leaf_Blight",
        "plant_name": "Corn",
        "disease_name": "Northern Leaf Blight",
        "image_url":"Corn_Northern.JPG",
        "description": "A fungal disease caused by Exserohilum turcicum, characterized by large, cigar-shaped lesions on the leaves.",
        "symptoms": [
            "Long, elliptical, grayish-green or tan lesions, typically 1 to 6 inches long.",
            "Lesions start on lower leaves and progress up the plant.",
            "Severe infections can lead to significant loss of photosynthetic area and yield reduction."
        ],
        "organic_treatments": [
            "Practice crop rotation and tillage to manage infected residue.",
            "Focus on planting resistant hybrids.",
            "Organic options are limited; prevention is key."
        ],
        "chemical_treatments": [
            "Apply fungicides containing strobilurins or triazoles.",
            "Application at the tasseling stage is most effective if the disease is present on lower leaves.",
            "Consider the hybrid's susceptibility and weather conditions when deciding to spray."
        ],
        "prevention": [
            "The most effective management tool is planting resistant corn hybrids.",
            "Manage crop residue to reduce the primary source of inoculum.",
            "Avoid planting corn in fields with a history of severe Northern Leaf Blight."
        ]
    },
    {
        "name": "Corn___healthy",
        "plant_name": "Corn",
        "disease_name": "Healthy",
        "image_url":"Corn_Healthy.jpg",
        "description": "The corn plant appears healthy and vigorous, with no signs of common fungal diseases like rust or blight.",
        "symptoms": ["Broad, green leaves without lesions or pustules.", "Strong, upright stalk.", "Good tassel and silk development."],
        "organic_treatments": ["Maintain good cultural practices."],
        "chemical_treatments": ["No treatment necessary."],
        "prevention": ["Ensure proper nutrient management, especially nitrogen.", "Maintain adequate soil moisture, particularly during pollination.", "Scout regularly for pests and early signs of disease."]
    },
    {
        "name": "Grape___Black_rot",
        "plant_name": "Grape",
        "disease_name": "Black Rot",
        "image_url":"Grape_Black_Rot.JPG",
        "description": "A serious fungal disease of grapes caused by Guignardia bidwellii, which can infect all green parts of the vine.",
        "symptoms": [
            "Small, circular, reddish-brown spots on leaves that enlarge and develop dark borders.",
            "Elongated, black lesions on shoots and tendrils.",
            "Infected berries turn brown, then black, and shrivel into hard, wrinkled 'mummies'."
        ],
        "organic_treatments": [
            "Apply copper-based or sulfur-based fungicides.",
            "Remove and destroy all infected mummies and cankered canes during dormant pruning.",
            "Improve air circulation by pruning and training vines."
        ],
        "chemical_treatments": [
            "Apply fungicides such as mancozeb, captan, or myclobutanil.",
            "Start sprays just before bloom and continue at 10-14 day intervals.",
            "Thorough coverage is essential for effective control."
        ],
        "prevention": [
            "Choose a planting site with good sun exposure and air circulation.",
            "Practice good sanitation by removing infected plant material.",
            "Control weeds and surrounding vegetation to reduce humidity."
        ]
    },
    {
        "name": "Grape___Esca_(Black_Measles)",
        "plant_name": "Grape",
        "disease_name": "Esca (Black Measles)",
        "image_url":"Grape_Esca.JPG",
        "description": "A complex and destructive trunk disease of grapevines, caused by a group of fungi. It can lead to sudden vine death.",
        "symptoms": [
            "Small, dark spots on grape berries, resembling measles.",
            "On leaves, 'tiger stripe' patterns of chlorosis and necrosis between the veins.",
            "In cross-section, the trunk wood shows dark spotting or a central area of soft, rotten wood."
        ],
        "organic_treatments": [
            "There are no effective organic fungicides for Esca.",
            "Management relies on cultural practices, such as removing and destroying infected vines.",
            "Some growers use Trichoderma-based products as a wound sealant."
        ],
        "chemical_treatments": [
            "Currently, there are no registered fungicides that provide effective control of Esca.",
            "Focus on protecting pruning wounds from infection.",
            "Some trunk paints or sealants may help reduce new infections."
        ],
        "prevention": [
            "Make pruning cuts during dry weather to allow wounds to heal quickly.",
            "Practice double pruning: make an initial cut far from the cordon, then a final cut later.",
            "Sanitize pruning tools between vines."
        ]
    },
    {
        "name": "Grape___Leaf_blight_(Isariopsis_Leaf_Spot)",
        "plant_name": "Grape",
        "disease_name": "Leaf Blight (Isariopsis Leaf Spot)",
        "image_url":"Grape_leaf_blight.JPG",
        "description": "A fungal disease caused by Pseudocercospora vitis, which primarily affects grape leaves late in the growing season.",
        "symptoms": [
            "Irregular, dark brown to black spots on leaves, often surrounded by a yellow halo.",
            "Spots may merge, causing large areas of the leaf to die.",
            "Severe infections can lead to premature defoliation."
        ],
        "organic_treatments": [
            "Apply copper-based fungicides.",
            "Improve air circulation through canopy management.",
            "Rake and destroy fallen leaves to reduce inoculum."
        ],
        "chemical_treatments": [
            "Fungicides used for Black Rot (e.g., mancozeb, captan) are also effective against Leaf Blight.",
            "Treatment is often not necessary unless the disease becomes severe early in the season.",
            "Focus on late-season sprays if defoliation is a concern."
        ],
        "prevention": [
            "Maintain good vineyard sanitation.",
            "Ensure vines are not overly dense to promote quick drying of leaves.",
            "Provide balanced nutrition to maintain vine health."
        ]
    },
    {
        "name": "Grape___healthy",
        "plant_name": "Grape",
        "disease_name": "Healthy",
        "image_url":"Grape_Healthy.JPG",
        "description": "The grapevine appears healthy and productive, with lush foliage and no signs of common fungal diseases.",
        "symptoms": ["Large, well-formed leaves with good color.", "No spots, powdery residue, or 'tiger stripe' patterns.", "Healthy-looking canes and fruit clusters."],
        "organic_treatments": ["Maintain good cultural practices."],
        "chemical_treatments": ["No treatment necessary."],
        "prevention": ["Follow a regular pruning and training schedule.", "Ensure good air circulation through the canopy.", "Monitor for pests like grape leafhoppers or Japanese beetles."]
    },
    {
        "name": "Orange___Haunglongbing_(Citrus_greening)",
        "plant_name": "Orange",
        "disease_name": "Huanglongbing (Citrus Greening)",
        "image_url":"Orange_Haunglon.JPG",
        "description": "One of the most destructive diseases of citrus worldwide, caused by a bacterium and spread by the Asian citrus psyllid. There is no cure.",
        "symptoms": [
            "Blotchy, mottled yellowing on leaves, often asymmetrical.",
            "Small, lopsided, bitter-tasting fruit that remains green at the bottom.",
            "Twig dieback and overall decline of the tree, eventually leading to death."
        ],
        "organic_treatments": [
            "There is no organic cure. Management focuses on preventing infection.",
            "Aggressively control the Asian citrus psyllid using horticultural oils and beneficial insects.",
            "Remove infected trees immediately to prevent spread."
        ],
        "chemical_treatments": [
            "There is no cure. Chemical treatments target the insect vector, not the bacterium.",
            "Use systemic insecticides to control the Asian citrus psyllid.",
            "Coordinated, area-wide spray programs are necessary for effective control."
        ],
        "prevention": [
            "Plant only certified disease-free trees from reputable nurseries.",
            "Aggressively monitor and control the Asian citrus psyllid population.",
            "Immediately remove and destroy any tree confirmed to be infected."
        ]
    },
    {
        "name": "Peach___Bacterial_spot",
        "plant_name": "Peach",
        "disease_name": "Bacterial Spot",
        "image_url":"Peach_Bacterial.JPG",
        "description": "A disease caused by the bacterium Xanthomonas arboricola pv. pruni, which affects peaches, nectarines, and plums. It thrives in warm, wet weather.",
        "symptoms": [
            "Small, angular, water-soaked spots on leaves that turn purple to black and may fall out, creating a 'shot-hole' appearance.",
            "Sunken, circular spots on fruit, which may crack as they enlarge.",
            "Twig cankers that can cause dieback."
        ],
        "organic_treatments": [
            "Apply copper-based bactericides, but be cautious as they can damage leaves.",
            "Focus on cultural practices like pruning to improve air circulation.",
            "Maintain tree vigor with proper nutrition."
        ],
        "chemical_treatments": [
            "Antibiotics like oxytetracycline can be used, but resistance is a concern.",
            "Protective copper sprays applied in the fall and early spring can help.",
            "Chemical control is often difficult and relies on prevention."
        ],
        "prevention": [
            "Plant resistant peach varieties.",
            "Avoid low-lying sites with poor air circulation.",
            "Prune in late spring or summer to promote faster wound healing."
        ]
    },
    {
        "name": "Peach___healthy",
        "plant_name": "Peach",
        "disease_name": "Healthy",
        "image_url":"Peach_healthy.JPG",
        "description": "The peach tree shows no signs of common issues like bacterial spot or peach leaf curl.",
        "symptoms": ["Healthy green leaves without spots or puckering.", "Smooth-skinned, developing fruit.", "No signs of oozing or cankers on the branches."],
        "organic_treatments": ["Maintain good cultural practices."],
        "chemical_treatments": ["No treatment necessary."],
        "prevention": ["Apply dormant sprays (like copper or lime-sulfur) to prevent future diseases.", "Ensure proper pruning and thinning of fruit for tree health.", "Monitor for pests like borers and aphids."]
    },
    {
        "name": "Pepper,_bell___Bacterial_spot",
        "plant_name": "Bell Pepper",
        "disease_name": "Bacterial Spot",
        "image_url":"Pepper_Baterial.JPG",
        "description": "A common and destructive disease of peppers and tomatoes, caused by Xanthomonas bacteria. It is spread by splashing water.",
        "symptoms": [
            "Small, water-soaked, irregular spots on leaves that later turn brown to black with a yellow halo.",
            "Spots on fruit are raised and scabby.",
            "Severe infections can lead to significant defoliation."
        ],
        "organic_treatments": [
            "Apply copper-based bactericides, often mixed with mancozeb.",
            "Remove and destroy infected plants to reduce spread.",
            "Spray with microbial bio-pesticides."
        ],
        "chemical_treatments": [
            "Chemical control is difficult.",
            "Alternate between copper-based sprays and products containing streptomycin or oxytetracycline.",
            "Focus on preventive sprays during periods of high humidity and rainfall."
        ],
        "prevention": [
            "Plant resistant pepper varieties.",
            "Use certified disease-free seeds and transplants.",
            "Avoid overhead watering; use drip irrigation instead."
        ]
    },
    {
        "name": "Pepper,_bell___healthy",
        "plant_name": "Bell Pepper",
        "disease_name": "Healthy",
        "image_url":"Pepper_Healthy.JPG",
        "description": "The bell pepper plant is thriving, showing no signs of bacterial or fungal diseases.",
        "symptoms": ["Lush, green foliage without spots or wilting.", "Healthy flower and fruit production.", "Sturdy stems."],
        "organic_treatments": ["Maintain good cultural practices."],
        "chemical_treatments": ["No treatment necessary."],
        "prevention": ["Mulch around plants to prevent soil splash.", "Provide consistent watering and balanced fertilizer.", "Rotate crops and avoid planting where tomatoes or eggplants were previously grown."]
    },
    {
        "name": "Potato___Early_blight",
        "plant_name": "Potato",
        "disease_name": "Early Blight",
        "image_url":"Potato_Early.JPG",
        "description": "A fungal disease caused by Alternaria solani that affects potatoes and tomatoes. Despite its name, it can occur at any point in the growing season.",
        "symptoms": [
            "Dark, concentric, target-like spots on lower, older leaves.",
            "A yellow halo often surrounds the leaf spots.",
            "Lesions can also appear on stems and tubers."
        ],
        "organic_treatments": [
            "Apply copper-based or sulfur-based organic fungicides.",
            "Remove and destroy infected lower leaves.",
            "Maintain plant health with adequate nutrition and water."
        ],
        "chemical_treatments": [
            "Apply fungicides containing chlorothalonil, mancozeb, or azoxystrobin.",
            "Begin applications when plants are 8-10 inches tall.",
            "Spray every 7-10 days, especially during humid weather."
        ],
        "prevention": [
            "Plant certified disease-free seed potatoes.",
            "Practice crop rotation with non-host crops.",
            "Ensure proper vine killing before harvest to prevent tuber infection."
        ]
    },
    {
        "name": "Potato___Late_blight",
        "plant_name": "Potato",
        "disease_name": "Late Blight",
        "image_url":"potato_late.JPG",
        "description": "A devastating disease caused by the water mold Phytophthora infestans. It was responsible for the Irish potato famine.",
        "symptoms": [
            "Large, dark, water-soaked lesions on leaves, often with a pale green border.",
            "A white, downy mold may appear on the underside of leaves in humid conditions.",
            "Tubers develop a reddish-brown, dry rot that extends below the skin."
        ],
        "organic_treatments": [
            "Apply copper-based fungicides preventively.",
            "Immediately destroy all infected plants to prevent sporulation.",
            "Cultural controls are the primary organic management tool."
        ],
        "chemical_treatments": [
            "A preventive fungicide program is essential.",
            "Use fungicides like chlorothalonil, mancozeb, or more targeted products like cymoxanil.",
            "Spray every 5-7 days during weather favorable for the disease."
        ],
        "prevention": [
            "Plant certified disease-free seed potatoes and resistant varieties.",
            "Destroy all volunteer potato plants and cull piles.",
            "Hill soil around plants to protect tubers from spores washed from the leaves."
        ]
    },
    {
        "name": "Potato___healthy",
        "plant_name": "Potato",
        "disease_name": "Healthy",
        "image_url":"Potato_healthy.JPG",
        "description": "The potato plant appears healthy and is growing well, with no signs of blight or other common diseases.",
        "symptoms": ["Full, green canopy of leaves.", "No spots, lesions, or wilting.", "Vigorous growth."],
        "organic_treatments": ["Maintain good cultural practices."],
        "chemical_treatments": ["No treatment necessary."],
        "prevention": ["Ensure consistent hilling to protect developing tubers.", "Provide regular, deep watering.", "Monitor for pests like Colorado potato beetles."]
    },
    {
        "name": "Raspberry___healthy",
        "plant_name": "Raspberry",
        "disease_name": "Healthy",
        "image_url":"raspberry_healthy.JPG",
        "description": "The raspberry cane is healthy, with vibrant leaves and no signs of common diseases like cane blight or rust.",
        "symptoms": ["Strong, upright canes with green leaves.", "No discoloration or lesions on canes.", "Healthy flower and fruit development."],
        "organic_treatments": ["Maintain good cultural practices."],
        "chemical_treatments": ["No treatment necessary."],
        "prevention": ["Prune out old fruiting canes immediately after harvest.", "Ensure good air circulation by keeping plants from becoming too dense.", "Manage weeds to reduce pest and disease pressure."]
    },
    {
        "name": "Soybean___healthy",
        "plant_name": "Soybean",
        "disease_name": "Healthy",
        "image_url":"soyabean_healthy.JPG",
        "description": "The soybean plant is healthy and shows good development, with no signs of diseases like frogeye leaf spot or rust.",
        "symptoms": ["Green, trifoliate leaves without spots or lesions.", "Good nodulation on roots.", "Healthy pod development."],
        "organic_treatments": ["Maintain good cultural practices."],
        "chemical_treatments": ["No treatment necessary."],
        "prevention": ["Plant high-quality, disease-free seed.", "Practice crop rotation with crops like corn or wheat.", "Ensure good soil drainage and fertility."]
    },
    {
        "name": "Squash___Powdery_mildew",
        "plant_name": "Squash",
        "disease_name": "Powdery Mildew",
        "image_url":"squash_powdery.JPG",
        "description": "A common fungal disease that affects all cucurbits, including squash. It appears as white, powdery spots on leaves.",
        "symptoms": [
            "White, powdery spots on the upper and lower surfaces of leaves and on stems.",
            "Spots can enlarge and cover entire leaves.",
            "Infected leaves may turn yellow, dry out, and die, exposing fruit to sunburn."
        ],
        "organic_treatments": [
            "Apply horticultural oil, neem oil, or sulfur-based fungicides.",
            "Spray with a solution of potassium bicarbonate or milk.",
            "Remove and destroy heavily infected leaves."
        ],
        "chemical_treatments": [
            "Apply fungicides containing myclobutanil, chlorothalonil, or tebuconazole.",
            "Begin applications at the first sign of disease.",
            "Alternate fungicides to manage resistance."
        ],
        "prevention": [
            "Plant powdery mildew-resistant squash varieties.",
            "Ensure good air circulation by providing adequate spacing between plants.",
            "Water at the base of the plant to keep leaves dry."
        ]
    },
    {
        "name": "Strawberry___Leaf_scorch",
        "plant_name": "Strawberry",
        "disease_name": "Leaf Scorch",
        "image_url":"strawberry_leaf_scorch.JPG",
        "description": "A fungal disease caused by Diplocarpon earlianum that results in purplish blotches on strawberry leaves.",
        "symptoms": [
            "Small, irregular, purplish spots on the upper surface of leaves.",
            "Spots enlarge and merge, and the tissue between them turns reddish-purple.",
            "In severe cases, leaves dry up, curl at the edges, and appear scorched."
        ],
        "organic_treatments": [
            "Apply copper-based fungicides.",
            "Remove and destroy infected leaves after harvest (renovation).",
            "Mulch with straw to reduce spore splashing."
        ],
        "chemical_treatments": [
            "Apply fungicides like captan or myclobutanil.",
            "Start sprays early in the spring as new leaves emerge.",
            "Protective fungicides are more effective than curative ones."
        ],
        "prevention": [
            "Plant resistant strawberry varieties.",
            "Ensure good air circulation and sunlight exposure.",
            "Water early in the day so that foliage has time to dry."
        ]
    },
    {
        "name": "Strawberry___healthy",
        "plant_name": "Strawberry",
        "disease_name": "Healthy",
        "image_url":"strawberry_healthy.JPG",
        "description": "The strawberry plant is healthy, with characteristic three-lobed leaves and no signs of scorch or blight.",
        "symptoms": ["Bright green, ternate leaves.", "No purple or brown spots.", "Vigorous production of runners and flowers."],
        "organic_treatments": ["Maintain good cultural practices."],
        "chemical_treatments": ["No treatment necessary."],
        "prevention": ["Renovate strawberry beds after harvest.", "Use straw mulch to keep fruit clean and reduce disease.", "Ensure consistent watering."]
    },
    {
        "name": "Tomato___Bacterial_spot",
        "plant_name": "Tomato",
        "disease_name": "Bacterial Spot",
        "image_url":"Tomato_Bacterial.JPG",
        "description": "A common and destructive disease of tomatoes, caused by Xanthomonas bacteria. It is spread by splashing water and handling wet plants.",
        "symptoms": [
            "Small, dark, water-soaked, circular spots on leaves and stems, often with a yellow halo.",
            "Leaf spots may become angular and the centers may dry and tear.",
            "Fruit spots are slightly raised and scabby."
        ],
        "organic_treatments": [
            "Apply copper-based bactericides, but be aware of potential phytotoxicity.",
            "Remove infected plants or plant parts.",
            "Focus on prevention as treatment is difficult."
        ],
        "chemical_treatments": [
            "Spray with a combination of copper and mancozeb.",
            "Products containing streptomycin can be effective but resistance is a problem.",
            "Begin preventive sprays before disease appears."
        ],
        "prevention": [
            "Plant resistant tomato varieties.",
            "Use certified disease-free seed and transplants.",
            "Avoid overhead irrigation and working with plants when they are wet."
        ]
    },
    {
        "name": "Tomato___Early_blight",
        "plant_name": "Tomato",
        "disease_name": "Early Blight",
        "image_url":"Tomato_Early.JPG",
        "description": "A fungal disease caused by Alternaria solani that affects tomatoes and potatoes. It typically appears on lower, older leaves first.",
        "symptoms": [
            "Dark, concentric, target-like spots on leaves.",
            "A yellow halo often surrounds the leaf spots.",
            "Dark, sunken lesions can appear on stems, known as 'collar rot'."
        ],
        "organic_treatments": [
            "Apply copper or sulfur-based organic fungicides.",
            "Prune off and destroy the lowest 12 inches of leaves and any infected leaves.",
            "Mulch heavily to prevent spores from splashing from the soil."
        ],
        "chemical_treatments": [
            "Apply fungicides containing chlorothalonil, mancozeb, or azoxystrobin.",
            "Begin applications as a preventive measure or at first sign of disease.",
            "Spray every 7-10 days."
        ],
        "prevention": [
            "Plant resistant tomato varieties.",
            "Practice crop rotation.",
            "Stake or cage plants to improve air circulation and keep them off the ground."
        ]
    },
    {
        "name": "Tomato___Late_blight",
        "plant_name": "Tomato",
        "disease_name": "Late Blight",
        "image_url":"tomato_late.JPG",
        "description": "A devastating disease caused by the water mold Phytophthora infestans, capable of destroying an entire crop in a short time.",
        "symptoms": [
            "Large, dark, water-soaked lesions on leaves, often with a pale green border.",
            "A white, downy mold may appear on the underside of leaves.",
            "Firm, dark, greasy-looking lesions on fruit."
        ],
        "organic_treatments": [
            "Apply copper-based fungicides preventively.",
            "Immediately remove and destroy infected plants (bag them before moving).",
            "There is no effective organic cure once the plant is infected."
        ],
        "chemical_treatments": [
            "A preventive fungicide program is essential in high-risk areas.",
            "Use fungicides like chlorothalonil or mancozeb for prevention.",
            "Use targeted fungicides like cymoxanil or mandipropamid after infection starts."
        ],
        "prevention": [
            "Plant resistant varieties if available.",
            "Ensure good spacing and air circulation.",
            "Destroy volunteer tomato and potato plants."
        ]
    },
    {
        "name": "Tomato___Leaf_Mold",
        "plant_name": "Tomato",
        "disease_name": "Leaf Mold",
        "image_url":"tomato_leaf_mold.JPG",
        "description": "A fungal disease caused by Passalora fulva that primarily affects tomatoes grown in greenhouses or high-humidity environments.",
        "symptoms": [
            "Pale, greenish-yellow spots on the upper surface of leaves.",
            "Olive-green to brown, velvety mold on the corresponding lower surface of leaves.",
            "Infected leaves eventually turn yellow and drop."
        ],
        "organic_treatments": [
            "Apply copper-based or sulfur-based fungicides.",
            "Reduce humidity by improving ventilation and watering at the base of the plant.",
            "Remove and destroy infected lower leaves."
        ],
        "chemical_treatments": [
            "Apply fungicides containing chlorothalonil or mancozeb.",
            "Good coverage, especially on the underside of leaves, is crucial.",
            "Chemicals are most effective when used preventively."
        ],
        "prevention": [
            "Plant resistant tomato varieties.",
            "Ensure adequate spacing between plants to promote air circulation.",
            "Increase ventilation in greenhouse settings."
        ]
    },
    {
        "name": "Tomato___Septoria_leaf_spot",
        "plant_name": "Tomato",
        "disease_name": "Septoria Leaf Spot",
        "image_url":"tomato_septoria.JPG",
        "description": "A common fungal disease of tomatoes caused by Septoria lycopersici, characterized by numerous small spots on the leaves.",
        "symptoms": [
            "Many small, circular spots on leaves, with dark brown borders and tan or gray centers.",
            "Small, black dots (fruiting bodies of the fungus) may be visible in the center of the spots.",
            "Disease starts on lower leaves and progresses up the plant."
        ],
        "organic_treatments": [
            "Apply copper-based or sulfur-based organic fungicides.",
            "Remove infected leaves as soon as they appear.",
            "Use a heavy layer of mulch to prevent soil splashing."
        ],
        "chemical_treatments": [
            "Apply fungicides containing chlorothalonil or mancozeb.",
            "Begin applications when conditions are favorable for disease.",
            "Spray every 7-10 days to protect new growth."
        ],
        "prevention": [
            "Practice crop rotation.",
            "Control weeds, as some can host the fungus.",
            "Stake plants and prune lower leaves to improve air circulation."
        ]
    },
    {
        "name": "Tomato___Spider_mites Two-spotted_spider_mite",
        "plant_name": "Tomato",
        "disease_name": "Spider Mites",
        "image_url":"tomato_spider_mites.JPG",
        "description": "Not a disease, but an infestation by a common pest, the two-spotted spider mite. They damage plants by sucking cell contents from leaves.",
        "symptoms": [
            "Fine, yellow or white stippling on the upper surface of leaves.",
            "Fine webbing on the underside of leaves and between stems.",
            "In heavy infestations, leaves may turn yellow or bronze and drop off."
        ],
        "organic_treatments": [
            "Spray plants with a strong jet of water to dislodge mites.",
            "Apply insecticidal soap or neem oil, ensuring thorough coverage of the underside of leaves.",
            "Introduce predatory mites as a biological control."
        ],
        "chemical_treatments": [
            "Apply miticides, but be aware that spider mites quickly develop resistance.",
            "Alternate between different chemical classes of miticides.",
            "Horticultural oils can also be effective."
        ],
        "prevention": [
            "Keep plants well-watered, as mites thrive in dry conditions.",
            "Regularly inspect the underside of leaves for early signs of infestation.",
            "Increase humidity around plants if possible."
        ]
    },
    {
        "name": "Tomato___Target_Spot",
        "plant_name": "Tomato",
        "disease_name": "Target Spot",
        "image_url":"tomato_target.JPG",
        "description": "A fungal disease caused by Corynespora cassiicola, which creates target-like spots on leaves, stems, and fruit.",
        "symptoms": [
            "Small, water-soaked spots on leaves that enlarge into larger lesions with distinct concentric rings (target spots).",
            "Lesions are typically brown to black.",
            "Fruit spots are sunken and pitted."
        ],
        "organic_treatments": [
            "Apply copper-based fungicides.",
            "Improve air circulation by pruning and staking plants.",
            "Remove and destroy infected plant debris."
        ],
        "chemical_treatments": [
            "Apply fungicides containing mancozeb, chlorothalonil, or strobilurins.",
            "A regular spray program is needed during warm, humid weather.",
            "Good coverage is essential."
        ],
        "prevention": [
            "Practice crop rotation.",
            "Mulch plants to reduce spore splashing.",
            "Avoid overhead irrigation."
        ]
    },
    {
        "name": "Tomato___Tomato_mosaic_virus",
        "plant_name": "Tomato",
        "disease_name": "Tomato Mosaic Virus",
        "image_url":"tomato_mosaic.JPG",
        "description": "A viral disease that affects tomatoes and many other plants. It is highly stable and can be spread mechanically.",
        "symptoms": [
            "Light green and dark green mottling or mosaic pattern on leaves.",
            "Leaf curling, distortion, and stunting of the plant.",
            "Internal browning of the fruit."
        ],
        "organic_treatments": [
            "There is no cure for viral diseases.",
            "Remove and destroy infected plants immediately to prevent spread.",
            "Wash hands thoroughly after handling infected plants."
        ],
        "chemical_treatments": [
            "There are no chemical cures for plant viruses.",
            "Control insect vectors like aphids that can spread the virus.",
            "Focus entirely on prevention."
        ],
        "prevention": [
            "Plant resistant tomato varieties.",
            "Use certified disease-free seed.",
            "Do not use tobacco products near tomato plants, as the virus can be transmitted from them."
        ]
    },
    {
        "name": "Tomato___Tomato_Yellow_Leaf_Curl_Virus",
        "plant_name": "Tomato",
        "disease_name": "Tomato Yellow Leaf Curl Virus",
        "image_url":"tomato_yellow.JPG",
        "description": "A devastating viral disease transmitted by whiteflies. It causes severe stunting and yield loss.",
        "symptoms": [
            "Upward curling and yellowing of leaves.",
            "Severe stunting of the plant.",
            "Flowers may drop off, leading to very poor fruit set."
        ],
        "organic_treatments": [
            "There is no cure. Remove and destroy infected plants immediately.",
            "Control whitefly populations using insecticidal soap, neem oil, or yellow sticky traps.",
            "Introduce natural predators of whiteflies."
        ],
        "chemical_treatments": [
            "There is no cure for the virus itself.",
            "Use systemic insecticides to control the whitefly vector.",
            "A strict insect control program is required."
        ],
        "prevention": [
            "Plant resistant tomato varieties.",
            "Use reflective mulches to repel whiteflies.",
            "Protect seedlings with insect netting."
        ]
    },
    {
        "name": "Tomato___healthy",
        "plant_name": "Tomato",
        "disease_name": "Healthy",
        "image_url":"Tomato_healthy.JPG",
        "description": "The tomato plant is healthy, with strong growth and no signs of viral, fungal, or bacterial diseases.",
        "symptoms": ["Uniformly green leaves without spots or curling.", "Sturdy stems and vigorous new growth.", "Good flower and fruit development."],
        "organic_treatments": ["Maintain good cultural practices."],
        "chemical_treatments": ["No treatment necessary."],
        "prevention": ["Provide consistent watering and a balanced fertilizer.", "Stake or cage plants to keep them off the ground.", "Mulch to conserve moisture and prevent soil-borne diseases."]
    }
]

conn = sqlite3.connect('disease_library.db')
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS diseases (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL UNIQUE,
        plant_name TEXT,
        disease_name TEXT,
        image_url TEXT,
        description TEXT,
        symptoms TEXT, -- Storing lists as JSON strings
        organic_treatments TEXT,
        chemical_treatments TEXT,
        prevention TEXT
    )
''')

for disease in DISEASE_DATA:
    cursor.execute('''
        INSERT OR IGNORE INTO diseases (name, plant_name, disease_name,image_url, description, symptoms, organic_treatments, chemical_treatments, prevention)
        VALUES (?, ?, ?, ?,  ?, ?, ?, ?, ?)
    ''', (
        disease["name"],
        disease["plant_name"],
        disease["disease_name"],
        disease["image_url"],
        disease["description"],
        json.dumps(disease["symptoms"]),
        json.dumps(disease["organic_treatments"]),
        json.dumps(disease["chemical_treatments"]),
        json.dumps(disease["prevention"])
    ))

conn.commit()
conn.close()

print("Database 'disease_library.db' created and populated successfully!")