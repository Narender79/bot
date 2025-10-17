"""
Medical Database - Contains disease information, symptoms, treatments, and medications
"""

class MedicalDatabase:
    def __init__(self):
        self.diseases = {
            "acne": {
                "name": "Acne",
                "symptoms": ["pimples", "blackheads", "whiteheads", "inflamed skin", "redness"],
                "description": "A common skin condition that occurs when hair follicles become plugged with oil and dead skin cells.",
                "treatments": [
                    "Gentle cleansing twice daily",
                    "Use non-comedogenic moisturizers",
                    "Avoid picking or squeezing pimples",
                    "Apply benzoyl peroxide or salicylic acid",
                    "Consider topical retinoids"
                ],
                "medications": [
                    "Benzoyl Peroxide (2.5-10%)",
                    "Salicylic Acid (0.5-2%)",
                    "Adapalene (Differin)",
                    "Tretinoin (Retin-A)",
                    "Clindamycin (topical antibiotic)"
                ],
                "severity": "mild_to_moderate"
            },
            "eczema": {
                "name": "Eczema (Atopic Dermatitis)",
                "symptoms": ["dry skin", "itching", "redness", "scaling", "cracks", "inflammation"],
                "description": "A chronic inflammatory skin condition that causes dry, itchy, and inflamed skin.",
                "treatments": [
                    "Moisturize regularly with fragrance-free creams",
                    "Use mild, soap-free cleansers",
                    "Avoid triggers (stress, allergens, irritants)",
                    "Apply cool compresses for itching",
                    "Wear soft, breathable fabrics"
                ],
                "medications": [
                    "Hydrocortisone cream (1%)",
                    "Triamcinolone acetonide",
                    "Tacrolimus (Protopic)",
                    "Pimecrolimus (Elidel)",
                    "Antihistamines for itching"
                ],
                "severity": "moderate"
            },
            "psoriasis": {
                "name": "Psoriasis",
                "symptoms": ["thick red patches", "silvery scales", "dry skin", "itching", "burning sensation"],
                "description": "A chronic autoimmune condition that causes rapid skin cell turnover, leading to thick, scaly patches.",
                "treatments": [
                    "Moisturize with thick creams or ointments",
                    "Use coal tar shampoos and soaps",
                    "Expose skin to small amounts of sunlight",
                    "Avoid stress and triggers",
                    "Consider phototherapy"
                ],
                "medications": [
                    "Topical corticosteroids",
                    "Calcipotriene (Dovonex)",
                    "Tazarotene (Tazorac)",
                    "Methotrexate (for severe cases)",
                    "Biologic medications"
                ],
                "severity": "moderate_to_severe"
            },
            "rosacea": {
                "name": "Rosacea",
                "symptoms": ["facial redness", "visible blood vessels", "bumps", "burning sensation", "eye irritation"],
                "description": "A chronic skin condition that causes redness and visible blood vessels in the face.",
                "treatments": [
                    "Use gentle, fragrance-free skincare products",
                    "Protect skin from sun with SPF 30+",
                    "Avoid triggers (spicy foods, alcohol, stress)",
                    "Use cool compresses for flare-ups",
                    "Consider laser therapy for blood vessels"
                ],
                "medications": [
                    "Metronidazole gel (MetroGel)",
                    "Azelaic acid (Finacea)",
                    "Ivermectin (Soolantra)",
                    "Oral antibiotics (doxycycline)",
                    "Brimonidine (Mirvaso) for redness"
                ],
                "severity": "mild_to_moderate"
            },
            "vitiligo": {
                "name": "Vitiligo",
                "symptoms": ["white patches on skin", "loss of skin color", "premature graying of hair"],
                "description": "A condition where the skin loses its pigment cells, resulting in white patches.",
                "treatments": [
                    "Use sunscreen to protect depigmented areas",
                    "Consider cosmetic camouflage",
                    "Phototherapy with UVB light",
                    "Topical corticosteroids",
                    "Avoid skin trauma"
                ],
                "medications": [
                    "Topical corticosteroids",
                    "Calcineurin inhibitors (tacrolimus)",
                    "Psoralen plus UVA (PUVA)",
                    "Narrowband UVB therapy",
                    "Topical vitamin D analogs"
                ],
                "severity": "mild_to_moderate"
            },
            "melasma": {
                "name": "Melasma",
                "symptoms": ["brown patches on face", "dark spots", "symmetrical pigmentation"],
                "description": "A common skin condition that causes brown or gray-brown patches on the face.",
                "treatments": [
                    "Use broad-spectrum sunscreen daily",
                    "Wear wide-brimmed hats",
                    "Avoid sun exposure during peak hours",
                    "Use gentle skincare products",
                    "Consider chemical peels"
                ],
                "medications": [
                    "Hydroquinone (2-4%)",
                    "Tretinoin cream",
                    "Azelaic acid",
                    "Kojic acid",
                    "Vitamin C serums"
                ],
                "severity": "mild"
            },
            "contact_dermatitis": {
                "name": "Contact Dermatitis",
                "symptoms": ["red rash", "itching", "burning", "blisters", "dry, cracked skin"],
                "description": "A skin reaction that occurs when the skin comes into contact with an irritant or allergen.",
                "treatments": [
                    "Identify and avoid the trigger",
                    "Wash affected area with mild soap",
                    "Apply cool, wet compresses",
                    "Use fragrance-free moisturizers",
                    "Wear protective clothing"
                ],
                "medications": [
                    "Hydrocortisone cream",
                    "Antihistamines (diphenhydramine)",
                    "Calamine lotion",
                    "Oral corticosteroids (severe cases)",
                    "Topical calcineurin inhibitors"
                ],
                "severity": "mild_to_moderate"
            },
            "seborrheic_dermatitis": {
                "name": "Seborrheic Dermatitis",
                "symptoms": ["scaly patches", "red skin", "dandruff", "oily areas", "itching"],
                "description": "A common skin condition that mainly affects the scalp, causing scaly patches and stubborn dandruff.",
                "treatments": [
                    "Use medicated shampoos",
                    "Wash hair regularly",
                    "Apply antifungal creams",
                    "Use gentle, fragrance-free products",
                    "Manage stress levels"
                ],
                "medications": [
                    "Ketoconazole shampoo (Nizoral)",
                    "Selenium sulfide shampoo",
                    "Coal tar shampoo",
                    "Hydrocortisone cream",
                    "Ciclopirox cream"
                ],
                "severity": "mild_to_moderate"
            }
        }
    
    def get_disease_info(self, disease_key):
        """Get information about a specific disease"""
        return self.diseases.get(disease_key.lower(), None)
    
    def search_diseases_by_symptoms(self, symptoms):
        """Search for diseases based on symptoms"""
        matching_diseases = []
        symptoms_lower = [s.lower() for s in symptoms]
        
        for disease_key, disease_info in self.diseases.items():
            disease_symptoms = [s.lower() for s in disease_info["symptoms"]]
            matches = sum(1 for symptom in symptoms_lower if any(ds in symptom or symptom in ds for ds in disease_symptoms))
            if matches > 0:
                matching_diseases.append({
                    "disease": disease_key,
                    "info": disease_info,
                    "match_score": matches / len(disease_symptoms)
                })
        
        # Sort by match score
        matching_diseases.sort(key=lambda x: x["match_score"], reverse=True)
        return matching_diseases
    
    def get_all_diseases(self):
        """Get all available diseases"""
        return list(self.diseases.keys())
    
    def format_disease_response(self, disease_key):
        """Format disease information for user response"""
        disease = self.get_disease_info(disease_key)
        if not disease:
            return "Disease not found in database."
        
        response = f"🏥 **{disease['name']}**\n\n"
        response += f"📋 **Description:** {disease['description']}\n\n"
        response += f"🔍 **Common Symptoms:**\n"
        for symptom in disease['symptoms']:
            response += f"• {symptom}\n"
        
        response += f"\n💊 **Recommended Treatments:**\n"
        for treatment in disease['treatments']:
            response += f"• {treatment}\n"
        
        response += f"\n💉 **Medications:**\n"
        for medication in disease['medications']:
            response += f"• {medication}\n"
        
        response += f"\n⚠️ **Severity:** {disease['severity'].replace('_', ' ').title()}\n"
        response += f"\n🚨 **Important:** This is for informational purposes only. Please consult a healthcare professional for proper diagnosis and treatment."
        
        return response
