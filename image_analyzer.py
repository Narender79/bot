"""
Image Analysis Module for Medical Diagnosis
This module analyzes patient images to detect potential skin conditions
"""

import cv2
import numpy as np
from PIL import Image
import io
import logging
from typing import List, Dict, Tuple
import re

class ImageAnalyzer:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        
        # Color ranges for different skin conditions (HSV)
        self.color_ranges = {
            "redness": {
                "lower": np.array([0, 50, 50]),
                "upper": np.array([10, 255, 255])
            },
            "dark_spots": {
                "lower": np.array([0, 0, 0]),
                "upper": np.array([180, 255, 100])
            },
            "yellowish": {
                "lower": np.array([20, 100, 100]),
                "upper": np.array([30, 255, 255])
            }
        }
        
        # Texture analysis parameters
        self.texture_params = {
            "smooth": {"variance_threshold": 100},
            "rough": {"variance_threshold": 500},
            "scaly": {"variance_threshold": 800}
        }
    
    def analyze_image(self, image_bytes: bytes) -> Dict:
        """
        Analyze an image for potential skin conditions
        Returns a dictionary with analysis results
        """
        try:
            # Convert bytes to OpenCV image
            image = self._bytes_to_cv2(image_bytes)
            if image is None:
                return {"error": "Could not process image"}
            
            # Perform various analyses
            analysis_results = {
                "color_analysis": self._analyze_colors(image),
                "texture_analysis": self._analyze_texture(image),
                "shape_analysis": self._analyze_shapes(image),
                "overall_condition": self._determine_condition(image)
            }
            
            return analysis_results
            
        except Exception as e:
            self.logger.error(f"Error analyzing image: {str(e)}")
            return {"error": f"Analysis failed: {str(e)}"}
    
    def _bytes_to_cv2(self, image_bytes: bytes):
        """Convert image bytes to OpenCV format"""
        try:
            # Convert bytes to PIL Image
            pil_image = Image.open(io.BytesIO(image_bytes))
            
            # Convert PIL to OpenCV format
            opencv_image = cv2.cvtColor(np.array(pil_image), cv2.COLOR_RGB2BGR)
            return opencv_image
        except Exception as e:
            self.logger.error(f"Error converting image: {str(e)}")
            return None
    
    def _analyze_colors(self, image) -> Dict:
        """Analyze color patterns in the image"""
        hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
        
        color_analysis = {}
        
        # Check for redness (inflammation, rosacea, etc.)
        red_mask = cv2.inRange(hsv, self.color_ranges["redness"]["lower"], 
                              self.color_ranges["redness"]["upper"])
        redness_percentage = (np.sum(red_mask > 0) / (image.shape[0] * image.shape[1])) * 100
        color_analysis["redness"] = redness_percentage
        
        # Check for dark spots (melasma, vitiligo, etc.)
        dark_mask = cv2.inRange(hsv, self.color_ranges["dark_spots"]["lower"], 
                               self.color_ranges["dark_spots"]["upper"])
        dark_spots_percentage = (np.sum(dark_mask > 0) / (image.shape[0] * image.shape[1])) * 100
        color_analysis["dark_spots"] = dark_spots_percentage
        
        # Check for yellowish tint (jaundice, etc.)
        yellow_mask = cv2.inRange(hsv, self.color_ranges["yellowish"]["lower"], 
                                 self.color_ranges["yellowish"]["upper"])
        yellow_percentage = (np.sum(yellow_mask > 0) / (image.shape[0] * image.shape[1])) * 100
        color_analysis["yellowish_tint"] = yellow_percentage
        
        return color_analysis
    
    def _analyze_texture(self, image) -> Dict:
        """Analyze texture patterns in the image"""
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        
        # Calculate texture variance
        texture_variance = cv2.Laplacian(gray, cv2.CV_64F).var()
        
        # Determine texture type
        if texture_variance < self.texture_params["smooth"]["variance_threshold"]:
            texture_type = "smooth"
        elif texture_variance < self.texture_params["rough"]["variance_threshold"]:
            texture_type = "rough"
        else:
            texture_type = "scaly"
        
        return {
            "variance": texture_variance,
            "type": texture_type,
            "description": self._get_texture_description(texture_type)
        }
    
    def _analyze_shapes(self, image) -> Dict:
        """Analyze shapes and patterns in the image"""
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        
        # Apply edge detection
        edges = cv2.Canny(gray, 50, 150)
        
        # Find contours
        contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        shape_analysis = {
            "contour_count": len(contours),
            "has_circular_patterns": False,
            "has_linear_patterns": False,
            "irregular_shapes": 0
        }
        
        # Analyze contours for patterns
        for contour in contours:
            if len(contour) > 5:  # Need at least 5 points for shape analysis
                # Check for circular patterns
                area = cv2.contourArea(contour)
                perimeter = cv2.arcLength(contour, True)
                if perimeter > 0:
                    circularity = 4 * np.pi * area / (perimeter * perimeter)
                    if circularity > 0.7:
                        shape_analysis["has_circular_patterns"] = True
                
                # Check for linear patterns
                rect = cv2.minAreaRect(contour)
                width, height = rect[1]
                if width > 0 and height > 0:
                    aspect_ratio = max(width, height) / min(width, height)
                    if aspect_ratio > 3:
                        shape_analysis["has_linear_patterns"] = True
                
                # Count irregular shapes
                if area > 100:  # Only count significant shapes
                    shape_analysis["irregular_shapes"] += 1
        
        return shape_analysis
    
    def _determine_condition(self, image) -> Dict:
        """Determine potential skin condition based on analysis"""
        color_analysis = self._analyze_colors(image)
        texture_analysis = self._analyze_texture(image)
        shape_analysis = self._analyze_shapes(image)
        
        conditions = []
        confidence_scores = []
        
        # Analyze for specific conditions based on patterns
        
        # Acne detection
        if (color_analysis["redness"] > 15 and 
            texture_analysis["type"] in ["rough", "scaly"] and
            shape_analysis["has_circular_patterns"]):
            conditions.append("acne")
            confidence_scores.append(min(0.8, color_analysis["redness"] / 20))
        
        # Eczema detection
        if (color_analysis["redness"] > 10 and 
            texture_analysis["type"] == "rough" and
            shape_analysis["irregular_shapes"] > 2):
            conditions.append("eczema")
            confidence_scores.append(min(0.7, color_analysis["redness"] / 15))
        
        # Melasma detection
        if (color_analysis["dark_spots"] > 20 and 
            texture_analysis["type"] == "smooth"):
            conditions.append("melasma")
            confidence_scores.append(min(0.6, color_analysis["dark_spots"] / 30))
        
        # Rosacea detection
        if (color_analysis["redness"] > 25 and 
            texture_analysis["type"] == "smooth" and
            not shape_analysis["has_circular_patterns"]):
            conditions.append("rosacea")
            confidence_scores.append(min(0.7, color_analysis["redness"] / 35))
        
        # Vitiligo detection
        if (color_analysis["dark_spots"] < 5 and 
            texture_analysis["type"] == "smooth" and
            shape_analysis["has_linear_patterns"]):
            conditions.append("vitiligo")
            confidence_scores.append(0.5)
        
        # Contact dermatitis detection
        if (color_analysis["redness"] > 20 and 
            texture_analysis["type"] in ["rough", "scaly"] and
            shape_analysis["irregular_shapes"] > 1):
            conditions.append("contact_dermatitis")
            confidence_scores.append(min(0.6, color_analysis["redness"] / 25))
        
        # Return results
        if conditions:
            best_match_idx = confidence_scores.index(max(confidence_scores))
            return {
                "primary_condition": conditions[best_match_idx],
                "confidence": confidence_scores[best_match_idx],
                "all_conditions": list(zip(conditions, confidence_scores)),
                "analysis_summary": self._generate_analysis_summary(color_analysis, texture_analysis, shape_analysis)
            }
        else:
            return {
                "primary_condition": "normal_skin",
                "confidence": 0.3,
                "all_conditions": [],
                "analysis_summary": "No significant skin abnormalities detected. Skin appears relatively normal."
            }
    
    def _get_texture_description(self, texture_type: str) -> str:
        """Get human-readable texture description"""
        descriptions = {
            "smooth": "Smooth, even texture",
            "rough": "Rough, uneven texture",
            "scaly": "Scaly, flaky texture"
        }
        return descriptions.get(texture_type, "Unknown texture")
    
    def _generate_analysis_summary(self, color_analysis: Dict, texture_analysis: Dict, shape_analysis: Dict) -> str:
        """Generate a summary of the analysis"""
        summary_parts = []
        
        # Color summary
        if color_analysis["redness"] > 15:
            summary_parts.append(f"Significant redness detected ({color_analysis['redness']:.1f}%)")
        if color_analysis["dark_spots"] > 10:
            summary_parts.append(f"Dark spots present ({color_analysis['dark_spots']:.1f}%)")
        if color_analysis["yellowish_tint"] > 10:
            summary_parts.append(f"Yellowish tint observed ({color_analysis['yellowish_tint']:.1f}%)")
        
        # Texture summary
        summary_parts.append(f"Texture: {texture_analysis['description']}")
        
        # Shape summary
        if shape_analysis["has_circular_patterns"]:
            summary_parts.append("Circular patterns detected")
        if shape_analysis["has_linear_patterns"]:
            summary_parts.append("Linear patterns observed")
        if shape_analysis["irregular_shapes"] > 0:
            summary_parts.append(f"{shape_analysis['irregular_shapes']} irregular shapes found")
        
        return ". ".join(summary_parts) + "." if summary_parts else "No significant abnormalities detected."
