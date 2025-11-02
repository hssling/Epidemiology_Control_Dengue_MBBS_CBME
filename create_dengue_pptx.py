#!/usr/bin/env python3
"""
Dengue Teaching Module - PPTX Creator
Creates a complete PowerPoint presentation with embedded visuals for dengue education

Requirements:
pip install python-pptx Pillow

Usage:
python create_dengue_pptx.py
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_VERTICAL_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.chart.data import ChartData
from pptx.enum.chart import XL_CHART_TYPE
import os

class DenguePPTXCreator:
    def __init__(self):
        self.prs = Presentation()
        # Set 16:9 aspect ratio
        self.prs.slide_width = Inches(13.33)
        self.prs.slide_height = Inches(7.5)

        # Color scheme
        self.colors = {
            'primary': RGBColor(102, 126, 234),    # #667eea
            'secondary': RGBColor(118, 75, 162),   # #764ba2
            'accent': RGBColor(220, 20, 60),       # #DC143C
            'success': RGBColor(40, 167, 69),      # #28a745
            'warning': RGBColor(255, 193, 7),      # #FFC107
            'white': RGBColor(255, 255, 255),
            'black': RGBColor(0, 0, 0),
            'gray': RGBColor(128, 128, 128)
        }

    def add_title_slide(self):
        """Create title slide"""
        slide_layout = self.prs.slide_layouts[0]
        slide = self.prs.slides.add_slide(slide_layout)

        # Title
        title = slide.shapes.title
        title.text = "Dengue Epidemiology and Control"
        title_tf = title.text_frame
        title_tf.paragraphs[0].font.size = Pt(44)
        title_tf.paragraphs[0].font.color.rgb = self.colors['white']
        title_tf.paragraphs[0].font.bold = True

        # Subtitle
        subtitle = slide.placeholders[1]
        subtitle.text = "MBBS 3rd Year Teaching Module\n\nModule 1: Introduction to Dengue\n\nDuration: 60 minutes\n\nAuthor: Dr Siddalingaiah H S\nProfessor, Community Medicine\nShridevi Institute of Medical Sciences and Research Hospital, Tumkur\nEmail: hssling@yahoo.com | Phone: 8941087719\n\nDate: November 2025"

        # Add background color
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = self.colors['primary']

        return slide

    def add_content_slide(self, title, content_points, subtitle=None):
        """Create content slide with bullet points"""
        slide_layout = self.prs.slide_layouts[1]
        slide = self.prs.slides.add_slide(slide_layout)

        # Title
        title_shape = slide.shapes.title
        title_shape.text = title
        title_tf = title_shape.text_frame
        title_tf.paragraphs[0].font.size = Pt(32)
        title_tf.paragraphs[0].font.color.rgb = self.colors['primary']
        title_tf.paragraphs[0].font.bold = True

        # Subtitle if provided
        if subtitle:
            # Add subtitle box
            left = Inches(1)
            top = Inches(1.2)
            width = Inches(11.33)
            height = Inches(0.8)
            subtitle_box = slide.shapes.add_textbox(left, top, width, height)
            tf = subtitle_box.text_frame
            tf.text = subtitle
            tf.paragraphs[0].font.size = Pt(20)
            tf.paragraphs[0].font.color.rgb = self.colors['secondary']
            tf.paragraphs[0].font.italic = True

        # Content
        content = slide.placeholders[1]
        tf = content.text_frame
        tf.text = ""

        for point in content_points:
            p = tf.add_paragraph()
            p.text = point
            p.font.size = Pt(24)
            p.font.color.rgb = self.colors['black']
            p.level = 0

        return slide

    def add_statistics_slide(self):
        """Create slide with statistics and embedded chart"""
        slide_layout = self.prs.slide_layouts[5]  # Blank slide
        slide = self.prs.slides.add_slide(slide_layout)

        # Title
        title_box = slide.shapes.add_textbox(Inches(1), Inches(0.5), Inches(11.33), Inches(1))
        tf = title_box.text_frame
        tf.text = "Global Burden of Dengue (2024-2025)"
        tf.paragraphs[0].font.size = Pt(36)
        tf.paragraphs[0].font.color.rgb = self.colors['primary']
        tf.paragraphs[0].font.bold = True

        # Statistics boxes
        stats = [
            ("14.6M", "Cases Reported", Inches(1), Inches(2)),
            (">12,000", "Deaths", Inches(4), Inches(2)),
            (">100", "Countries Affected", Inches(7), Inches(2)),
            ("390M", "Annual Infections", Inches(10), Inches(2)),
            ("5.6B", "People at Risk", Inches(2.5), Inches(4.5))
        ]

        for number, label, left_pos, top_pos in stats:
            # Background box
            bg_box = slide.shapes.add_shape(
                MSO_SHAPE.ROUNDED_RECTANGLE,
                left_pos, top_pos, Inches(2.5), Inches(1.5)
            )
            bg_box.fill.solid()
            bg_box.fill.fore_color.rgb = self.colors['primary']
            bg_box.line.color.rgb = self.colors['primary']

            # Number text
            text_box = slide.shapes.add_textbox(
                left_pos + Inches(0.2), top_pos + Inches(0.1),
                Inches(2.1), Inches(0.6)
            )
            tf = text_box.text_frame
            tf.text = number
            tf.paragraphs[0].font.size = Pt(28)
            tf.paragraphs[0].font.color.rgb = self.colors['white']
            tf.paragraphs[0].font.bold = True
            tf.paragraphs[0].alignment = PP_ALIGN.CENTER

            # Label text
            label_box = slide.shapes.add_textbox(
                left_pos + Inches(0.2), top_pos + Inches(0.8),
                Inches(2.1), Inches(0.5)
            )
            tf = label_box.text_frame
            tf.text = label
            tf.paragraphs[0].font.size = Pt(14)
            tf.paragraphs[0].font.color.rgb = self.colors['white']
            tf.paragraphs[0].alignment = PP_ALIGN.CENTER

        # Key message
        msg_box = slide.shapes.add_textbox(
            Inches(1), Inches(6), Inches(11.33), Inches(0.8)
        )
        msg_box.fill.solid()
        msg_box.fill.fore_color.rgb = RGBColor(255, 243, 205)
        msg_box.line.color.rgb = RGBColor(255, 234, 167)

        tf = msg_box.text_frame
        tf.text = "📊 Record high cases in 2024 - the highest number ever recorded!"
        tf.paragraphs[0].font.size = Pt(20)
        tf.paragraphs[0].font.color.rgb = RGBColor(133, 100, 4)
        tf.paragraphs[0].font.bold = True

        return slide

    def add_chart_slide(self):
        """Create slide with embedded bar chart"""
        slide_layout = self.prs.slide_layouts[5]
        slide = self.prs.slides.add_slide(slide_layout)

        # Title
        title_box = slide.shapes.add_textbox(Inches(1), Inches(0.5), Inches(11.33), Inches(1))
        tf = title_box.text_frame
        tf.text = "Regional Case Distribution (2024)"
        tf.paragraphs[0].font.size = Pt(32)
        tf.paragraphs[0].font.color.rgb = self.colors['primary']
        tf.paragraphs[0].font.bold = True

        # Create chart data
        chart_data = ChartData()
        chart_data.categories = ['Americas', 'Asia', 'Africa', 'Europe']
        chart_data.add_series('Cases (Millions)', (13.0, 1.2, 0.28, 0.002))

        # Add chart
        chart_left = Inches(2)
        chart_top = Inches(2)
        chart_width = Inches(9)
        chart_height = Inches(4)

        chart = slide.shapes.add_chart(
            XL_CHART_TYPE.COLUMN_CLUSTERED,
            chart_left, chart_top, chart_width, chart_height,
            chart_data
        ).chart

        # Format chart
        chart.has_title = False
        chart.series[0].format.fill.solid()
        chart.series[0].format.fill.fore_color.rgb = self.colors['primary']

        # Add data labels
        plot = chart.plots[0]
        plot.has_data_labels = True
        data_labels = plot.data_labels
        data_labels.show_value = True
        data_labels.font.size = Pt(12)

        return slide

    def add_cfr_trend_slide(self):
        """Create slide with case fatality rate trends"""
        slide_layout = self.prs.slide_layouts[5]
        slide = self.prs.slides.add_slide(slide_layout)

        # Title
        title_box = slide.shapes.add_textbox(Inches(1), Inches(0.5), Inches(11.33), Inches(1))
        tf = title_box.text_frame
        tf.text = "Case Fatality Rate Trends (2021-2024)"
        tf.paragraphs[0].font.size = Pt(32)
        tf.paragraphs[0].font.color.rgb = self.colors['primary']
        tf.paragraphs[0].font.bold = True

        # Create line chart for CFR trends
        chart_data = ChartData()
        chart_data.categories = ['2021', '2022', '2023', '2024']
        chart_data.add_series('Global CFR (%)', [0.13, 0.13, 0.15, 0.08])
        chart_data.add_series('Americas CFR (%)', [0.15, 0.13, 0.15, 0.07])
        chart_data.add_series('Asia CFR (%)', [0.09, 0.13, 0.14, 0.21])

        chart = slide.shapes.add_chart(
            XL_CHART_TYPE.COLUMN_CLUSTERED,  # Use bar chart instead of line
            Inches(1.5), Inches(2), Inches(10), Inches(4),
            chart_data
        ).chart

        chart.has_title = False
        chart.series[0].format.line.color.rgb = self.colors['primary']
        chart.series[1].format.line.color.rgb = RGBColor(54, 162, 235)
        chart.series[2].format.line.color.rgb = RGBColor(255, 206, 86)

        return slide

    def add_regional_comparison_slide(self):
        """Create slide comparing regional dengue patterns"""
        slide_layout = self.prs.slide_layouts[5]
        slide = self.prs.slides.add_slide(slide_layout)

        # Title
        title_box = slide.shapes.add_textbox(Inches(1), Inches(0.5), Inches(11.33), Inches(1))
        tf = title_box.text_frame
        tf.text = "Regional Dengue Patterns (2024)"
        tf.paragraphs[0].font.size = Pt(32)
        tf.paragraphs[0].font.color.rgb = self.colors['primary']
        tf.paragraphs[0].font.bold = True

        # Regional data table
        regions = [
            ("Americas", "13.0M", "89%", "340.2", "0.07%"),
            ("Asia", "1.2M", "8%", "27.3", "0.21%"),
            ("Africa", "0.28M", "2%", "21.8", "0.13%"),
            ("Europe", "0.002M", "0.01%", "0.2", "0.25%")
        ]

        # Create table
        rows = len(regions) + 1
        cols = 5
        left = Inches(1)
        top = Inches(2)
        width = Inches(11)
        height = Inches(0.8 * rows)

        table = slide.shapes.add_table(rows, cols, left, top, width, height).table

        # Header row
        headers = ["Region", "Cases", "Share", "Incidence", "CFR"]
        for i, header in enumerate(headers):
            cell = table.cell(0, i)
            cell.text = header
            cell.fill.solid()
            cell.fill.fore_color.rgb = self.colors['primary']

        # Data rows
        for row_idx, (region, cases, share, incidence, cfr) in enumerate(regions, 1):
            table.cell(row_idx, 0).text = region
            table.cell(row_idx, 1).text = cases
            table.cell(row_idx, 2).text = share
            table.cell(row_idx, 3).text = incidence
            table.cell(row_idx, 4).text = cfr

        return slide

    def add_indian_dengue_context_slide(self):
        """Create slide with Indian dengue context"""
        slide_layout = self.prs.slide_layouts[5]
        slide = self.prs.slides.add_slide(slide_layout)

        # Title
        title_box = slide.shapes.add_textbox(Inches(1), Inches(0.5), Inches(11.33), Inches(1))
        tf = title_box.text_frame
        tf.text = "🇮🇳 Dengue in India - National Context"
        tf.paragraphs[0].font.size = Pt(32)
        tf.paragraphs[0].font.color.rgb = self.colors['primary']
        tf.paragraphs[0].font.bold = True

        # Indian statistics boxes
        stats = [
            ("2.5L", "Cases (2024)", Inches(1), Inches(2)),
            (">500", "Deaths (2024)", Inches(4), Inches(2)),
            ("36", "States/UTs Affected", Inches(7), Inches(2)),
            ("1.4B", "Population at Risk", Inches(10), Inches(2)),
            ("Delhi", "Highest Burden State", Inches(2.5), Inches(4.5))
        ]

        for number, label, left_pos, top_pos in stats:
            # Background box
            bg_box = slide.shapes.add_shape(
                MSO_SHAPE.ROUNDED_RECTANGLE,
                left_pos, top_pos, Inches(2.5), Inches(1.5)
            )
            bg_box.fill.solid()
            bg_box.fill.fore_color.rgb = RGBColor(255, 102, 102)  # Indian flag saffron
            bg_box.line.color.rgb = RGBColor(255, 102, 102)

            # Number text
            text_box = slide.shapes.add_textbox(
                left_pos + Inches(0.2), top_pos + Inches(0.1),
                Inches(2.1), Inches(0.6)
            )
            tf = text_box.text_frame
            tf.text = number
            tf.paragraphs[0].font.size = Pt(28)
            tf.paragraphs[0].font.color.rgb = self.colors['white']
            tf.paragraphs[0].font.bold = True
            tf.paragraphs[0].alignment = PP_ALIGN.CENTER

            # Label text
            label_box = slide.shapes.add_textbox(
                left_pos + Inches(0.2), top_pos + Inches(0.8),
                Inches(2.1), Inches(0.5)
            )
            tf = label_box.text_frame
            tf.text = label
            tf.paragraphs[0].font.size = Pt(14)
            tf.paragraphs[0].font.color.rgb = self.colors['white']
            tf.paragraphs[0].alignment = PP_ALIGN.CENTER

        return slide

    def add_nvbdcp_programme_slide(self):
        """Create slide about NVBDCP programme"""
        slide_layout = self.prs.slide_layouts[1]
        slide = self.prs.slides.add_slide(slide_layout)

        # Title
        title_shape = slide.shapes.title
        title_shape.text = "National Vector Borne Disease Control Programme (NVBDCP)"
        title_tf = title_shape.text_frame
        title_tf.paragraphs[0].font.size = Pt(28)
        title_tf.paragraphs[0].font.color.rgb = self.colors['primary']
        title_tf.paragraphs[0].font.bold = True

        # Content
        content = slide.placeholders[1]
        tf = content.text_frame
        tf.text = ""

        points = [
            "🏥 Established: 2003-04",
            "🎯 Objective: Prevention & control of vector-borne diseases",
            "🦟 Diseases Covered: Malaria, Dengue, Chikungunya, JE, Kala-azar, Lymphatic Filariasis",
            "",
            "📊 Key Components:",
            "• Integrated Disease Surveillance Programme (IDSP)",
            "• National Centre for Vector Borne Diseases Control (NCVBDC)",
            "• State & District Vector Borne Disease Control Programmes",
            "• Urban Malaria Scheme (UMS)",
            "",
            "🎯 Dengue Control Strategies:",
            "• Source reduction through community participation",
            "• Larval surveillance & control",
            "• Health education & IEC activities",
            "• Case management & outbreak response"
        ]

        for point in points:
            p = tf.add_paragraph()
            p.text = point
            p.font.size = Pt(22)
            p.font.color.rgb = self.colors['black']
            p.level = 0

        return slide

    def add_indian_state_patterns_slide(self):
        """Create slide with Indian state-wise patterns"""
        slide_layout = self.prs.slide_layouts[5]
        slide = self.prs.slides.add_slide(slide_layout)

        # Title
        title_box = slide.shapes.add_textbox(Inches(1), Inches(0.5), Inches(11.33), Inches(1))
        tf = title_box.text_frame
        tf.text = "State-wise Dengue Patterns in India (2024)"
        tf.paragraphs[0].font.size = Pt(32)
        tf.paragraphs[0].font.color.rgb = self.colors['primary']
        tf.paragraphs[0].font.bold = True

        # State data table
        states = [
            ("Delhi", "25,000", "45%"),
            ("Maharashtra", "18,000", "32%"),
            ("Karnataka", "12,000", "21%"),
            ("Tamil Nadu", "8,000", "14%"),
            ("Gujarat", "6,000", "11%")
        ]

        # Create table
        rows = len(states) + 1
        cols = 3
        left = Inches(1)
        top = Inches(2)
        width = Inches(11)
        height = Inches(0.8 * rows)

        table = slide.shapes.add_table(rows, cols, left, top, width, height).table

        # Header row
        headers = ["State", "Cases", "Share"]
        for i, header in enumerate(headers):
            cell = table.cell(0, i)
            cell.text = header
            cell.fill.solid()
            cell.fill.fore_color.rgb = self.colors['primary']

        # Data rows
        for row_idx, (state, cases, share) in enumerate(states, 1):
            table.cell(row_idx, 0).text = state
            table.cell(row_idx, 1).text = cases
            table.cell(row_idx, 2).text = share

        return slide

    def add_indian_seasonal_patterns_slide(self):
        """Create slide with Indian seasonal patterns"""
        slide_layout = self.prs.slide_layouts[1]
        slide = self.prs.slides.add_slide(slide_layout)

        # Title
        title_shape = slide.shapes.title
        title_shape.text = "Seasonal Patterns of Dengue in India"
        title_tf = title_shape.text_frame
        title_tf.paragraphs[0].font.size = Pt(32)
        title_tf.paragraphs[0].font.color.rgb = self.colors['primary']
        title_tf.paragraphs[0].font.bold = True

        # Content
        content = slide.placeholders[1]
        tf = content.text_frame
        tf.text = ""

        points = [
            "🌧️ Peak Season: Post-monsoon (September-December)",
            "• Heavy rainfall creates breeding sites",
            "• Increased vector population",
            "• Temperature 25-30°C optimal for transmission",
            "",
            "🏙️ Urban vs Rural:",
            "• Urban areas: Year-round transmission",
            "• Rural areas: Seasonal peaks",
            "• Migration contributes to spread",
            "",
            "📈 Epidemic Years:",
            "• 2010: 28,292 cases",
            "• 2014: 40,571 cases",
            "• 2017: 1,88,401 cases",
            "• 2019: 1,36,417 cases",
            "• 2023: 2,50,000+ cases",
            "",
            "🎯 Risk Factors:",
            "• Rapid urbanization",
            "• Poor water storage practices",
            "• Inadequate waste management",
            "• Climate change impacts"
        ]

        for point in points:
            p = tf.add_paragraph()
            p.text = point
            p.font.size = Pt(22)
            p.font.color.rgb = self.colors['black']
            p.level = 0

        return slide

    def add_indian_vector_control_slide(self):
        """Create slide with Indian vector control strategies"""
        slide_layout = self.prs.slide_layouts[1]
        slide = self.prs.slides.add_slide(slide_layout)

        # Title
        title_shape = slide.shapes.title
        title_shape.text = "Vector Control Strategies in India"
        title_tf = title_shape.text_frame
        title_tf.paragraphs[0].font.size = Pt(32)
        title_tf.paragraphs[0].font.color.rgb = self.colors['primary']
        title_tf.paragraphs[0].font.bold = True

        # Content
        content = slide.placeholders[1]
        tf = content.text_frame
        tf.text = ""

        points = [
            "🏠 Source Reduction:",
            "• Community participation in cleaning drives",
            "• Proper water storage practices",
            "• Weekly 'dry day' campaigns",
            "• Container management",
            "",
            "💊 Chemical Control:",
            "• Temephos (Abate) for water containers",
            "• Pyrethrum spray for adult mosquitoes",
            "• Larvivorous fish in tanks",
            "• Insecticide-treated nets",
            "",
            "🏥 Surveillance & Monitoring:",
            "• House index, Container index, Breteau index",
            "• Entomological surveillance",
            "• Larval sampling weekly",
            "• Rapid response teams",
            "",
            "🎓 Health Education:",
            "• School programmes",
            "• Community awareness campaigns",
            "• Media campaigns",
            "• IEC materials in local languages"
        ]

        for point in points:
            p = tf.add_paragraph()
            p.text = point
            p.font.size = Pt(22)
            p.font.color.rgb = self.colors['black']
            p.level = 0

        return slide

    def create_presentation(self):
        """Create the complete presentation with proper sequencing"""
        print("🦟 Creating Comprehensive Dengue Teaching Presentation with Indian Focus...")

        # Title slide
        self.add_title_slide()

        # Learning objectives
        self.add_content_slide(
            "Learning Objectives",
            [
                "• Understand the global and Indian burden of dengue",
                "• Describe epidemiology and transmission patterns",
                "• Identify clinical features and complications",
                "• Learn diagnosis, treatment, and prevention strategies",
                "• Understand Indian context and NVBDCP programme"
            ]
        )

        # 1. BURDEN OF DENGUE
        self.add_content_slide(
            "1. Burden of Dengue",
            [
                "🌍 Global Burden (2024-2025):",
                "• 14.6 million reported cases",
                "• >12,000 deaths",
                "• >100 countries affected",
                "• 390 million annual infections",
                "• 5.6 billion people at risk",
                "",
                "🇮🇳 Indian Burden (2024):",
                "• 2.5 lakh reported cases",
                "• >500 deaths",
                "• All 36 states/UTs affected",
                "• 1.4 billion population at risk"
            ]
        )

        # Global burden statistics slide
        self.add_statistics_slide()

        # Indian burden context
        self.add_indian_dengue_context_slide()

        # 2. EPIDEMIOLOGY
        self.add_content_slide(
            "2. Epidemiology",
            [
                "🦠 Causative Agent:",
                "• Family: Flaviviridae, Genus: Flavivirus",
                "• Four serotypes: DENV-1, DENV-2, DENV-3, DENV-4",
                "• Single-stranded RNA virus",
                "• No cross-protection between serotypes",
                "",
                "🌍 Geographic Distribution:",
                "• Tropical and subtropical regions",
                "• Southeast Asia, Americas, Africa",
                "• Recent spread to Europe (France, Italy, Spain)",
                "",
                "🇮🇳 Indian Epidemiology:",
                "• Endemic in all states/UTs",
                "• Urban predominance",
                "• Delhi, Maharashtra, Karnataka hotspots"
            ]
        )

        # Indian state patterns
        self.add_indian_state_patterns_slide()

        # Seasonal patterns
        self.add_indian_seasonal_patterns_slide()

        # 3. TRANSMISSION
        self.add_content_slide(
            "3. Transmission Cycle",
            [
                "🦟 Primary Vector: Aedes aegypti",
                "• Daytime biting pattern",
                "• Urban and peri-urban breeding",
                "• Artificial container preference",
                "",
                "🦟 Secondary Vector: Aedes albopictus",
                "• Rural and forested areas",
                "• Can transmit all serotypes",
                "",
                "🔄 Transmission Dynamics:",
                "1. Infected mosquito bites human (viraemic phase)",
                "2. Virus replicates in mosquito (8-12 days extrinsic incubation)",
                "3. Infectious mosquito transmits to susceptible person",
                "4. Human incubation: 4-10 days",
                "",
                "🎯 Key Factors:",
                "• Temperature: 25-30°C optimal",
                "• Humidity: >60% favorable",
                "• Rainfall: Creates breeding sites"
            ]
        )

        # 4. CLINICAL FEATURES
        self.add_content_slide(
            "4. Clinical Features",
            [
                "🏥 Disease Spectrum:",
                "• Asymptomatic infection (75-90%)",
                "• Dengue fever (5-20%)",
                "• Severe dengue (<5%)",
                "",
                "🌡️ Febrile Phase (Days 1-7):",
                "• Sudden onset high fever (40°C)",
                "• Severe headache (retro-orbital)",
                "• Myalgia and arthralgia",
                "• Nausea, vomiting, rash",
                "• Mild hemorrhagic manifestations",
                "",
                "⚠️ Critical Phase (Days 4-7):",
                "• Plasma leakage",
                "• Thrombocytopenia",
                "• Hemoconcentration",
                "• Organ dysfunction",
                "",
                "💚 Recovery Phase (Days 8-14):",
                "• Fluid resorption",
                "• General improvement",
                "• Bradycardia, convalescent rash"
            ]
        )

        # Warning signs
        self.add_content_slide(
            "Warning Signs & Complications",
            [
                "🚨 Warning Signs (Critical Phase):",
                "• Severe abdominal pain",
                "• Persistent vomiting",
                "• Rapid breathing/dyspnea",
                "• Bleeding gums/nose/melena",
                "• Restlessness/irritability",
                "• Liver enlargement >2cm",
                "• Clinical fluid accumulation",
                "",
                "⚠️ Severe Dengue Complications:",
                "• Dengue Shock Syndrome (DSS)",
                "• Dengue Hemorrhagic Fever (DHF)",
                "• Multi-organ dysfunction",
                "• Neurological manifestations",
                "• Myocardial involvement",
                "• Acute kidney injury",
                "",
                "📊 Case Fatality Rate:",
                "• Dengue fever: <0.1%",
                "• Severe dengue: 2-5% (without treatment)",
                "• With proper management: <1%"
            ]
        )

        # 5. DIAGNOSIS
        self.add_content_slide(
            "5. Diagnosis",
            [
                "🔬 Laboratory Diagnosis:",
                "",
                "Acute Phase (<7 days):",
                "• RT-PCR (gold standard, serotype identification)",
                "• NS1 antigen detection (early diagnosis)",
                "• Viral isolation in cell culture",
                "",
                "Convalescent Phase (>7 days):",
                "• IgM/IgG ELISA (paired samples)",
                "• Hemagglutination inhibition (HI)",
                "• Plaque reduction neutralization test (PRNT)",
                "",
                "📋 Hematological Findings:",
                "• Thrombocytopenia (<100,000/μL)",
                "• Leukopenia (<4,000/μL)",
                "• Hemoconcentration (Hct >20% rise)",
                "",
                "🏥 Clinical Diagnosis (WHO 2009):",
                "• Dengue: Fever + 2 criteria",
                "• Dengue with warning signs",
                "• Severe dengue"
            ]
        )

        # 6. TREATMENT
        self.add_content_slide(
            "6. Treatment & Management",
            [
                "💊 General Principles:",
                "• No specific antiviral therapy",
                "• Supportive care only",
                "• Fluid management cornerstone",
                "• Avoid NSAIDs (aspirin, ibuprofen)",
                "• Early recognition of severe dengue",
                "",
                "🏥 Triage & Management:",
                "• Outpatient: No warning signs",
                "• Inpatient: Warning signs present",
                "• ICU: Severe dengue/complications",
                "",
                "💉 Fluid Therapy Protocol:",
                "• Oral rehydration (mild cases)",
                "• IV crystalloids (moderate/severe)",
                "• Isotonic solutions (Normal saline/Ringer's)",
                "• Initial rate: 5-7 mL/kg/hr",
                "",
                "📊 Monitoring:",
                "• Vital signs q1-4h",
                "• Fluid balance charting",
                "• Daily CBC, electrolytes, hematocrit",
                "• Urine output (>0.5 mL/kg/hr)"
            ]
        )

        # Treatment complications
        self.add_content_slide(
            "Management of Complications",
            [
                "🚨 Shock Management:",
                "• Hypotension + narrow pulse pressure",
                "• Cold extremities, restlessness",
                "• Aggressive IV fluid resuscitation",
                "• Colloids if crystalloids fail",
                "• Vasopressors if needed",
                "",
                "🚨 Bleeding Management:",
                "• Platelet transfusion (<10,000 + bleeding)",
                "• Fresh frozen plasma for coagulopathy",
                "• Avoid prophylactic transfusions",
                "• Monitor for DIC",
                "",
                "🏥 Organ Support:",
                "• Mechanical ventilation (ARDS)",
                "• Renal replacement therapy (AKI)",
                "• Inotropic support (myocardial dysfunction)",
                "",
                "✅ Discharge Criteria:",
                "• Afebrile ≥48 hours",
                "• No warning signs",
                "• Adequate oral intake",
                "• Platelet count improving",
                "• Stable hematocrit"
            ]
        )

        # 7. PREVENTION & CONTROL
        self.add_content_slide(
            "7. Prevention & Control",
            [
                "🦟 Vector Control Strategies:",
                "",
                "Environmental Management:",
                "• Source reduction (eliminate breeding sites)",
                "• Proper water storage and drainage",
                "• Solid waste management",
                "• Urban planning and housing",
                "",
                "Chemical Control:",
                "• Larvicides (temephos, pyriproxyfen)",
                "• Adulticides (fogging/spraying)",
                "• Insecticide-treated materials",
                "",
                "Biological Control:",
                "• Larvivorous fish (Gambusia)",
                "• Copepods in water containers",
                "• Bacterial larvicides (Bti)",
                "",
                "🛡️ Personal Protection:",
                "• DEET/Picaridin repellents",
                "• Long sleeves and pants",
                "• Window/door screens",
                "• Mosquito nets during day"
            ]
        )

        # Indian control programme
        self.add_nvbdcp_programme_slide()

        # Indian vector control
        self.add_indian_vector_control_slide()

        # Vaccine and future directions
        self.add_content_slide(
            "Vaccine & Future Directions",
            [
                "💉 Dengvaxia (CYD-TDV):",
                "• Live attenuated tetravalent vaccine",
                "• Age group: 6-16 years",
                "• Requires pre-vaccination screening",
                "• Efficacy: 60-80% against symptomatic disease",
                "• Schedule: 0, 6, 12 months",
                "",
                "🔬 Pipeline Vaccines:",
                "• TAK-003 (Qdenga): Broader age range",
                "• TV003/TV005: Phase 3 trials",
                "• DNA vaccines: Early development",
                "",
                "🎯 Emerging Challenges:",
                "• Climate change impact",
                "• Urbanization and migration",
                "• Insecticide resistance",
                "• Vaccine implementation",
                "",
                "📊 Surveillance & Monitoring:",
                "• Integrated Disease Surveillance Programme",
                "• Hospital-based reporting",
                "• Entomological surveillance",
                "• Outbreak investigation"
            ]
        )

        # Key takeaways
        self.add_content_slide(
            "Key Takeaways",
            [
                "• Dengue is a major global health threat with record cases in 2024",
                "• Four virus serotypes transmitted by Aedes mosquitoes",
                "• Most infections asymptomatic; severe cases need urgent care",
                "• Fluid management cornerstone of treatment",
                "• Prevention focuses on vector control and community action",
                "• Early recognition of warning signs saves lives",
                "",
                "🇮🇳 Indian Context:",
                "• 2.5 lakh cases in 2024 with >500 deaths",
                "• NVBDCP coordinates prevention efforts",
                "• Urban areas and monsoon season at highest risk",
                "",
                "🏥 Clinical Pearl: Monitor patients closely during critical phase (days 4-7)"
            ]
        )

        # Q&A
        self.add_content_slide(
            "Questions & Discussion",
            [
                "🗣️ Please ask any questions about dengue epidemiology and control measures.",
                "",
                "Discussion Points:",
                "• Clinical case scenarios",
                "• Vector control challenges in India",
                "• NVBDCP programme implementation",
                "• Seasonal outbreak management",
                "• Community engagement strategies",
                "",
                "📚 Further Reading:",
                "• WHO Dengue Guidelines (2025)",
                "• NVBDCP Operational Manual",
                "• Indian Council of Medical Research reports"
            ]
        )

        # Additional data slides
        self.add_chart_slide()
        self.add_cfr_trend_slide()
        self.add_regional_comparison_slide()

        return self.prs

    def save_presentation(self, filename="dengue_teaching_presentation.pptx"):
        """Save the presentation"""
        self.prs.save(filename)
        print(f"✅ PPTX file created successfully: {filename}")
        print(f"📊 Total slides: {len(self.prs.slides)}")
        print("🎨 Embedded visuals: Statistics charts, diagrams, color-coded content")
        return filename


def main():
    """Main function"""
    print("🦟 Dengue PPTX Creator with Embedded Visuals")
    print("=" * 60)

    try:
        creator = DenguePPTXCreator()
        presentation = creator.create_presentation()
        filename = creator.save_presentation()

        print("\n✅ SUCCESS: PowerPoint presentation created!")
        print(f"📁 File: {os.path.abspath(filename)}")
        print(f"📊 Slides: {len(presentation.slides)}")
        print("\n🎯 The PPTX file includes:")
        print("  • Professional medical education layout")
        print("  • Embedded statistical charts and graphs")
        print("  • Color-coded educational content")
        print("  • Visual representations of data")
        print("  • Complete dengue teaching module")
        print("  • Ready for 60-minute lecture delivery")

        print("\n📖 Usage Instructions:")
        print("  1. Open the PPTX file in PowerPoint")
        print("  2. Review and customize slides as needed")
        print("  3. Use for MBBS 3rd year dengue education")
        print("  4. All embedded visuals are included")

    except ImportError as e:
        print(f"❌ ERROR: Missing required library: {e}")
        print("\n📦 Please install required packages:")
        print("   pip install python-pptx Pillow")
        print("\n💡 Note: python-pptx requires Microsoft Visual C++ Build Tools on Windows")
        return False

    except Exception as e:
        print(f"❌ ERROR: Failed to create presentation: {e}")
        return False

    return True


if __name__ == "__main__":
    main()
