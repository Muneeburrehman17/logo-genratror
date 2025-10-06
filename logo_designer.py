import streamlit as st
from PIL import Image, ImageDraw, ImageFont
import io
import random
import colorsys

class LogoDesigner:
    def __init__(self):
        self.colors = {
            'Professional': ['#2C3E50', '#3498DB', '#E74C3C', '#F39C12'],
            'Modern': ['#1ABC9C', '#9B59B6', '#34495E', '#E67E22'],
            'Creative': ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4'],
            'Corporate': ['#2C3E50', '#34495E', '#7F8C8D', '#BDC3C7']
        }
        
    def generate_text_logo(self, text, style, color_scheme):
        # Create image
        img = Image.new('RGB', (400, 200), 'white')
        draw = ImageDraw.Draw(img)
        
        # Get colors
        colors = self.colors[color_scheme]
        primary_color = colors[0]
        accent_color = colors[1] if len(colors) > 1 else colors[0]
        
        # Font size based on text length
        font_size = max(20, min(60, 300 // len(text)))
        
        try:
            font = ImageFont.truetype("arial.ttf", font_size)
        except:
            font = ImageFont.load_default()
        
        # Get text dimensions
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        
        # Center text
        x = (400 - text_width) // 2
        y = (200 - text_height) // 2
        
        if style == 'Minimalist':
            draw.text((x, y), text, fill=primary_color, font=font)
            
        elif style == 'Bold':
            # Shadow effect
            draw.text((x+2, y+2), text, fill='#CCCCCC', font=font)
            draw.text((x, y), text, fill=primary_color, font=font)
            
        elif style == 'Gradient':
            # Simple gradient effect
            for i in range(len(text)):
                char = text[i]
                char_x = x + (text_width * i // len(text))
                color_ratio = i / max(1, len(text) - 1)
                # Blend colors
                r1, g1, b1 = tuple(int(primary_color[i:i+2], 16) for i in (1, 3, 5))
                r2, g2, b2 = tuple(int(accent_color[i:i+2], 16) for i in (1, 3, 5))
                r = int(r1 + (r2 - r1) * color_ratio)
                g = int(g1 + (g2 - g1) * color_ratio)
                b = int(b1 + (b2 - b1) * color_ratio)
                char_color = f'#{r:02x}{g:02x}{b:02x}'
                draw.text((char_x, y), char, fill=char_color, font=font)
                
        elif style == 'Outlined':
            # Outline effect
            for dx in [-1, 0, 1]:
                for dy in [-1, 0, 1]:
                    if dx != 0 or dy != 0:
                        draw.text((x+dx, y+dy), text, fill=accent_color, font=font)
            draw.text((x, y), text, fill=primary_color, font=font)
        
        return img
    
    def generate_icon_logo(self, text, icon_type, color_scheme):
        img = Image.new('RGB', (400, 200), 'white')
        draw = ImageDraw.Draw(img)
        
        colors = self.colors[color_scheme]
        primary_color = colors[0]
        accent_color = colors[1] if len(colors) > 1 else colors[0]
        
        # Draw icon based on type
        if icon_type == 'Circle':
            draw.ellipse([50, 50, 150, 150], fill=primary_color)
            draw.ellipse([60, 60, 140, 140], fill=accent_color)
            
        elif icon_type == 'Square':
            draw.rectangle([50, 50, 150, 150], fill=primary_color)
            draw.rectangle([60, 60, 140, 140], fill=accent_color)
            
        elif icon_type == 'Diamond':
            points = [(100, 50), (150, 100), (100, 150), (50, 100)]
            draw.polygon(points, fill=primary_color)
            points = [(100, 60), (140, 100), (100, 140), (60, 100)]
            draw.polygon(points, fill=accent_color)
            
        elif icon_type == 'Star':
            # Simple star shape
            points = [(100, 50), (110, 80), (140, 80), (120, 100), 
                     (130, 130), (100, 115), (70, 130), (80, 100), (60, 80), (90, 80)]
            draw.polygon(points, fill=primary_color)
        
        # Add text
        try:
            font = ImageFont.truetype("arial.ttf", 24)
        except:
            font = ImageFont.load_default()
            
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_x = (400 - text_width) // 2
        draw.text((text_x, 160), text, fill=primary_color, font=font)
        
        return img

def main():
    st.set_page_config(page_title="AI Logo Designer", page_icon="🎨", layout="wide")
    
    st.title("🎨 AI Logo Designer")
    st.markdown("### Professional Logo Generator - High Quality Results")
    
    designer = LogoDesigner()
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.header("Design Settings")
        
        # Input fields
        company_name = st.text_input("Company/Brand Name", placeholder="Enter your brand name")
        
        logo_type = st.selectbox("Logo Type", ["Text Logo", "Icon + Text"])
        
        if logo_type == "Text Logo":
            style = st.selectbox("Style", ["Minimalist", "Bold", "Gradient", "Outlined"])
        else:
            icon_type = st.selectbox("Icon Type", ["Circle", "Square", "Diamond", "Star"])
        
        color_scheme = st.selectbox("Color Scheme", ["Professional", "Modern", "Creative", "Corporate"])
        
        generate_btn = st.button("🚀 Generate Logo", type="primary")
    
    with col2:
        st.header("Generated Logo")
        
        if generate_btn and company_name:
            with st.spinner("Creating your professional logo..."):
                if logo_type == "Text Logo":
                    logo_img = designer.generate_text_logo(company_name, style, color_scheme)
                else:
                    logo_img = designer.generate_icon_logo(company_name, icon_type, color_scheme)
                
                st.image(logo_img, caption=f"Logo for {company_name}")
                
                # Download button
                buf = io.BytesIO()
                logo_img.save(buf, format='PNG')
                buf.seek(0)
                
                st.download_button(
                    label="📥 Download Logo (PNG)",
                    data=buf.getvalue(),
                    file_name=f"{company_name.replace(' ', '_')}_logo.png",
                    mime="image/png"
                )
                
                # Generate multiple variations
                st.subheader("More Variations")
                variations_col1, variations_col2, variations_col3 = st.columns(3)
                
                schemes = ["Professional", "Modern", "Creative"]
                for i, scheme in enumerate(schemes):
                    if logo_type == "Text Logo":
                        var_img = designer.generate_text_logo(company_name, style, scheme)
                    else:
                        var_img = designer.generate_icon_logo(company_name, icon_type, scheme)
                    
                    if i == 0:
                        variations_col1.image(var_img, caption=f"{scheme} Style")
                    elif i == 1:
                        variations_col2.image(var_img, caption=f"{scheme} Style")
                    else:
                        variations_col3.image(var_img, caption=f"{scheme} Style")
        
        elif generate_btn and not company_name:
            st.warning("⚠️ Please enter your company/brand name first!")
        
        else:
            st.info("👆 Enter your brand details and click 'Generate Logo' to create professional logos")
    
    # Features section
    st.markdown("---")
    st.header("✨ Features")
    
    feature_col1, feature_col2, feature_col3, feature_col4 = st.columns(4)
    
    with feature_col1:
        st.markdown("**🎯 Professional Quality**")
        st.write("High-resolution logos suitable for business use")
    
    with feature_col2:
        st.markdown("**🎨 Multiple Styles**")
        st.write("Various design styles and color schemes")
    
    with feature_col3:
        st.markdown("**⚡ Instant Generation**")
        st.write("Get your logo in seconds, not hours")
    
    with feature_col4:
        st.markdown("**📥 Easy Download**")
        st.write("Download in PNG format ready to use")

if __name__ == "__main__":
    main()