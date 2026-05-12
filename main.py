import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from datetime import datetime

st.set_page_config(
    page_title="Dubai Real Estate: The Complete Journey | 1960-2040",
    page_icon="🏙️",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;700;900&family=Inter:wght@300;400;500;600;700&family=Space+Grotesk:wght@300;400;500;600;700&display=swap');
    .stApp { background: linear-gradient(135deg, #0a0a0a 0%, #1a1a2e 25%, #16213e 50%, #0f3460 75%, #1a1a2e 100%); background-attachment: fixed; }
    h1 { font-family: 'Playfair Display', serif !important; font-size: 3.5rem !important; font-weight: 900 !important; background: linear-gradient(90deg, #FFD700, #FFA500, #FF6347, #FFD700); background-size: 300% 300%; -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text; animation: gradientShift 5s ease infinite; }
    h2 { font-family: 'Playfair Display', serif !important; font-size: 2.2rem !important; font-weight: 700 !important; color: #FFD700 !important; border-bottom: 2px solid rgba(255,215,0,0.3); padding-bottom: 10px; margin-top: 30px !important; }
    h3 { font-family: 'Space Grotesk', sans-serif !important; font-size: 1.5rem !important; font-weight: 600 !important; color: #FFA500 !important; }
    p, li, div { font-family: 'Inter', sans-serif !important; color: #e0e0e0 !important; line-height: 1.6 !important; }
    @keyframes gradientShift { 0% { background-position: 0% 50%; } 50% { background-position: 100% 50%; } 100% { background-position: 0% 50%; } }
    @keyframes slideIn { from { opacity: 0; transform: translateX(-30px); } to { opacity: 1; transform: translateX(0); } }
    .metric-card { background: linear-gradient(135deg, rgba(255,215,0,0.08), rgba(255,165,0,0.03)); border: 1px solid rgba(255,215,0,0.25); border-radius: 20px; padding: 25px; margin: 15px 0; backdrop-filter: blur(15px); transition: all 0.4s ease; position: relative; overflow: hidden; }
    .metric-card:hover { transform: translateY(-8px) scale(1.02); box-shadow: 0 20px 40px rgba(255,215,0,0.15); border-color: rgba(255,215,0,0.5); }
    .metric-value { font-family: 'Space Grotesk', sans-serif !important; font-size: 2.5rem !important; font-weight: 700 !important; color: #FFD700 !important; text-shadow: 0 0 20px rgba(255,215,0,0.3); }
    .metric-label { font-family: 'Inter', sans-serif !important; font-size: 0.9rem !important; color: #a0a0a0 !important; text-transform: uppercase; letter-spacing: 2px; }
    .timeline-container { position: relative; padding-left: 30px; }
    .timeline-container::before { content: ''; position: absolute; left: 8px; top: 0; bottom: 0; width: 3px; background: linear-gradient(to bottom, #FFD700, #FFA500, #FF6347); border-radius: 3px; }
    .timeline-item { position: relative; padding: 20px 25px; margin: 20px 0; background: rgba(255,255,255,0.03); border-radius: 15px; border: 1px solid rgba(255,255,255,0.05); transition: all 0.3s ease; animation: slideIn 0.6s ease forwards; }
    .timeline-item:hover { background: rgba(255,215,0,0.05); border-color: rgba(255,215,0,0.2); transform: translateX(10px); }
    .timeline-item::before { content: ''; position: absolute; left: -26px; top: 28px; width: 16px; height: 16px; background: #FFD700; border-radius: 50%; box-shadow: 0 0 15px rgba(255,215,0,0.6); border: 3px solid #1a1a2e; }
    .timeline-year { font-family: 'Space Grotesk', sans-serif !important; font-size: 1.3rem !important; font-weight: 700 !important; color: #FFD700 !important; }
    .timeline-title { font-family: 'Playfair Display', serif !important; font-size: 1.2rem !important; font-weight: 700 !important; color: #FFA500 !important; margin: 5px 0 !important; }
    .info-box { background: linear-gradient(135deg, rgba(255,255,255,0.03), rgba(255,255,255,0.01)); border-radius: 15px; padding: 20px; margin: 15px 0; border: 1px solid rgba(255,255,255,0.08); transition: all 0.3s ease; }
    .info-box:hover { border-color: rgba(255,215,0,0.3); box-shadow: 0 5px 20px rgba(0,0,0,0.3); }
    .highlight-text { color: #FFD700; font-weight: 600; text-shadow: 0 0 10px rgba(255,215,0,0.2); }
    .section-divider { height: 3px; background: linear-gradient(90deg, transparent, #FFD700, #FFA500, #FFD700, transparent); margin: 50px 0; border-radius: 3px; }
    .stTabs [data-baseweb="tab-list"] { gap: 15px; background: rgba(0,0,0,0.2); padding: 10px; border-radius: 15px; }
    .stTabs [data-baseweb="tab"] { background: rgba(255,215,0,0.08); border-radius: 12px; padding: 12px 25px; color: #FFD700 !important; font-weight: 600 !important; font-family: 'Space Grotesk', sans-serif !important; border: 1px solid rgba(255,215,0,0.15); transition: all 0.3s ease; }
    .stTabs [data-baseweb="tab"]:hover { background: rgba(255,215,0,0.15); transform: translateY(-2px); }
    .stTabs [aria-selected="true"] { background: linear-gradient(135deg, rgba(255,215,0,0.25), rgba(255,165,0,0.15)) !important; border-color: rgba(255,215,0,0.4) !important; box-shadow: 0 5px 15px rgba(255,215,0,0.2); }
    .stButton>button { background: linear-gradient(135deg, #FFD700, #FFA500, #FF6347); color: #000 !important; font-weight: 700 !important; font-family: 'Space Grotesk', sans-serif !important; border: none; border-radius: 12px; padding: 12px 35px; font-size: 1rem; transition: all 0.3s ease; text-transform: uppercase; letter-spacing: 1px; }
    .stButton>button:hover { transform: scale(1.05) translateY(-2px); box-shadow: 0 10px 30px rgba(255,215,0,0.4); }
    .feature-card { background: linear-gradient(135deg, rgba(255,215,0,0.05), rgba(255,165,0,0.02)); border: 1px solid rgba(255,215,0,0.15); border-radius: 20px; padding: 25px; transition: all 0.4s ease; position: relative; overflow: hidden; }
    .feature-card:hover { transform: translateY(-5px); box-shadow: 0 15px 35px rgba(255,215,0,0.1); border-color: rgba(255,215,0,0.4); }
    .badge-gold { display: inline-block; padding: 4px 12px; border-radius: 20px; font-size: 0.75rem; font-weight: 600; text-transform: uppercase; letter-spacing: 1px; background: rgba(255,215,0,0.15); color: #FFD700; border: 1px solid rgba(255,215,0,0.3); }
    .badge-green { display: inline-block; padding: 4px 12px; border-radius: 20px; font-size: 0.75rem; font-weight: 600; text-transform: uppercase; letter-spacing: 1px; background: rgba(50,205,50,0.15); color: #32CD32; border: 1px solid rgba(50,205,50,0.3); }
    .badge-red { display: inline-block; padding: 4px 12px; border-radius: 20px; font-size: 0.75rem; font-weight: 600; text-transform: uppercase; letter-spacing: 1px; background: rgba(220,20,60,0.15); color: #DC143C; border: 1px solid rgba(220,20,60,0.3); }
    ::-webkit-scrollbar { width: 12px; }
    ::-webkit-scrollbar-track { background: #0a0a0a; }
    ::-webkit-scrollbar-thumb { background: linear-gradient(to bottom, #FFD700, #FFA500); border-radius: 6px; border: 2px solid #0a0a0a; }
</style>
""", unsafe_allow_html=True)

# ============================================================
# DATA DEFINITIONS
# ============================================================

# Historical timeline data
timeline_data = [
    {"year": "Pre-1960s", "title": "The Pearl Diving Era", "desc": "Dubai's economy centered on pearl diving, fishing, and maritime trade along the Dubai Creek. The settlement was a modest trading post with no formal property market. The Bani Yas tribe, led by the Maktoum family, established Dubai as a fishing village in 1833. Pearl exports were the primary revenue source until the 1930s when Japanese cultured pearls devastated the industry.", "icon": "🐚", "impact": "Foundation"},
    {"year": "1966", "title": "Oil Discovery & First Modernization", "desc": "The discovery of oil in 1966 marked Dubai's first major economic transformation. The first apartment building, Al Ghurair Centre, was constructed. The Maktoum Bridge connected Deira and Bur Dubai. Early urban development focused on basic housing and commercial infrastructure. Oil revenue funded critical infrastructure but Sheikh Rashid bin Saeed Al Maktoum wisely diversified, knowing reserves were limited compared to Abu Dhabi.", "icon": "🛢️", "impact": "Transformational"},
    {"year": "1970s", "title": "Dubai Land Department Founded", "desc": "The Dubai Land Department (DLD) was established as the regulatory authority for property registration. Early development concentrated in Deira and Bur Dubai. The Jebel Ali Port construction began in 1979, positioning Dubai as a trade hub. The population was approximately 100,000. Property ownership was restricted to UAE nationals and limited GCC citizens.", "icon": "🏛️", "impact": "Institutional"},
    {"year": "1997", "title": "Emaar Properties: The Game Changer", "desc": "Mohamed Alabbar founded Emaar Properties on June 16, 1997, with government backing and strategic land grants. Emaar pioneered the master-planned, mixed-use community concept — integrating residential, retail, and leisure. The Dubai Marina project was planned for 120,000+ residents. In 1999, Emirates Hills launched, introducing freehold property for expatriates and triggering significant international investment for the first time.", "icon": "🏗️", "impact": "Revolutionary"},
    {"year": "2002", "title": "The Freehold Decree", "desc": "On May 13, 2002, Crown Prince Sheikh Mohammed bin Rashid Al Maktoum issued the revolutionary decree allowing foreigners (non-GCC nationals) to acquire freehold property in designated areas for the first time in UAE history. This single policy transformed Dubai from a regional trading city into a global investment hotspot overnight. Areas like Dubai Marina, Emirates Hills, and The Springs became available to international buyers.", "icon": "📜", "impact": "Revolutionary"},
    {"year": "2003-2006", "title": "The Mega-Project Era", "desc": "The freehold law unleashed unprecedented construction. Palm Jumeirah (world's largest man-made island) launched in 2001 and completed 2008. Downtown Dubai ($20 billion flagship with Burj Khalifa) began. Dubai Marina became the world's largest man-made marina. Business Bay was planned as the central business district. Law No. 7 of 2006 codified property ownership, establishing DLD as the sole registration authority and introducing mandatory escrow accounts.", "icon": "🏙️", "impact": "Explosive Growth"},
    {"year": "2008", "title": "The Global Financial Crisis", "desc": "The global financial crisis hit Dubai's property market severely. Property values plummeted 50-60% from their peak. Thousands of units went unsold. Major projects were halted, including parts of The World Islands. Developers faced severe liquidity crises. Nakheel's debt restructuring became a focal point. However, this crisis became the catalyst for the market's greatest transformation — regulatory reform.", "icon": "📉", "impact": "Crisis & Reform"},
    {"year": "2009-2012", "title": "Regulatory Rebirth & Recovery", "desc": "Rather than collapsing, Dubai used the crisis to build structural protections: Mandatory escrow accounts (buyer funds only for their specific project), RERA (Real Estate Regulatory Agency) for oversight, mortgage caps preventing speculative lending, and DLD transparency measures. By 2012, the market began recovering with improved regulation and growing international confidence. The Dubai Metro (2009) connected key districts.", "icon": "⚖️", "impact": "Structural Reform"},
    {"year": "2013-2019", "title": "Steady Growth & Expo 2020", "desc": "Dubai won the Expo 2020 bid in 2013, triggering massive infrastructure investment. The metro network expanded to connect key districts. Tourism grew exponentially — Dubai emerged as a global tourism hub with 16.7 million visitors by 2019. Population reached 3.3 million. Property prices climbed steadily through the mid-2010s, though the market remained more disciplined than pre-2008. Off-plan sales regulations tightened further.", "icon": "📈", "impact": "Sustainable Growth"},
    {"year": "2020", "title": "COVID-19 Pandemic Shock", "desc": "UAE GDP contracted approximately 8.7% — one of the sharpest economic contractions in recent history. Yet Dubai's property market showed remarkable resilience with only moderate price declines compared to global peers. The government's proactive response — open borders, high safety standards, remote worker visas — positioned Dubai uniquely. The pandemic paradoxically accelerated Dubai's emergence as a global safe haven.", "icon": "😷", "impact": "Resilience Test"},
    {"year": "2021-2023", "title": "The Post-Pandemic Boom", "desc": "Dubai's property market entered its strongest growth phase in decades. Property prices surged 60-75% during 2021-2025. Golden Visa expansion (10-year residency for AED 2M+ investments) drove massive demand. Remote worker and retiree visas attracted global talent. Zero tax environment (no income, capital gains, or property tax) became increasingly attractive. Safe haven status amid geopolitical uncertainty (Russia-Ukraine, etc.) brought unprecedented capital inflows.", "icon": "🚀", "impact": "Historic Boom"},
    {"year": "2024-2025", "title": "Record-Breaking Performance", "desc": "H1 2025 saw 94,000+ residential sales transactions (up 23% YoY) with values exceeding AED 262.7 billion. Total 2025 transaction value reached AED 541.5 billion. Population crossed 4 million. Dubai's residential real estate market valued at approximately $36.32 billion (2024), projected to reach $52.32 billion by 2030 (5.1% CAGR). Average price reached AED 1,858/sq ft. Foreign buyers hold 70%+ of off-plan market share.", "icon": "🏆", "impact": "All-Time High"},
    {"year": "2025-2030", "title": "Tokenization & Digital Revolution", "desc": "March 2025: DLD launched the Real Estate Tokenization Project on XRP Ledger — first in Middle East. Fractional ownership from AED 2,000 ($545). Official Property Token Ownership Certificates from DLD. Projected to reach AED 60 billion (7% of market) by 2033. This democratizes real estate investment globally, allowing 24/7 trading of property fractions with instant settlement.", "icon": "🔗", "impact": "Disruptive Innovation"},
    {"year": "2030-2040", "title": "D33 Vision & 2040 Master Plan", "desc": "Dubai Economic Agenda D33 targets doubling the economy by 2033 with AED 650 billion in FDI. Dubai 2040 Urban Master Plan dedicates 60% of city land to green spaces, 17,000 new affordable housing units, and 20-Minute City design (80% residents within walkable distance of daily needs). Population target: 5 million by 2030, 7 million by 2040. Commercial land expanding to 168 km². The real estate sector will be the primary engine of this transformation.", "icon": "🔮", "impact": "Future Vision"},
]

# Price history data
price_history = {
    "Year": [2002, 2004, 2006, 2008, 2010, 2012, 2014, 2016, 2018, 2020, 2022, 2024, 2025, 2026],
    "Avg_Price_AED_sqft": [250, 450, 850, 1200, 550, 700, 950, 800, 750, 720, 1100, 1711, 1858, 1937],
    "Transactions": [5000, 12000, 25000, 35000, 15000, 22000, 28000, 26000, 24000, 22000, 38000, 65000, 94000, 105000],
    "Market_Cap_Billion": [5, 12, 25, 35, 15, 20, 28, 24, 22, 20, 32, 36, 42, 48],
    "GDP_Billion": [35, 45, 65, 82, 75, 90, 105, 100, 108, 99, 115, 130, 142, 155]
}

# Developer market share 2025
developers_2025 = {
    "Developer": ["Emaar Properties", "Binghatti", "Azizi Developments", "The First Group", 
                  "Damac Properties", "Sobha Realty", "Ellington Properties", 
                  "Danube Properties", "MAG Property Development", "Others"],
    "Sales_Volume_Units": [7318, 4093, 2633, 2529, 2113, 1800, 1500, 1400, 1200, 15000],
    "Market_Share_Pct": [8.5, 4.8, 3.1, 2.9, 2.5, 2.1, 1.8, 1.6, 1.4, 71.3],
    "Avg_Unit_Price_AED": [3200000, 1800000, 1200000, 1500000, 2100000, 
                           2800000, 1900000, 900000, 1100000, 1400000],
    "Flagship_Project": ["Downtown Dubai", "Bugatti Residences", "Azizi Venice", 
                         "The One JLT", "Damac Hills", "Sobha Hartland", 
                         "Ellington House", "Dreamz", "MAG City", "Various"]
}

# Foreign investor breakdown
investors = {
    "Nationality": ["India", "United Kingdom", "China", "Saudi Arabia", "Russia", 
                     "Pakistan", "Egypt", "Lebanon", "Jordan", "USA", "Canada", "Others"],
    "Market_Share_Pct": [22, 17, 14, 11, 9, 5, 4, 3, 2, 2, 1, 10],
    "Investment_Value_Billion": [9.2, 7.1, 5.8, 4.6, 3.8, 2.1, 1.7, 1.3, 0.8, 0.8, 0.4, 4.2],
    "Preferred_Areas": [
        "Dubai Marina, Downtown, Business Bay, JVC",
        "Palm Jumeirah, Emirates Hills, Dubai Hills",
        "Business Bay, Dubai Creek Harbour, Downtown",
        "Downtown, Palm Jumeirah, Dubai Hills",
        "Luxury communities, Branded residences, Palm",
        "JVC, International City, Al Nahda, Deira",
        "Downtown, Business Bay, Dubai Marina",
        "Downtown, DIFC, Business Bay",
        "JVC, Arjan, Dubai Sports City",
        "Downtown, Palm Jumeirah, Dubai Hills",
        "Dubai Hills, Arabian Ranches, MBR City",
        "Various across all districts"
    ],
    "Avg_Investment_AED": [2800000, 4500000, 3200000, 3800000, 5200000, 
                           950000, 2100000, 2800000, 1200000, 3500000, 2800000, 1800000]
}

# Rental yield comparison
yield_comparison = {
    "City": ["Dubai", "London", "New York", "Singapore", "Hong Kong", "Sydney", "Toronto", "Mumbai", "Berlin", "Paris"],
    "Gross_Yield_Pct": [6.8, 3.2, 4.0, 3.0, 2.5, 3.5, 4.2, 3.8, 3.2, 2.8],
    "Income_Tax_Pct": [0, 40, 32, 22, 17, 45, 33, 30, 42, 45],
    "Capital_Gains_Tax_Pct": [0, 28, 20, 18, 15, 45, 27, 20, 25, 34],
    "Property_Tax_Pct": [0, 0.5, 1.2, 0.3, 0.5, 0.3, 0.7, 0, 0.5, 0.8],
    "Net_Yield_Estimate": [6.8, 1.5, 2.0, 1.8, 1.5, 1.2, 2.0, 2.0, 1.5, 1.2],
    "Currency": ["AED", "GBP", "USD", "SGD", "HKD", "AUD", "CAD", "INR", "EUR", "EUR"]
}

# District performance 2025
districts = {
    "District": ["Palm Jumeirah", "Downtown Dubai", "Dubai Marina", "Business Bay", "JBR",
                 "Emirates Hills", "JVC", "Dubai Hills Estate", "Dubai Creek Harbour", 
                 "Dubai South", "Al Furjan", "Arjan", "Meydan", "Bluewaters Island", "City Walk",
                 "Dubai Silicon Oasis", "Al Barsha", "Mirdif", "Arabian Ranches", "Damac Hills"],
    "Avg_Price_AED_sqft": [3500, 2800, 2200, 2000, 1900, 4500, 1200, 1800, 1600, 1100, 
                            1300, 1150, 1400, 3200, 2500, 950, 1350, 1100, 1600, 1250],
    "Yield_Pct": [5.5, 5.8, 6.2, 6.5, 6.0, 4.5, 7.5, 6.8, 7.0, 8.0, 
                  7.8, 8.2, 7.2, 5.0, 5.5, 8.5, 7.0, 7.5, 6.0, 7.8],
    "Growth_2024_2025_Pct": [8, 12, 15, 18, 10, 6, 22, 20, 25, 30, 
                              18, 20, 15, 10, 12, 15, 12, 10, 8, 20],
    "Property_Type": ["Villa/Luxury", "Mixed-Use", "Mixed-Use", "Apartment/Office", "Apartment",
                      "Villa Estate", "Mixed-Use", "Mixed-Use", "Mixed-Use", "Mixed-Use",
                      "Villa/Townhouse", "Apartment", "Mixed-Use", "Apartment/Luxury", "Mixed-Use",
                      "Apartment", "Mixed-Use", "Villa", "Villa", "Mixed-Use"],
    "Completion_Status": ["Mature", "Mature", "Mature", "Mature", "Mature",
                          "Mature", "Developing", "Developing", "Developing", "Early Stage",
                          "Mature", "Developing", "Developing", "Mature", "Mature",
                          "Mature", "Mature", "Mature", "Mature", "Developing"],
    "Metro_Access": ["No", "Yes", "Yes", "Yes", "Yes",
                     "No", "Planned", "Planned", "Planned", "Planned",
                     "No", "No", "No", "No", "No",
                     "No", "Yes", "No", "No", "No"]
}

# Future projections
projections = {
    "Year": [2025, 2026, 2027, 2028, 2029, 2030, 2031, 2032, 2033, 2035, 2040],
    "Population_Million": [4.0, 4.3, 4.5, 4.7, 4.9, 5.0, 5.2, 5.4, 5.6, 6.0, 7.0],
    "Market_Size_Billion_USD": [42, 46, 50, 54, 58, 62, 67, 72, 78, 88, 120],
    "Tokenized_Real_Estate_Billion": [2, 5, 10, 18, 28, 40, 50, 55, 60, 75, 100],
    "New_Units_Thousands": [50, 55, 60, 65, 70, 75, 80, 85, 90, 100, 120],
    "Avg_Price_AED_sqft": [1858, 1950, 2050, 2150, 2250, 2350, 2450, 2550, 2650, 2850, 3500],
    "FDI_Billion": [35, 40, 45, 50, 55, 60, 65, 70, 75, 85, 110],
    "Tourism_Million": [18, 19, 20, 22, 24, 25, 27, 29, 30, 33, 40]
}

# Tokenization details
tokenization = {
    "Feature": [
        "Minimum Investment", "Blockchain Platform", "Ownership Certificate", 
        "Transaction Speed", "Global Accessibility", "Fractional Ownership Units",
        "Regulatory Framework", "Market Size Target 2033", "Smart Contract Automation",
        "Secondary Market Trading", "KYC/AML Compliance", "DLD Integration"
    ],
    "Details": [
        "AED 2,000 ($545) - democratized access",
        "XRP Ledger - enterprise-grade blockchain",
        "Official DLD Property Token Ownership Certificate",
        "Instant settlement (vs 30-90 days traditional)",
        "24/7 global trading from any jurisdiction",
        "Any fraction - 0.001% to 100% ownership",
        "Fully regulated by Dubai Land Department",
        "AED 60 Billion (7% of total market)",
        "Automated rent distribution, voting rights",
        "Peer-to-peer trading without intermediaries",
        "Full compliance with UAE financial regulations",
        "Direct integration with DLD registry system"
    ],
    "Benefit": [
        "Democratizes real estate investment",
        "Enterprise security and scalability",
        "Legal certainty and government backing",
        "Eliminates counterparty risk",
        "Removes geographic barriers",
        "Portfolio diversification at any scale",
        "Investor protection and transparency",
        "Massive market opportunity",
        "Passive income automation",
        "Liquidity for illiquid assets",
        "Regulatory compliance assured",
        "Seamless title verification"
    ]
}

# Key projects data
key_projects = {
    "Project": ["Burj Khalifa", "Palm Jumeirah", "Dubai Marina", "Downtown Dubai", 
                "Business Bay", "Dubai Creek Harbour", "Dubai South", "Mohammed Bin Rashid City",
                "Bluewaters Island", "City Walk", "Expo City Dubai", "Dubai Hills Estate",
                "Dubai Creek Tower", "The World Islands", "Museum of the Future"],
    "Launch_Year": [2004, 2001, 2003, 2001, 2003, 2014, 2015, 2012, 2013, 2013, 2021, 2014,
                    2016, 2003, 2015],
    "Completion_Year": [2010, 2008, 2008, 2012, 2015, 2025, 2030, 2025, 2018, 2018, 2022, 2020,
                        2028, 2025, 2022],
    "Investment_Billion_AED": [5.5, 44, 36, 73, 29, 18, 29, 36, 5.9, 3.7, 25, 7.3,
                               12, 18, 4.5],
    "Residential_Units": [900, 4000, 120000, 30000, 80000, 39000, 100000, 25000, 1000, 2000, 5000, 20000,
                          0, 0, 0],
    "Type": ["Mixed-Use Tower", "Residential Island", "Mixed-Use Community", "Mixed-Use District",
             "Business District", "Mixed-Use Waterfront", "Mixed-Use City", "Mixed-Use Mega-City",
             "Entertainment Island", "Lifestyle District", "Innovation District", "Residential Community",
             "Observation Tower", "Island Archipelago", "Cultural Landmark"],
    "Height_m": [828, 0, 0, 0, 0, 0, 0, 0, 210, 0, 0, 0, 928, 0, 77],
    "Status": ["Completed", "Completed", "Completed", "Completed", "Completed", "Developing", 
               "Developing", "Developing", "Completed", "Completed", "Completed", "Completed",
               "Under Construction", "Developing", "Completed"]
}

# D33 Vision pillars
d33_pillars = {
    "Pillar": ["Economic Growth", "FDI Attraction", "Global Financial Center", 
               "Tourism & Hospitality", "Trade & Logistics", "Technology & Innovation",
               "Sustainable Development", "Human Capital", "Quality of Life", "Government Excellence"],
    "Target_2033": ["Double GDP to AED 800B+", "AED 650 Billion FDI", "Top 4 Global Financial Hub",
                    "40 Million Annual Visitors", "AED 2 Trillion Trade Volume", "100% Digital Government",
                    "Net Zero Carbon by 2050", "Top 10 Global Talent Hub", "#1 Quality of Life in Region", "World's Best Government"],
    "Current_2025": ["AED 400B GDP", "AED 400B FDI", "Top 10 Financial Hub",
                     "18 Million Visitors", "AED 1.4T Trade", "95% Digital Services",
                     "30% Renewable Energy", "3.8 Million Workforce", "Top 5 Regionally", "Top 10 Globally"],
    "Real_Estate_Impact": ["Very High", "Very High", "Very High", "High", "Medium", "Medium",
                           "High", "High", "Very High", "Medium"],
    "Key_Projects": ["Dubai South, MBR City", "DIFC Expansion, DMCC", "DIFC 2.0, Gate Avenue",
                     "Dubai Creek Harbour Hotels", "Jebel Ali Port Expansion", "Dubai Silicon Oasis",
                     "Sustainable City Dubai", "Academic City, Knowledge Park", "2040 Master Plan", "Smart Dubai"]
}

# Risk factors
risks = {
    "Risk_Factor": ["Supply Overhang (Mass Market)", "Global Interest Rate Sensitivity", "Geopolitical Tensions (Regional)",
                    "Oil Price Volatility", "Regulatory Changes", "Climate & Environmental",
                    "Currency Fluctuation (AED/USD Peg)", "Speculative Bubble Formation", "Infrastructure Strain",
                    "Global Economic Recession"],
    "Probability": ["High", "Medium", "Low", "Medium", "Low", "Medium", "Low", "Medium", "Medium", "Medium"],
    "Impact_Severity": ["Medium", "Medium", "High", "Medium", "High", "Medium", "Low", "High", "Medium", "High"],
    "Current_Mitigation": [
        "Higher Committee for Real Estate Planning controls supply pipeline; mandatory escrow accounts",
        "Cash buyers dominate (70%+); fixed-rate mortgages available; no speculative lending",
        "Diversified economy (oil <5% of GDP); strong alliances; neutral diplomatic stance",
        "Strong reserves ($150B+); sovereign wealth funds; fiscal discipline",
        "Transparent, investor-friendly framework; RERA oversight; DLD blockchain registry",
        "Sustainable building mandates; green building codes; Dubai Clean Energy Strategy 2050",
        "AED pegged to USD since 1997; strong reserves; IMF support; no devaluation risk",
        "Mortgage caps (max 80% LTV for citizens, 75% for residents); stress testing",
        "AED 65B infrastructure budget; metro expansion; road networks; smart city initiatives",
        "Diversified economy; tourism, trade, finance, tech; global safe haven status"
    ],
    "Risk_Score": [6, 4, 3, 4, 2, 4, 1, 5, 4, 6]
}

# Market segments
market_segments = {
    "Segment": ["Ultra-Luxury (AED 20M+)", "Luxury (AED 5M-20M)", "Premium (AED 2M-5M)", 
                "Mid-Market (AED 1M-2M)", "Affordable (<AED 1M)"],
    "Price_Range_AED": ["20M+", "5M-20M", "2M-5M", "1M-2M", "<1M"],
    "Market_Share_Pct": [5, 15, 25, 35, 20],
    "Growth_2024_2025": [8, 12, 18, 22, 15],
    "Yield_Range": ["3.5-4.5%", "4.5-5.5%", "5.5-6.5%", "6.5-7.5%", "7.5-9.0%"],
    "Key_Areas": ["Emirates Hills, Palm Jumeirah, Bulgari Resort", 
                  "Downtown, Dubai Hills, Jumeirah Bay",
                  "Business Bay, Dubai Marina, JBR",
                  "JVC, Al Furjan, Dubai South",
                  "International City, Dubai Silicon Oasis, Al Nahda"]
}

# Legal framework
legal_framework = {
    "Law_Regulation": [
        "Freehold Decree 2002",
        "Law No. 7 of 2006",
        "Escrow Account Regulations",
        "RERA Establishment",
        "Mortgage Cap Regulations",
        "Off-Plan Sales Regulations",
        "DLD Blockchain Registry",
        "Tokenization Framework 2025",
        "Golden Visa Property Link",
        "Strata Law (Jointly Owned Property)"
    ],
    "Year": [2002, 2006, 2007, 2007, 2013, 2015, 2020, 2025, 2019, 2019],
    "Key_Provision": [
        "Foreigners can own freehold property in designated areas",
        "DLD sole registration authority; Property Register is indisputable truth",
        "Mandatory escrow accounts for off-plan projects; funds protected",
        "Real Estate Regulatory Agency oversees developers, brokers, and agents",
        "Maximum 80% LTV for citizens, 75% for residents; stress testing required",
        "Strict developer qualification; project completion guarantees; buyer protections",
        "Blockchain-based land registry for transparency and fraud prevention",
        "Property tokenization on XRP Ledger; fractional ownership from AED 2,000",
        "AED 2M+ property investment qualifies for 10-year Golden Visa",
        "Governs jointly owned properties; owner association frameworks; maintenance"
    ],
    "Impact": [
        "Revolutionary - opened market to global investors",
        "Foundational - legal certainty and transparency",
        "Critical - eliminated developer fund misuse",
        "Essential - professionalized the industry",
        "Prudent - prevented speculative bubble",
        "Protective - ensured project completion",
        "Innovative - eliminated title fraud",
        "Disruptive - democratized investment",
        "Attractive - long-term residency incentive",
        "Organized - structured community management"
    ]
}

# ============================================================
# SIDEBAR NAVIGATION
# ============================================================
with st.sidebar:
    st.markdown("""
    <div style="text-align: center; padding: 20px 0;">
        <h1 style="font-size: 2.5rem !important; margin: 0;">🏙️</h1>
        <h3 style="color: #FFD700; margin: 10px 0; font-size: 1.3rem;">Dubai Real Estate</h3>
        <p style="color: #a0a0a0; font-size: 0.8rem;">The Complete Journey<br>1960 — 2040</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    page = st.radio("Navigate", [
        "🏠 Home Dashboard",
        "📜 Historical Timeline", 
        "📊 Market Analytics",
        "🏗️ Key Projects",
        "🌍 Global Comparison",
        "💰 Investment Calculator",
        "🔮 Future Projections",
        "🔗 Tokenization",
        "⚖️ Legal Framework",
        "⚠️ Risk Analysis",
        "📈 D33 Vision"
    ], label_visibility="collapsed")

    st.markdown("---")

    st.markdown("""
    <div style="padding: 15px; background: rgba(255,215,0,0.05); border-radius: 12px; border: 1px solid rgba(255,215,0,0.1);">
        <p style="font-size: 0.8rem; color: #FFD700; margin: 0; text-align: center;">
            <strong>Last Updated</strong><br>
            May 2026<br>
            <span style="color: #a0a0a0;">Data: DLD, DXBInteract, Fitch</span>
        </p>
    </div>
    """, unsafe_allow_html=True)

# ============================================================
# HOME DASHBOARD
# ============================================================
if page == "🏠 Home Dashboard":
    st.markdown("""
    <div style="text-align: center; padding: 40px 0;">
        <h1 style="font-size: 4rem !important;">Dubai Real Estate</h1>
        <p style="font-size: 1.3rem; color: #a0a0a0; margin-top: 20px;">
            From Pearl Diving Village to Global Property Powerhouse
        </p>
        <p style="font-size: 1rem; color: #666; margin-top: 10px;">
            A comprehensive journey through 60+ years of transformation, innovation, and growth
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Key Metrics Row
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-value">AED 541.5B</div>
            <div class="metric-label">2025 Transaction Value</div>
            <div style="margin-top: 10px;">
                <span class="badge-green">+23% YoY</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-value">94,000+</div>
            <div class="metric-label">H1 2025 Transactions</div>
            <div style="margin-top: 10px;">
                <span class="badge-green">Record High</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-value">6.8%</div>
            <div class="metric-label">Average Gross Yield</div>
            <div style="margin-top: 10px;">
                <span class="badge-gold">Global Leader</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-value">$52.3B</div>
            <div class="metric-label">2030 Market Projection</div>
            <div style="margin-top: 10px;">
                <span class="badge-green">5.1% CAGR</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)

    # Quick Stats & Charts
    col_left, col_right = st.columns([3, 2])

    with col_left:
        st.subheader("📈 Price Evolution & Market Cap (2002-2026)")

        df_price = pd.DataFrame(price_history)

        fig = make_subplots(specs=[[{"secondary_y": True}]])

        fig.add_trace(
            go.Scatter(x=df_price["Year"], y=df_price["Avg_Price_AED_sqft"], 
                      name="Price (AED/sq ft)", mode="lines+markers",
                      line=dict(color="#FFD700", width=3),
                      marker=dict(size=8, color="#FFD700", line=dict(color="#FFA500", width=2))),
            secondary_y=False
        )

        fig.add_trace(
            go.Bar(x=df_price["Year"], y=df_price["Market_Cap_Billion"], 
                  name="Market Cap ($B)", marker_color="rgba(255,165,0,0.6)",
                  text=df_price["Market_Cap_Billion"], textposition="outside"),
            secondary_y=True
        )

        fig.update_layout(
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#e0e0e0"),
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="center", x=0.5),
            hovermode="x unified"
        )

        fig.update_xaxes(showgrid=True, gridcolor="rgba(255,255,255,0.1)")
        fig.update_yaxes(showgrid=True, gridcolor="rgba(255,255,255,0.1)", secondary_y=False, title="AED/sq ft")
        fig.update_yaxes(showgrid=False, secondary_y=True, title="$ Billion")

        st.plotly_chart(fig, use_container_width=True)

    with col_right:
        st.subheader("🎯 Market Snapshot 2025")

        snapshot_data = {
            "Metric": ["Population", "Foreign Ownership", "Avg Price/sq ft", "Transactions (H1)", 
                      "Market Cap", "New Supply (2025)", "Rental Yield", "Tokenized Market"],
            "Value": ["4.0M", "70%+", "AED 1,858", "94,000", "$42B", "50,000 units", "6.8%", "AED 2B"],
            "Trend": ["↑", "↑", "↑", "↑", "↑", "↑", "→", "↑"]
        }

        for i in range(len(snapshot_data["Metric"])):
            st.markdown(f"""
            <div style="display: flex; justify-content: space-between; align-items: center; 
                        padding: 12px 15px; margin: 5px 0; background: rgba(255,255,255,0.03); 
                        border-radius: 10px; border-left: 3px solid #FFD700;">
                <span style="color: #a0a0a0; font-size: 0.9rem;">{snapshot_data["Metric"][i]}</span>
                <div>
                    <span style="color: #FFD700; font-weight: 700; font-size: 1rem;">{snapshot_data["Value"][i]}</span>
                    <span style="color: #32CD32; margin-left: 8px;">{snapshot_data["Trend"][i]}</span>
                </div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)

    # Feature Cards
    st.subheader("✨ Explore the Journey")

    col_f1, col_f2, col_f3, col_f4 = st.columns(4)

    features = [
        ("📜", "History", "From pearls to skyscrapers — 60+ years of transformation", "Historical Timeline"),
        ("📊", "Analytics", "Deep-dive market data, trends, and forecasts", "Market Analytics"),
        ("💰", "Invest", "ROI calculator, yield comparisons, and investment tools", "Investment Calculator"),
        ("🔮", "Future", "D33 Vision, 2040 Master Plan, and tokenization", "Future Projections")
    ]

    for col, (icon, title, desc, nav) in zip([col_f1, col_f2, col_f3, col_f4], features):
        with col:
            st.markdown(f"""
            <div class="feature-card" style="cursor: pointer;">
                <div style="font-size: 2.5rem; margin-bottom: 15px;">{icon}</div>
                <h4 style="color: #FFD700; margin: 0 0 10px 0; font-size: 1.2rem;">{title}</h4>
                <p style="color: #a0a0a0; font-size: 0.85rem; margin: 0;">{desc}</p>
            </div>
            """, unsafe_allow_html=True)

# ============================================================
# HISTORICAL TIMELINE
# ============================================================
elif page == "📜 Historical Timeline":
    st.markdown("""
    <div style="text-align: center; padding: 20px 0;">
        <h1>Historical Timeline</h1>
        <p style="color: #a0a0a0; font-size: 1.1rem;">The Evolution of Dubai's Real Estate Industry</p>
    </div>
    """, unsafe_allow_html=True)

    # Timeline filter
    era_filter = st.selectbox("Filter by Era", ["All Eras", "Foundation (Pre-1960s)", "Early Modernization (1960s-1980s)", 
                                              "Freehold Revolution (1990s-2000s)", "Crisis & Reform (2008-2012)",
                                              "Growth & Maturity (2013-2019)", "Pandemic & Boom (2020-2025)",
                                              "Future Vision (2025-2040)"])

    st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)

    # Render timeline
    st.markdown('<div class="timeline-container">', unsafe_allow_html=True)

    for item in timeline_data:
        impact_color = {
            "Foundation": "#8B4513",
            "Transformational": "#FFD700", 
            "Institutional": "#4169E1",
            "Revolutionary": "#32CD32",
            "Explosive Growth": "#FF6347",
            "Crisis & Reform": "#DC143C",
            "Structural Reform": "#20B2AA",
            "Sustainable Growth": "#9370DB",
            "Resilience Test": "#FF69B4",
            "Historic Boom": "#FF8C00",
            "All-Time High": "#00CED1",
            "Disruptive Innovation": "#1E90FF",
            "Future Vision": "#DA70D6"
        }.get(item["impact"], "#FFD700")

        st.markdown(f"""
        <div class="timeline-item">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px;">
                <span class="timeline-year">{item["year"]}</span>
                <span style="background: {impact_color}20; color: {impact_color}; padding: 4px 12px; 
                            border-radius: 20px; font-size: 0.75rem; font-weight: 600; 
                            border: 1px solid {impact_color}40;">
                    {item["impact"]}
                </span>
            </div>
            <div class="timeline-title">{item["icon"]} {item["title"]}</div>
            <p style="color: #c0c0c0; font-size: 0.95rem; margin: 10px 0; line-height: 1.7;">
                {item["desc"]}
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# ============================================================
# MARKET ANALYTICS
# ============================================================
elif page == "📊 Market Analytics":
    st.markdown("""
    <div style="text-align: center; padding: 20px 0;">
        <h1>Market Analytics</h1>
        <p style="color: #a0a0a0; font-size: 1.1rem;">Deep-dive data, trends, and district analysis</p>
    </div>
    """, unsafe_allow_html=True)

    tab1, tab2, tab3, tab4 = st.tabs(["📈 Price Trends", "🏗️ Developers", "🌍 Investors", "🏘️ Districts"])

    with tab1:
        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Price per sq ft Evolution")
            df_price = pd.DataFrame(price_history)
            fig = px.line(df_price, x="Year", y="Avg_Price_AED_sqft", 
                         title="Average Price (AED/sq ft)",
                         markers=True, line_shape="spline")
            fig.update_traces(line_color="#FFD700", marker=dict(size=10, color="#FFD700", 
                              line=dict(color="#FFA500", width=2)))
            fig.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
                            font=dict(color="#e0e0e0"),
                            xaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.1)"),
                            yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.1)"))
            st.plotly_chart(fig, use_container_width=True)

        with col2:
            st.subheader("Transaction Volume")
            fig2 = px.bar(df_price, x="Year", y="Transactions", 
                         title="Annual Transactions",
                         color="Transactions", color_continuous_scale=["#1a1a2e", "#FFD700"])
            fig2.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
                              font=dict(color="#e0e0e0"),
                              xaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.1)"),
                              yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.1)"),
                              coloraxis_showscale=False)
            st.plotly_chart(fig2, use_container_width=True)

        st.subheader("Market Cap vs GDP Correlation")
        fig3 = px.scatter(df_price, x="GDP_Billion", y="Market_Cap_Billion", 
                         size="Transactions", color="Year",
                         title="Market Cap vs GDP (Bubble size = Transactions)",
                         color_continuous_scale=["#1a1a2e", "#FFD700", "#FF6347"])
        fig3.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
                          font=dict(color="#e0e0e0"))
        st.plotly_chart(fig3, use_container_width=True)

    with tab2:
        st.subheader("Top Developers by Sales Volume (2025)")
        df_dev = pd.DataFrame(developers_2025)

        col_d1, col_d2 = st.columns(2)

        with col_d1:
            fig_dev = px.pie(df_dev, values="Market_Share_Pct", names="Developer", 
                            title="Market Share Distribution",
                            color_discrete_sequence=px.colors.sequential.YlOrRd)
            fig_dev.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
                                 font=dict(color="#e0e0e0"))
            st.plotly_chart(fig_dev, use_container_width=True)

        with col_d2:
            fig_dev_bar = px.bar(df_dev.head(9), x="Developer", y="Sales_Volume_Units",
                                title="Sales Volume (Units)", color="Avg_Unit_Price_AED",
                                color_continuous_scale=["#1a1a2e", "#FFD700"])
            fig_dev_bar.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
                                     font=dict(color="#e0e0e0"),
                                     xaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.1)"),
                                     yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.1)"))
            st.plotly_chart(fig_dev_bar, use_container_width=True)

        st.subheader("Developer Details")
        st.dataframe(df_dev, use_container_width=True, hide_index=True)

    with tab3:
        st.subheader("Foreign Investor Breakdown (2025)")
        df_inv = pd.DataFrame(investors)

        col_i1, col_i2 = st.columns(2)

        with col_i1:
            fig_inv = px.sunburst(df_inv, path=["Nationality"], values="Market_Share_Pct",
                                 title="Investor Nationality Distribution",
                                 color="Market_Share_Pct", color_continuous_scale=["#1a1a2e", "#FFD700"])
            fig_inv.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
                                 font=dict(color="#e0e0e0"))
            st.plotly_chart(fig_inv, use_container_width=True)

        with col_i2:
            fig_inv_bar = px.bar(df_inv.head(8), x="Nationality", y="Investment_Value_Billion",
                                  title="Investment Value ($ Billion)",
                                  color="Avg_Investment_AED", color_continuous_scale=["#1a1a2e", "#FFD700"])
            fig_inv_bar.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
                                     font=dict(color="#e0e0e0"))
            st.plotly_chart(fig_inv_bar, use_container_width=True)

        st.subheader("Investor Preferences")
        for i, row in df_inv.head(5).iterrows():
            st.markdown(f"""
            <div class="info-box">
                <div style="display: flex; justify-content: space-between; align-items: center;">
                    <span style="color: #FFD700; font-weight: 700; font-size: 1.1rem;">{row['Nationality']}</span>
                    <span class="badge-gold">{row['Market_Share_Pct']}% Market Share</span>
                </div>
                <p style="color: #a0a0a0; margin: 8px 0;">💰 Avg Investment: AED {row['Avg_Investment_AED']:,.0f}</p>
                <p style="color: #c0c0c0; margin: 5px 0;">📍 Preferred: {row['Preferred_Areas']}</p>
            </div>
            """, unsafe_allow_html=True)

    with tab4:
        st.subheader("District Performance Matrix (2025)")
        df_dist = pd.DataFrame(districts)

        # Scatter plot: Price vs Yield
        fig_dist = px.scatter(df_dist, x="Avg_Price_AED_sqft", y="Yield_Pct", 
                             size="Growth_2024_2025_Pct", color="Property_Type",
                             title="Price vs Yield (Bubble size = Growth %)",
                             hover_name="District", color_discrete_sequence=px.colors.sequential.YlOrRd)
        fig_dist.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
                              font=dict(color="#e0e0e0"),
                              xaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.1)", title="AED/sq ft"),
                              yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.1)", title="Yield %"))
        st.plotly_chart(fig_dist, use_container_width=True)

        # District table
        st.subheader("District Details")
        st.dataframe(df_dist, use_container_width=True, hide_index=True)

# ============================================================
# KEY PROJECTS
# ============================================================
elif page == "🏗️ Key Projects":
    st.markdown("""
    <div style="text-align: center; padding: 20px 0;">
        <h1>Iconic Projects</h1>
        <p style="color: #a0a0a0; font-size: 1.1rem;">The Mega-Projects That Defined Dubai</p>
    </div>
    """, unsafe_allow_html=True)

    df_projects = pd.DataFrame(key_projects)

    # Project timeline
    st.subheader("Project Timeline")
    fig_proj = px.timeline(df_projects, x_start="Launch_Year", x_end="Completion_Year", y="Project",
                          color="Status", title="Project Development Timeline",
                          color_discrete_map={"Completed": "#32CD32", "Developing": "#FFD700", 
                                            "Under Construction": "#FF6347"})
    fig_proj.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
                          font=dict(color="#e0e0e0"))
    st.plotly_chart(fig_proj, use_container_width=True)

    # Investment comparison
    st.subheader("Investment Scale Comparison")
    fig_inv = px.bar(df_projects.sort_values("Investment_Billion_AED", ascending=True), 
                    y="Project", x="Investment_Billion_AED", orientation="h",
                    color="Status", title="Total Investment (AED Billion)",
                    color_discrete_map={"Completed": "#32CD32", "Developing": "#FFD700", 
                                       "Under Construction": "#FF6347"})
    fig_inv.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
                         font=dict(color="#e0e0e0"))
    st.plotly_chart(fig_inv, use_container_width=True)

    # Project cards
    st.subheader("Project Details")

    for i, row in df_projects.iterrows():
        status_color = {"Completed": "#32CD32", "Developing": "#FFD700", "Under Construction": "#FF6347"}[row["Status"]]

        with st.expander(f"{row['Project']} — {row['Status']}"):
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Investment", f"AED {row['Investment_Billion_AED']}B")
            with col2:
                st.metric("Residential Units", f"{row['Residential_Units']:,}")
            with col3:
                st.metric("Type", row["Type"])

            st.markdown(f"""
            <div class="info-box">
                <p><strong>Launch:</strong> {row['Launch_Year']} | <strong>Completion:</strong> {row['Completion_Year']}</p>
                <p><strong>Type:</strong> {row['Type']}</p>
                {f"<p><strong>Height:</strong> {row['Height_m']}m</p>" if row['Height_m'] > 0 else ""}
            </div>
            """, unsafe_allow_html=True)

# ============================================================
# GLOBAL COMPARISON
# ============================================================
elif page == "🌍 Global Comparison":
    st.markdown("""
    <div style="text-align: center; padding: 20px 0;">
        <h1>Global Comparison</h1>
        <p style="color: #a0a0a0; font-size: 1.1rem;">Dubai vs Major Global Property Markets</p>
    </div>
    """, unsafe_allow_html=True)

    df_yield = pd.DataFrame(yield_comparison)

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Gross Rental Yield Comparison")
        fig_yield = px.bar(df_yield.sort_values("Gross_Yield_Pct", ascending=True), 
                          y="City", x="Gross_Yield_Pct", orientation="h",
                          color="Gross_Yield_Pct", color_continuous_scale=["#1a1a2e", "#FFD700"],
                          title="Gross Yield %")
        fig_yield.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
                               font=dict(color="#e0e0e0"))
        st.plotly_chart(fig_yield, use_container_width=True)

    with col2:
        st.subheader("Net Yield After Tax")
        fig_net = px.bar(df_yield.sort_values("Net_Yield_Estimate", ascending=True),
                          y="City", x="Net_Yield_Estimate", orientation="h",
                          color="Net_Yield_Estimate", color_continuous_scale=["#1a1a2e", "#32CD32"],
                          title="Net Yield % (After Tax)")
        fig_net.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
                             font=dict(color="#e0e0e0"))
        st.plotly_chart(fig_net, use_container_width=True)

    # Tax comparison radar chart
    st.subheader("Tax Burden Comparison")
    categories = ["Income Tax", "Capital Gains Tax", "Property Tax", "Inheritance Tax"]

    fig_radar = go.Figure()

    for city in ["Dubai", "London", "New York", "Singapore"]:
        city_data = df_yield[df_yield["City"] == city].iloc[0]
        fig_radar.add_trace(go.Scatterpolar(
            r=[city_data["Income_Tax_Pct"], city_data["Capital_Gains_Tax_Pct"], 
               city_data["Property_Tax_Pct"], 0],
            theta=categories,
            fill='toself',
            name=city
        ))

    fig_radar.update_layout(
        polar=dict(radialaxis=dict(visible=True, range=[0, 50])),
        showlegend=True,
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#e0e0e0")
    )
    st.plotly_chart(fig_radar, use_container_width=True)

    # Comparison table
    st.subheader("Detailed Comparison Table")
    st.dataframe(df_yield, use_container_width=True, hide_index=True)

# ============================================================
# INVESTMENT CALCULATOR
# ============================================================
elif page == "💰 Investment Calculator":
    st.markdown("""
    <div style="text-align: center; padding: 20px 0;">
        <h1>Investment Calculator</h1>
        <p style="color: #a0a0a0; font-size: 1.1rem;">Calculate Returns, Yields, and Compare Scenarios</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📊 Property Investment Calculator")

        property_price = st.number_input("Property Price (AED)", min_value=500000, max_value=50000000, value=2000000, step=100000)
        down_payment_pct = st.slider("Down Payment %", min_value=25, max_value=100, value=25)
        interest_rate = st.slider("Interest Rate %", min_value=0.0, max_value=8.0, value=5.5, step=0.1)
        loan_term = st.slider("Loan Term (Years)", min_value=5, max_value=25, value=20)
        rental_yield = st.slider("Expected Rental Yield %", min_value=3.0, max_value=10.0, value=6.5, step=0.1)
        appreciation = st.slider("Annual Appreciation %", min_value=0.0, max_value=15.0, value=5.0, step=0.5)

        # Calculations
        down_payment = property_price * (down_payment_pct / 100)
        loan_amount = property_price - down_payment

        # Monthly mortgage calculation
        monthly_rate = interest_rate / 100 / 12
        num_payments = loan_term * 12
        if interest_rate > 0:
            monthly_payment = loan_amount * (monthly_rate * (1 + monthly_rate)**num_payments) / ((1 + monthly_rate)**num_payments - 1)
        else:
            monthly_payment = loan_amount / num_payments

        annual_rent = property_price * (rental_yield / 100)
        annual_mortgage = monthly_payment * 12
        net_rental_income = annual_rent - annual_mortgage

        # ROI calculations
        cash_on_cash = (net_rental_income / down_payment) * 100 if down_payment > 0 else 0
        total_roi = ((net_rental_income + (property_price * appreciation / 100)) / down_payment) * 100 if down_payment > 0 else 0

        st.markdown("""
        <div class="section-divider"></div>
        """, unsafe_allow_html=True)

        st.subheader("📈 Results")

        col_r1, col_r2, col_r3 = st.columns(3)
        with col_r1:
            st.metric("Down Payment", f"AED {down_payment:,.0f}")
        with col_r2:
            st.metric("Monthly Mortgage", f"AED {monthly_payment:,.0f}")
        with col_r3:
            st.metric("Annual Rent", f"AED {annual_rent:,.0f}")

        col_r4, col_r5, col_r6 = st.columns(3)
        with col_r4:
            st.metric("Net Rental Income", f"AED {net_rental_income:,.0f}")
        with col_r5:
            st.metric("Cash-on-Cash ROI", f"{cash_on_cash:.1f}%")
        with col_r6:
            st.metric("Total ROI (with appreciation)", f"{total_roi:.1f}%")

    with col2:
        st.subheader("🏘️ District Comparison Tool")

        selected_districts = st.multiselect("Select Districts to Compare", 
                                           districts["District"], 
                                           default=["Dubai Marina", "JVC", "Business Bay", "Dubai Hills Estate"])

        if selected_districts:
            df_selected = pd.DataFrame(districts)
            df_selected = df_selected[df_selected["District"].isin(selected_districts)]

            fig_comp = px.bar(df_selected, x="District", y=["Avg_Price_AED_sqft", "Yield_Pct"],
                             barmode="group", title="Price vs Yield Comparison",
                             color_discrete_map={"Avg_Price_AED_sqft": "#FFD700", "Yield_Pct": "#32CD32"})
            fig_comp.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
                                  font=dict(color="#e0e0e0"))
            st.plotly_chart(fig_comp, use_container_width=True)

            # Growth comparison
            fig_growth = px.bar(df_selected, x="District", y="Growth_2024_2025_Pct",
                               title="Year-over-Year Growth %",
                               color="Growth_2024_2025_Pct", color_continuous_scale=["#1a1a2e", "#FFD700"])
            fig_growth.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
                                    font=dict(color="#e0e0e0"))
            st.plotly_chart(fig_growth, use_container_width=True)

# ============================================================
# FUTURE PROJECTIONS
# ============================================================
elif page == "🔮 Future Projections":
    st.markdown("""
    <div style="text-align: center; padding: 20px 0;">
        <h1>Future Projections</h1>
        <p style="color: #a0a0a0; font-size: 1.1rem;">Dubai 2025-2040: The Road Ahead</p>
    </div>
    """, unsafe_allow_html=True)

    df_proj = pd.DataFrame(projections)

    tab1, tab2, tab3 = st.tabs(["📈 Market Growth", "👥 Population", "🏗️ Supply Pipeline"])

    with tab1:
        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Market Size Projection")
            fig_market = px.line(df_proj, x="Year", y="Market_Size_Billion_USD",
                                title="Real Estate Market Size ($ Billion)",
                                markers=True, line_shape="spline")
            fig_market.update_traces(line_color="#FFD700", marker=dict(size=10, color="#FFD700"))
            fig_market.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
                                    font=dict(color="#e0e0e0"))
            st.plotly_chart(fig_market, use_container_width=True)

        with col2:
            st.subheader("Tokenized Real Estate Growth")
            fig_token = px.area(df_proj, x="Year", y="Tokenized_Real_Estate_Billion",
                               title="Tokenized Market ($ Billion)",
                               color_discrete_sequence=["#FFD700"])
            fig_token.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
                                   font=dict(color="#e0e0e0"))
            st.plotly_chart(fig_token, use_container_width=True)

        st.subheader("Price Projection")
        fig_price = px.line(df_proj, x="Year", y="Avg_Price_AED_sqft",
                           title="Average Price per sq ft (AED)",
                           markers=True, line_shape="spline")
        fig_price.update_traces(line_color="#FF6347", marker=dict(size=10, color="#FF6347"))
        fig_price.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
                               font=dict(color="#e0e0e0"))
        st.plotly_chart(fig_price, use_container_width=True)

    with tab2:
        st.subheader("Population Growth vs Housing Demand")

        fig_pop = make_subplots(specs=[[{"secondary_y": True}]])

        fig_pop.add_trace(
            go.Scatter(x=df_proj["Year"], y=df_proj["Population_Million"],
                      name="Population (M)", mode="lines+markers",
                      line=dict(color="#FFD700", width=3)),
            secondary_y=False
        )

        fig_pop.add_trace(
            go.Bar(x=df_proj["Year"], y=df_proj["New_Units_Thousands"],
                  name="New Units (K)", marker_color="rgba(255,165,0,0.6)"),
            secondary_y=True
        )

        fig_pop.update_layout(
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#e0e0e0"),
            title="Population vs New Supply"
        )
        fig_pop.update_yaxes(title_text="Population (M)", secondary_y=False)
        fig_pop.update_yaxes(title_text="New Units (K)", secondary_y=True)

        st.plotly_chart(fig_pop, use_container_width=True)

    with tab3:
        st.subheader("Supply Pipeline Analysis")

        # Cumulative supply
        df_proj["Cumulative_Units"] = df_proj["New_Units_Thousands"].cumsum()

        fig_supply = px.bar(df_proj, x="Year", y="New_Units_Thousands",
                           title="Annual New Supply (Thousands)",
                           color="New_Units_Thousands", color_continuous_scale=["#1a1a2e", "#FFD700"])
        fig_supply.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
                                font=dict(color="#e0e0e0"))
        st.plotly_chart(fig_supply, use_container_width=True)

# ============================================================
# TOKENIZATION
# ============================================================
elif page == "🔗 Tokenization":
    st.markdown("""
    <div style="text-align: center; padding: 20px 0;">
        <h1>Real Estate Tokenization</h1>
        <p style="color: #a0a0a0; font-size: 1.1rem;">The Digital Revolution in Property Investment</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="info-box" style="background: linear-gradient(135deg, rgba(255,215,0,0.1), rgba(255,165,0,0.05));">
        <h3 style="color: #FFD700; margin-top: 0;">🚀 What is Real Estate Tokenization?</h3>
        <p>Real estate tokenization is the process of converting property ownership into digital tokens on a blockchain. 
        Each token represents a fraction of the property, enabling fractional ownership, instant trading, and 
        global accessibility. Dubai's DLD launched this initiative in March 2025 on the XRP Ledger.</p>
    </div>
    """, unsafe_allow_html=True)

    df_token = pd.DataFrame(tokenization)

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("🔑 Key Features")
        for i, row in df_token.iterrows():
            st.markdown(f"""
            <div class="info-box">
                <div style="display: flex; justify-content: space-between; align-items: center;">
                    <span style="color: #FFD700; font-weight: 600;">{row['Feature']}</span>
                </div>
                <p style="color: #c0c0c0; margin: 8px 0; font-size: 0.9rem;">{row['Details']}</p>
                <p style="color: #32CD32; margin: 5px 0; font-size: 0.85rem;">✓ {row['Benefit']}</p>
            </div>
            """, unsafe_allow_html=True)

    with col2:
        st.subheader("📊 Market Projection")

        df_token_proj = pd.DataFrame(projections)
        fig_token_proj = px.line(df_token_proj, x="Year", y="Tokenized_Real_Estate_Billion",
                                title="Tokenized Market Growth ($ Billion)",
                                markers=True, line_shape="spline")
        fig_token_proj.update_traces(line_color="#FFD700", fill='tozeroy',
                                    fillcolor="rgba(255,215,0,0.2)")
        fig_token_proj.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
                                    font=dict(color="#e0e0e0"))
        st.plotly_chart(fig_token_proj, use_container_width=True)

        st.subheader("💡 How It Works")
        st.markdown("""
        <div class="info-box">
            <ol style="color: #c0c0c0; line-height: 2;">
                <li><strong>Property Selection:</strong> DLD identifies and verifies the property</li>
                <li><strong>Token Creation:</strong> Smart contracts create digital tokens on XRP Ledger</li>
                <li><strong>Fractional Sale:</strong> Tokens sold from AED 2,000 ($545) minimum</li>
                <li><strong>Ownership Certificate:</strong> DLD issues official Property Token Ownership Certificate</li>
                <li><strong>Trading:</strong> 24/7 peer-to-peer trading on secondary markets</li>
                <li><strong>Income Distribution:</strong> Automated rent distribution via smart contracts</li>
                <li><strong>Voting Rights:</strong> Token holders vote on property decisions</li>
            </ol>
        </div>
        """, unsafe_allow_html=True)

# ============================================================
# LEGAL FRAMEWORK
# ============================================================
elif page == "⚖️ Legal Framework":
    st.markdown("""
    <div style="text-align: center; padding: 20px 0;">
        <h1>Legal Framework</h1>
        <p style="color: #a0a0a0; font-size: 1.1rem;">Regulations That Built the Market</p>
    </div>
    """, unsafe_allow_html=True)

    df_legal = pd.DataFrame(legal_framework)

    st.subheader("📜 Key Laws & Regulations")

    for i, row in df_legal.iterrows():
        with st.expander(f"{row['Law_Regulation']} ({row['Year']})"):
            col1, col2 = st.columns([2, 1])
            with col1:
                st.markdown(f"""
                <div class="info-box">
                    <p><strong>Key Provision:</strong></p>
                    <p style="color: #c0c0c0;">{row['Key_Provision']}</p>
                    <p style="margin-top: 15px;"><strong>Impact:</strong></p>
                    <p style="color: #32CD32;">{row['Impact']}</p>
                </div>
                """, unsafe_allow_html=True)
            with col2:
                st.metric("Year Enacted", row["Year"])

                # Visual impact indicator
                impact_level = {"Revolutionary": 100, "Foundational": 90, "Critical": 85, 
                               "Essential": 80, "Prudent": 75, "Protective": 70,
                               "Innovative": 95, "Disruptive": 98, "Attractive": 78, "Organized": 72}
                level = impact_level.get(row["Impact"].split(" - ")[0], 70)

                st.markdown(f"""
                <div style="margin-top: 20px;">
                    <p style="color: #a0a0a0; font-size: 0.8rem;">IMPACT LEVEL</p>
                    <div style="background: rgba(255,255,255,0.05); border-radius: 10px; height: 12px; overflow: hidden;">
                        <div style="height: 100%; background: linear-gradient(90deg, #FFD700, #FFA500, #FF6347); border-radius: 10px; width: {level}%;"></div>
                    </div>
                    <p style="color: #FFD700; text-align: center; font-weight: 700;">{level}%</p>
                </div>
                """, unsafe_allow_html=True)

    st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)

    st.subheader("⚖️ Ownership Types in Dubai")

    col_o1, col_o2 = st.columns(2)

    with col_o1:
        st.markdown("""
        <div class="feature-card">
            <h4 style="color: #FFD700;">🏠 Freehold Ownership</h4>
            <p style="color: #c0c0c0; font-size: 0.9rem;">
                Full ownership rights in designated areas. Available to all nationalities since 2002. 
                Owner has complete control over the property including sale, lease, and inheritance.
            </p>
            <p style="color: #32CD32; font-size: 0.85rem;">✓ Available to foreigners<br>
            ✓ Full ownership rights<br>
            ✓ Designated areas only<br>
            ✓ Includes land and structure</p>
        </div>
        """, unsafe_allow_html=True)

    with col_o2:
        st.markdown("""
        <div class="feature-card">
            <h4 style="color: #FFD700;">📋 Leasehold Ownership</h4>
            <p style="color: #c0c0c0; font-size: 0.9rem;">
                Long-term lease (10-99 years) in non-freehold areas. Common in older districts like Deira and Bur Dubai.
                Suitable for commercial and some residential properties.
            </p>
            <p style="color: #FFA500; font-size: 0.85rem;">⚠ Limited to 99 years max<br>
            ⚠ No land ownership<br>
            ⚠ Renewal required<br>
            ⚠ More affordable entry</p>
        </div>
        """, unsafe_allow_html=True)

# ============================================================
# RISK ANALYSIS
# ============================================================
elif page == "⚠️ Risk Analysis":
    st.markdown("""
    <div style="text-align: center; padding: 20px 0;">
        <h1>Risk Analysis</h1>
        <p style="color: #a0a0a0; font-size: 1.1rem;">Understanding and Mitigating Market Risks</p>
    </div>
    """, unsafe_allow_html=True)

    df_risk = pd.DataFrame(risks)

    # Risk heatmap
    st.subheader("🎯 Risk Heatmap")

    fig_heat = px.scatter(df_risk, x="Probability", y="Impact_Severity", 
                         size="Risk_Score", color="Risk_Score",
                         hover_name="Risk_Factor",
                         title="Risk Matrix (Bubble size = Overall Risk Score)",
                         color_continuous_scale=["#32CD32", "#FFD700", "#FF6347", "#DC143C"])
    fig_heat.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
                          font=dict(color="#e0e0e0"))
    st.plotly_chart(fig_heat, use_container_width=True)

    # Risk details
    st.subheader("📋 Risk Factor Details")

    for i, row in df_risk.iterrows():
        prob_color = {"High": "#DC143C", "Medium": "#FFD700", "Low": "#32CD32"}[row["Probability"]]
        impact_color = {"High": "#DC143C", "Medium": "#FFD700", "Low": "#32CD32"}[row["Impact_Severity"]]

        with st.expander(f"{row['Risk_Factor']} (Score: {row['Risk_Score']}/10)"):
            col1, col2, col3 = st.columns(3)
            with col1:
                st.markdown(f"""
                <div style="text-align: center; padding: 15px; background: {prob_color}20; border-radius: 10px;">
                    <p style="color: {prob_color}; font-weight: 700; margin: 0;">PROBABILITY</p>
                    <p style="color: {prob_color}; font-size: 1.2rem; font-weight: 700; margin: 5px 0;">{row['Probability']}</p>
                </div>
                """, unsafe_allow_html=True)
            with col2:
                st.markdown(f"""
                <div style="text-align: center; padding: 15px; background: {impact_color}20; border-radius: 10px;">
                    <p style="color: {impact_color}; font-weight: 700; margin: 0;">IMPACT</p>
                    <p style="color: {impact_color}; font-size: 1.2rem; font-weight: 700; margin: 5px 0;">{row['Impact_Severity']}</p>
                </div>
                """, unsafe_allow_html=True)
            with col3:
                score_color = "#DC143C" if row["Risk_Score"] >= 6 else "#FFD700" if row["Risk_Score"] >= 4 else "#32CD32"
                st.markdown(f"""
                <div style="text-align: center; padding: 15px; background: {score_color}20; border-radius: 10px;">
                    <p style="color: {score_color}; font-weight: 700; margin: 0;">RISK SCORE</p>
                    <p style="color: {score_color}; font-size: 1.5rem; font-weight: 900; margin: 5px 0;">{row['Risk_Score']}/10</p>
                </div>
                """, unsafe_allow_html=True)

            st.markdown(f"""
            <div class="info-box" style="margin-top: 15px;">
                <p style="color: #32CD32; font-weight: 600;">🛡️ Current Mitigation Strategy:</p>
                <p style="color: #c0c0c0;">{row['Current_Mitigation']}</p>
            </div>
            """, unsafe_allow_html=True)

# ============================================================
# D33 VISION
# ============================================================
elif page == "📈 D33 Vision":
    st.markdown("""
    <div style="text-align: center; padding: 20px 0;">
        <h1>Dubai Economic Agenda D33</h1>
        <p style="color: #a0a0a0; font-size: 1.1rem;">Doubling the Economy by 2033</p>
    </div>
    """, unsafe_allow_html=True)

    df_d33 = pd.DataFrame(d33_pillars)

    st.markdown("""
    <div class="info-box" style="background: linear-gradient(135deg, rgba(255,215,0,0.1), rgba(255,165,0,0.05));">
        <h3 style="color: #FFD700; margin-top: 0;">🎯 Vision Overview</h3>
        <p>Launched in January 2023, the Dubai Economic Agenda D33 aims to double Dubai's economy over the next decade 
        and cement its position among the top three global cities. The agenda includes 100 transformative projects 
        with a combined economic target of AED 32 trillion. Real estate is the primary engine driving this vision.</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("🏛️ 10 Strategic Pillars")

    for i, row in df_d33.iterrows():
        impact_color = {"Very High": "#DC143C", "High": "#FFD700", "Medium": "#32CD32"}[row["Real_Estate_Impact"]]

        with st.expander(f"{row['Pillar']} — Real Estate Impact: {row['Real_Estate_Impact']}"):
            col1, col2 = st.columns(2)
            with col1:
                st.markdown(f"""
                <div class="info-box">
                    <p style="color: #a0a0a0; font-size: 0.8rem; text-transform: uppercase; letter-spacing: 2px;">TARGET 2033</p>
                    <p style="color: #FFD700; font-size: 1.1rem; font-weight: 700;">{row['Target_2033']}</p>
                </div>
                """, unsafe_allow_html=True)
            with col2:
                st.markdown(f"""
                <div class="info-box">
                    <p style="color: #a0a0a0; font-size: 0.8rem; text-transform: uppercase; letter-spacing: 2px;">CURRENT 2025</p>
                    <p style="color: #32CD32; font-size: 1.1rem; font-weight: 700;">{row['Current_2025']}</p>
                </div>
                """, unsafe_allow_html=True)

            st.markdown(f"""
            <div class="info-box">
                <p style="color: #a0a0a0; font-size: 0.8rem; text-transform: uppercase; letter-spacing: 2px;">KEY REAL ESTATE PROJECTS</p>
                <p style="color: #c0c0c0;">{row['Key_Projects']}</p>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)

    st.subheader("📊 Progress Tracker")

    # Progress bars for key metrics
    progress_metrics = [
        ("GDP Growth", 50, "AED 400B → 800B"),
        ("FDI Attraction", 62, "AED 400B → 650B"),
        ("Tourism Growth", 45, "18M → 40M visitors"),
        ("Digital Transformation", 95, "95% → 100% digital"),
        ("Renewable Energy", 30, "30% → 100% clean"),
        ("Trade Volume", 70, "AED 1.4T → 2T")
    ]

    for metric, progress, target in progress_metrics:
        st.markdown(f"""
        <div style="margin: 15px 0;">
            <div style="display: flex; justify-content: space-between; margin-bottom: 8px;">
                <span style="color: #FFD700; font-weight: 600;">{metric}</span>
                <span style="color: #a0a0a0; font-size: 0.85rem;">{target}</span>
            </div>
            <div style="background: rgba(255,255,255,0.05); border-radius: 10px; height: 12px; overflow: hidden;">
                <div style="height: 100%; background: linear-gradient(90deg, #FFD700, #FFA500, #FF6347); border-radius: 10px; width: {progress}%;"></div>
            </div>
            <div style="text-align: right; margin-top: 5px;">
                <span style="color: #FFD700; font-weight: 700;">{progress}%</span>
                <span style="color: #a0a0a0; font-size: 0.8rem;"> complete</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)

    st.subheader("🌆 Dubai 2040 Urban Master Plan")

    col_m1, col_m2, col_m3 = st.columns(3)

    with col_m1:
        st.markdown("""
        <div class="feature-card">
            <div style="font-size: 2rem; margin-bottom: 10px;">🌳</div>
            <h4 style="color: #FFD700; margin: 0 0 10px 0;">60% Green Spaces</h4>
            <p style="color: #a0a0a0; font-size: 0.85rem;">Majority of city land dedicated to parks, recreation, and natural reserves</p>
        </div>
        """, unsafe_allow_html=True)

    with col_m2:
        st.markdown("""
        <div class="feature-card">
            <div style="font-size: 2rem; margin-bottom: 10px;">🏠</div>
            <h4 style="color: #FFD700; margin: 0 0 10px 0;">17,000 Affordable Units</h4>
            <p style="color: #a0a0a0; font-size: 0.85rem;">New affordable housing in Al Qusais, Al Leyan, and other emerging districts</p>
        </div>
        """, unsafe_allow_html=True)

    with col_m3:
        st.markdown("""
        <div class="feature-card">
            <div style="font-size: 2rem; margin-bottom: 10px;">🚶</div>
            <h4 style="color: #FFD700; margin: 0 0 10px 0;">20-Minute City</h4>
            <p style="color: #a0a0a0; font-size: 0.85rem;">80% of residents within walkable distance of daily needs and services</p>
        </div>
        """, unsafe_allow_html=True)

# ============================================================
# FOOTER
# ============================================================
st.markdown("""
<div class="section-divider"></div>
<div style="text-align: center; padding: 30px 0;">
    <p style="color: #666; font-size: 0.85rem;">
        Dubai Real Estate Analytics Dashboard | Data sourced from DLD, DXBInteract, Fitch Ratings, and market research<br>
        Built with Streamlit & Plotly | Last updated: May 2026
    </p>
    <p style="color: #FFD700; font-size: 0.8rem; margin-top: 10px;">
        🏙️ From Pearl Diving to Global Powerhouse — The Dubai Story Continues
    </p>
</div>
""", unsafe_allow_html=True)