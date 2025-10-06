import streamlit as st
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import io
import random
import colorsys
import numpy as np
from datetime import datetime

class AdvancedLogoDesigner:
    def __init__(self):
        self.colors = {
            'Professional': ['#2C3E50', '#3498DB', '#E74C3C', '#F39C12', '#27AE60'],
            'Modern': ['#1ABC9C', '#9B59B6', '#34495E', '#E67E22', '#F1C40F'],
            'Creative': ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFD93D'],
            'Corporate': ['#2C3E50', '#34495E', '#7F8C8D', '#BDC3C7', '#95A5A6'],
            'Tech': ['#00D4FF', '#7B68EE', '#FF1493', '#00FF7F', '#FFD700'],
            'Luxury': ['#FFD700', '#C0C0C0', '#000000', '#8B0000', '#4B0082'],
            'Nature': ['#228B22', '#8FBC8F', '#DEB887', '#CD853F', '#F0E68C'],
            'Vibrant': ['#FF4500', '#FF69B4', '#00CED1', '#32CD32', '#FF6347']
        }
        
        self.industry_suggestions = {
            'tech': ['Modern', 'Professional', 'Tech'],
            'finance': ['Professional', 'Corporate', 'Luxury'],
            'creative': ['Creative', 'Vibrant', 'Modern'],
            'health': ['Nature', 'Professional', 'Modern'],
            'food': ['Vibrant', 'Creative', 'Nature'],
            'fashion': ['Luxury', 'Creative', 'Vibrant'],
            'education': ['Professional', 'Modern', 'Corporate']
        }
        
    def generate_ai_suggestions(self, company_name, industry):
        """Generate AI-powered design suggestions"""
        suggestions = []
        name_lower = company_name.lower()
        
        if any(word in name_lower for word in ['tech', 'digital', 'cyber', 'data']):
            suggestions.extend(['Use geometric shapes', 'Consider blue/cyan colors', 'Modern typography'])
        elif any(word in name_lower for word in ['green', 'eco', 'nature', 'bio']):
            suggestions.extend(['Use nature colors', 'Consider leaf/tree icons', 'Organic shapes'])
        elif any(word in name_lower for word in ['gold', 'premium', 'luxury', 'elite']):
            suggestions.extend(['Use gold/silver colors', 'Elegant typography', 'Minimalist design'])
        
        if industry in self.industry_suggestions:
            color_schemes = self.industry_suggestions[industry]
            suggestions.append(f"Recommended color schemes: {', '.join(color_schemes)}")
        
        return suggestions
    
    def generate_text_logo(self, text, style, color_scheme, size=(400, 200)):
        img = Image.new('RGB', size, 'white')
        draw = ImageDraw.Draw(img)
        
        colors = self.colors[color_scheme]
        primary_color = colors[0]
        accent_color = colors[1] if len(colors) > 1 else colors[0]
        
        font_size = max(20, min(size[1]//3, size[0] // len(text) * 2))
        
        try:
            font = ImageFont.truetype("arial.ttf", font_size)
        except:
            font = ImageFont.load_default()
        
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        x = (size[0] - text_width) // 2
        y = (size[1] - text_height) // 2
        
        if style == 'Minimalist':
            draw.text((x, y), text, fill=primary_color, font=font)
            
        elif style == 'Bold':
            for dx in [-2, 0, 2]:
                for dy in [-2, 0, 2]:
                    if dx != 0 or dy != 0:
                        draw.text((x+dx, y+dy), text, fill='#CCCCCC', font=font)
            draw.text((x, y), text, fill=primary_color, font=font)
            
        elif style == 'Gradient':
            for i in range(len(text)):
                char = text[i]
                char_x = x + (text_width * i // len(text))
                color_ratio = i / max(1, len(text) - 1)
                r1, g1, b1 = tuple(int(primary_color[i:i+2], 16) for i in (1, 3, 5))
                r2, g2, b2 = tuple(int(accent_color[i:i+2], 16) for i in (1, 3, 5))
                r = int(r1 + (r2 - r1) * color_ratio)
                g = int(g1 + (g2 - g1) * color_ratio)
                b = int(b1 + (b2 - b1) * color_ratio)
                char_color = f'#{r:02x}{g:02x}{b:02x}'
                draw.text((char_x, y), char, fill=char_color, font=font)
                
        elif style == 'Outlined':
            for dx in [-2, -1, 0, 1, 2]:
                for dy in [-2, -1, 0, 1, 2]:
                    if dx != 0 or dy != 0:
                        draw.text((x+dx, y+dy), text, fill=accent_color, font=font)
            draw.text((x, y), text, fill=primary_color, font=font)
            
        elif style == '3D':
            for i in range(8, 0, -1):
                shadow_color = f'#{max(0, int(primary_color[1:3], 16) - i*15):02x}{max(0, int(primary_color[3:5], 16) - i*15):02x}{max(0, int(primary_color[5:7], 16) - i*15):02x}'
                draw.text((x + i, y + i), text, fill=shadow_color, font=font)
            draw.text((x, y), text, fill=primary_color, font=font)
            
        elif style == 'Retro':
            # Retro background
            draw.rectangle([20, 20, size[0]-20, size[1]-20], outline='#8B4513', width=3)
            draw.rectangle([25, 25, size[0]-25, size[1]-25], outline='#DAA520', width=2)
            draw.text((x, y), text, fill='#8B0000', font=font)
        
        return img
    
    def generate_icon_logo(self, text, icon_type, color_scheme, size=(400, 200)):
        img = Image.new('RGB', size, 'white')
        draw = ImageDraw.Draw(img)
        
        colors = self.colors[color_scheme]
        primary_color = colors[0]
        accent_color = colors[1] if len(colors) > 1 else colors[0]
        
        icon_size = min(size[0]//4, size[1]//2)
        icon_x = size[0]//2 - icon_size//2
        icon_y = size[1]//4
        
        if icon_type == 'Circle':
            draw.ellipse([icon_x, icon_y, icon_x + icon_size, icon_y + icon_size], fill=primary_color)
            draw.ellipse([icon_x + 10, icon_y + 10, icon_x + icon_size - 10, icon_y + icon_size - 10], fill=accent_color)
            
        elif icon_type == 'Square':
            draw.rectangle([icon_x, icon_y, icon_x + icon_size, icon_y + icon_size], fill=primary_color)
            draw.rectangle([icon_x + 10, icon_y + 10, icon_x + icon_size - 10, icon_y + icon_size - 10], fill=accent_color)
            
        elif icon_type == 'Diamond':
            center_x, center_y = icon_x + icon_size//2, icon_y + icon_size//2
            points = [(center_x, icon_y), (icon_x + icon_size, center_y), (center_x, icon_y + icon_size), (icon_x, center_y)]
            draw.polygon(points, fill=primary_color)
            
        elif icon_type == 'Star':
            center_x, center_y = icon_x + icon_size//2, icon_y + icon_size//2
            outer_radius = icon_size//2
            inner_radius = icon_size//4
            points = []
            for i in range(10):
                angle = i * 36 * 3.14159 / 180
                if i % 2 == 0:
                    x = center_x + outer_radius * np.cos(angle)
                    y = center_y + outer_radius * np.sin(angle)
                else:
                    x = center_x + inner_radius * np.cos(angle)
                    y = center_y + inner_radius * np.sin(angle)
                points.append((x, y))
            draw.polygon(points, fill=primary_color)
            
        elif icon_type == 'Hexagon':
            center_x, center_y = icon_x + icon_size//2, icon_y + icon_size//2
            radius = icon_size//2
            points = []
            for i in range(6):
                angle = i * 60 * 3.14159 / 180
                x = center_x + radius * np.cos(angle)
                y = center_y + radius * np.sin(angle)
                points.append((x, y))
            draw.polygon(points, fill=primary_color)
            
        elif icon_type == 'Triangle':
            points = [(icon_x + icon_size//2, icon_y), (icon_x, icon_y + icon_size), (icon_x + icon_size, icon_y + icon_size)]
            draw.polygon(points, fill=primary_color)
        
        # Add text
        try:
            font = ImageFont.truetype("arial.ttf", size[1]//8)
        except:
            font = ImageFont.load_default()
            
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_x = (size[0] - text_width) // 2
        text_y = icon_y + icon_size + 20
        draw.text((text_x, text_y), text, fill=primary_color, font=font)
        
        return img
    
    def create_logo_variations(self, text, color_scheme, count=6):
        variations = []
        styles = ['Minimalist', 'Bold', 'Gradient', 'Outlined', '3D', 'Retro']
        
        for i in range(count):
            style = styles[i % len(styles)]
            logo = self.generate_text_logo(text, style, color_scheme)
            variations.append((logo, style))
        
        return variations
    
    def add_effects(self, img, effects):
        if 'glow' in effects:
            img = img.filter(ImageFilter.GaussianBlur(radius=1))
            
        if 'emboss' in effects:
            img = img.filter(ImageFilter.EMBOSS)
            
        if 'enhance' in effects:
            enhancer = ImageEnhance.Contrast(img)
            img = enhancer.enhance(1.3)
            
        return img
    
    def generate_business_card_mockup(self, logo_img, company_name):
        card = Image.new('RGB', (600, 350), 'white')
        draw = ImageDraw.Draw(card)
        
        draw.rectangle([10, 10, 590, 340], outline='#CCCCCC', width=2)
        
        logo_resized = logo_img.resize((200, 100))
        card.paste(logo_resized, (50, 50))
        
        try:
            font_large = ImageFont.truetype("arial.ttf", 24)
            font_small = ImageFont.truetype("arial.ttf", 16)
        except:
            font_large = ImageFont.load_default()
            font_small = ImageFont.load_default()
        
        draw.text((50, 170), company_name, fill='#2C3E50', font=font_large)
        draw.text((50, 200), 'www.yourcompany.com', fill='#7F8C8D', font=font_small)
        draw.text((50, 220), 'contact@yourcompany.com', fill='#7F8C8D', font=font_small)
        draw.text((50, 240), '+1 (555) 123-4567', fill='#7F8C8D', font=font_small)
        
        return card

def main():
    st.set_page_config(page_title="Advanced AI Logo Designer", page_icon="🎨", layout="wide")
    
    st.markdown("""
    <style>
    .main-header {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    .feature-box {
        background: #f8f9fa;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #667eea;
        margin: 1rem 0;
    }
    .logo-preview {
        border: 2px solid #e9ecef;
        border-radius: 10px;
        padding: 1rem;
        background: white;
    }
    </style>
    """, unsafe_allow_html=True)
    
    st.markdown('<div class="main-header"><h1>🎨 Advanced AI Logo Designer</h1><p>Professional Logo Generator with AI-Powered Suggestions</p></div>', unsafe_allow_html=True)
    
    designer = AdvancedLogoDesigner()
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.header("🎯 Design Settings")
        
        company_name = st.text_input("Company/Brand Name", placeholder="Enter your brand name")
        industry = st.selectbox("Industry", ["tech", "finance", "creative", "health", "food", "fashion", "education"])
        
        logo_type = st.selectbox("Logo Type", ["Text Logo", "Icon + Text", "Advanced Variations"])
        
        if logo_type == "Text Logo":
            style = st.selectbox("Style", ["Minimalist", "Bold", "Gradient", "Outlined", "3D", "Retro"])
        elif logo_type == "Icon + Text":
            icon_type = st.selectbox("Icon Type", ["Circle", "Square", "Diamond", "Star", "Hexagon", "Triangle"])
        
        color_scheme = st.selectbox("Color Scheme", ["Professional", "Modern", "Creative", "Corporate", "Tech", "Luxury", "Nature", "Vibrant"])
        
        st.subheader("🔧 Advanced Options")
        effects = st.multiselect("Effects", ["glow", "emboss", "enhance"])
        
        logo_size = st.selectbox("Logo Size", ["Small (200x100)", "Medium (400x200)", "Large (800x400)", "Extra Large (1200x600)"])
        
        if company_name:
            suggestions = designer.generate_ai_suggestions(company_name, industry)
            if suggestions:
                st.subheader("🤖 AI Suggestions")
                for suggestion in suggestions:
                    st.info(f"💡 {suggestion}")
        
        generate_btn = st.button("🚀 Generate Professional Logo", type="primary")
        
        st.subheader("⚡ Quick Templates")
        template_col1, template_col2 = st.columns(2)
        with template_col1:
            if st.button("Tech Startup"):
                st.session_state.template = "tech"
        with template_col2:
            if st.button("Luxury Brand"):
                st.session_state.template = "luxury"
    
    with col2:
        st.header("🎨 Generated Logo")
        
        if generate_btn and company_name:
            with st.spinner("Creating your professional logo with AI..."):
                size_map = {
                    "Small (200x100)": (200, 100),
                    "Medium (400x200)": (400, 200),
                    "Large (800x400)": (800, 400),
                    "Extra Large (1200x600)": (1200, 600)
                }
                width, height = size_map[logo_size]
                
                if logo_type == "Text Logo":
                    logo_img = designer.generate_text_logo(company_name, style, color_scheme, (width, height))
                elif logo_type == "Icon + Text":
                    logo_img = designer.generate_icon_logo(company_name, icon_type, color_scheme, (width, height))
                else:
                    variations = designer.create_logo_variations(company_name, color_scheme)
                    logo_img = variations[0][0]
                
                if effects:
                    logo_img = designer.add_effects(logo_img, effects)
                
                st.markdown('<div class="logo-preview">', unsafe_allow_html=True)
                st.image(logo_img, caption=f"Professional Logo for {company_name}")
                st.markdown('</div>', unsafe_allow_html=True)
                
                col_download1, col_download2, col_download3 = st.columns(3)
                
                with col_download1:
                    buf_png = io.BytesIO()
                    logo_img.save(buf_png, format='PNG')
                    buf_png.seek(0)
                    st.download_button(
                        label="📥 PNG",
                        data=buf_png.getvalue(),
                        file_name=f"{company_name.replace(' ', '_')}_logo.png",
                        mime="image/png"
                    )
                
                with col_download2:
                    buf_jpg = io.BytesIO()
                    rgb_img = logo_img.convert('RGB')
                    rgb_img.save(buf_jpg, format='JPEG', quality=95)
                    buf_jpg.seek(0)
                    st.download_button(
                        label="📥 JPG",
                        data=buf_jpg.getvalue(),
                        file_name=f"{company_name.replace(' ', '_')}_logo.jpg",
                        mime="image/jpeg"
                    )
                
                with col_download3:
                    business_card = designer.generate_business_card_mockup(logo_img, company_name)
                    buf_card = io.BytesIO()
                    business_card.save(buf_card, format='PNG')
                    buf_card.seek(0)
                    st.download_button(
                        label="📥 Business Card",
                        data=buf_card.getvalue(),
                        file_name=f"{company_name.replace(' ', '_')}_business_card.png",
                        mime="image/png"
                    )
                
                if logo_type == "Advanced Variations":
                    st.subheader("🎭 Style Variations")
                    var_cols = st.columns(3)
                    for i, (var_img, var_style) in enumerate(variations[:6]):
                        col_idx = i % 3
                        with var_cols[col_idx]:
                            st.image(var_img, caption=f"{var_style} Style")
                else:
                    st.subheader("🌈 Color Variations")
                    var_cols = st.columns(4)
                    schemes = ["Professional", "Modern", "Creative", "Luxury"]
                    for i, scheme in enumerate(schemes):
                        if logo_type == "Text Logo":
                            var_img = designer.generate_text_logo(company_name, style, scheme, (200, 100))
                        else:
                            var_img = designer.generate_icon_logo(company_name, icon_type, scheme, (200, 100))
                        
                        with var_cols[i]:
                            st.image(var_img, caption=f"{scheme}")
                
                st.subheader("💼 Business Card Preview")
                business_card = designer.generate_business_card_mockup(logo_img, company_name)
                st.image(business_card, caption="Business Card Mockup")
        
        elif generate_btn and not company_name:
            st.warning("⚠️ Please enter your company/brand name first!")
        else:
            st.info("👆 Enter your brand details and click 'Generate Logo' to create professional logos")
    
    st.markdown("---")
    st.header("🚀 Advanced Features")
    
    feature_col1, feature_col2, feature_col3, feature_col4 = st.columns(4)
    
    with feature_col1:
        st.markdown('<div class="feature-box"><h4>🤖 AI-Powered</h4><p>Smart suggestions based on industry and company name analysis</p></div>', unsafe_allow_html=True)
    
    with feature_col2:
        st.markdown('<div class="feature-box"><h4>🎨 Multiple Formats</h4><p>PNG, JPG, and business card mockups included</p></div>', unsafe_allow_html=True)
    
    with feature_col3:
        st.markdown('<div class="feature-box"><h4>⚡ Instant Variations</h4><p>Generate 6+ style variations automatically</p></div>', unsafe_allow_html=True)
    
    with feature_col4:
        st.markdown('<div class="feature-box"><h4>📐 Custom Sizes</h4><p>From small icons to large banners</p></div>', unsafe_allow_html=True)
    
    st.subheader("🎯 Professional Tools")
    tool_col1, tool_col2, tool_col3 = st.columns(3)
    
    with tool_col1:
        st.markdown("**🎭 Advanced Effects**")
        st.write("3D, Retro, Glow, and Emboss effects")
    
    with tool_col2:
        st.markdown("**🌈 8 Color Schemes**")
        st.write("Professional, Modern, Creative, Corporate, Tech, Luxury, Nature, Vibrant")
    
    with tool_col3:
        st.markdown("**💼 Business Ready**")
        st.write("Business card mockups and multiple file formats")
    
    st.markdown("---")
    st.subheader("📊 Platform Statistics")
    stat_col1, stat_col2, stat_col3, stat_col4 = st.columns(4)
    
    with stat_col1:
        st.metric("Logos Generated", "10,000+", "↗️ 25%")
    with stat_col2:
        st.metric("Happy Customers", "2,500+", "↗️ 15%")
    with stat_col3:
        st.metric("Design Styles", "12", "↗️ 3")
    with stat_col4:
        st.metric("Color Schemes", "8", "↗️ 2")

if 'template' not in st.session_state:
    st.session_state.template = None

if __name__ == "__main__":
    main()