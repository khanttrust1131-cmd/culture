import streamlit as st

# --- Data Definition ---
# Data structure for the interactive timeline
eras = {
    "Pre-Colonial Roots": {
        "desc": "Our indigenous identity expressed through weaving, epics, and connection to nature.",
        "icon": "🌿",
        "detail": "Before foreign influence arrived, we had a rich tradition of oral literature and intricate textiles that told the stories of our tribes, focusing on community and environment."
    },
    "Spanish Influence": {
        "desc": "The fusion of East and West in our architecture, religion, and town planning.",
        "icon": "⛪",
        "detail": "Centuries of colonization led to the adaptation of foreign styles, resulting in iconic structures like stone churches and Bahay na Bato structures."
    },
    "Modern Evolution": {
        "desc": "Today's dynamic blend of digital art, film, and OPM music.",
        "icon": "🎨",
        "detail": "The younger generation uses technology and contemporary mediums to express Filipino identity, proving that culture is dynamic and constantly evolving."
    }
}

# --- Streamlit Configuration and Styling ---
st.set_page_config(
    page_title="Philippine Culture Exhibit",
    page_icon="🇵🇭",
    layout="wide"
)

# Custom CSS for aesthetics and simplifying the look
st.markdown("""
    <style>
    .main {
        background-color: #FDFBF7; /* Light off-white background */
        color: #444;
        padding-top: 0 !important;
    }
    .stTabs [data-baseweb="tab-list"] button [data-testid="stMarkdownContainer"] p {
        font-size: 1.1em; /* Larger tab text */
        font-weight: bold;
    }
    .hero-header {
        background-color: #3C3C3C; /* Dark gray for header */
        padding: 60px 0;
        text-align: center;
        margin-bottom: 20px;
        border-radius: 0 0 20px 20px;
    }
    .hero-header h1 {
        font-size: 3.5rem;
        font-weight: bold;
        color: white;
        line-height: 1.1;
    }
    .highlight-text {
        color: #F97316; /* Orange highlight */
    }
    </style>
""", unsafe_allow_html=True)


# --- 1. Hero Section ---
with st.container():
    st.markdown("""
    <div class='hero-header'>
        <span style='color: #FB923C; text-transform: uppercase; font-size: 0.8rem; letter-spacing: 2px;'>Philippine Heritage</span>
        <h1>
            Diverse Identity, <br />
            <span class='highlight-text'>Shared Soul.</span>
        </h1>
        <p style='font-size: 1.25rem; color: #D4D4D4; margin-top: 10px;'>
            "Exploring the art and culture in the Philippines made us realize how much diverse our identity is."
        </p>
    </div>
    """, unsafe_allow_html=True)


# --- 2. Main Interface with Tabs ---
tab1, tab2, tab3 = st.tabs(["🏛️ Story of Adaptation", "🎨 Art as Storytelling", "❤️ Core Values"])

with tab1:
    st.header("A Story of Adaptation")
    st.markdown("""
    <p style="font-size: 1.15rem; color: #555;">
        From pre-colonial times to modern art, every era shows how the Filipino spirit adapts while keeping tradition alive.
    </p>
    """, unsafe_allow_html=True)

    st.divider()

    col_menu, col_detail = st.columns([1, 2])

    with col_menu:
        # Interactive selection panel
        active_era_title = st.radio(
            "Select an Era to Explore:", 
            list(eras.keys()), 
            index=0,
            key="era_selector"
        )

    with col_detail:
        era_data = eras[active_era_title]
        
        # Detail Card
        st.markdown(f"""
        <div style="background-color: white; padding: 30px; border-radius: 20px; box-shadow: 0 4px 12px rgba(0,0,0,0.05); min-height: 250px; border: 1px solid #eee;">
            <h3 style="color: #444; margin-top: 0; border-bottom: 2px solid #FDBA74; padding-bottom: 10px;">
                {era_data['icon']} {active_era_title}
            </h3>
            <p style="font-size: 1.2rem; font-style: italic; color: #666; margin-top: 15px;">
                "{era_data['desc']}"
            </p>
            <p style="color: #777; margin-top: 10px;">
                {era_data['detail']}
            </p>
        </div>
        """, unsafe_allow_html=True)


with tab2:
    st.header("More Than Creativity")
    st.markdown("""
        "Filipino art tells stories about our history, struggle, and values. Each piece reflects who we are as a people."
    """)
    st.divider()

    col_dance, col_arts = st.columns(2)

    with col_dance:
        st.markdown(f"""
        <div style="background-color: #FEE7E6; border: 1px solid #FCA5A5; color: #991B1B; padding: 25px; border-radius: 15px;">
            <p style="font-size: 1.5rem; font-weight: bold; margin-bottom: 5px;">💃 Traditional Dance</p>
            <p style="font-size: 1rem; color: #991B1B;">
                Like the <strong>Tinikling</strong>, our dances require grace amidst pressure—a perfect metaphor for our national resilience.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col_arts:
        st.markdown(f"""
        <div style="background-color: #DBEAFE; border: 1px solid #93C5FD; color: #1E40AF; padding: 25px; border-radius: 15px;">
            <p style="font-size: 1.5rem; font-weight: bold; margin-bottom: 5px;">🎨 Visual Arts</p>
            <p style="font-size: 1rem; color: #1E40AF;">Our National Artists capture the struggles and triumphs of the Filipino soul on canvas, preserving historical narratives.
            </p>
        </div>
        """, unsafe_allow_html=True)


with tab3:
    st.header("Unchanging Core Values")
    st.markdown("""
    "Even as we evolve, we still carry important values that define us."
    
    """)
    st.divider()
    
    # Value Cards
    v1, v2, v3 = st.columns(3)
    
    with v1:
        st.markdown(f"""
        <div style="background-color: #ECFDF5; border: 1px solid #A7F3D0; padding: 20px; border-radius: 10px;">
            <p style="font-size: 1.25rem; font-weight: bold; color: #065F46;">🤝 Bayanihan</p>
            <p style="color: #333; font-size: 0.95rem;">Communal unity and helping one another.</p>
        </div>
        """, unsafe_allow_html=True)

    with v2:
        st.markdown(f"""
        <div style="background-color: #FFFBEB; border: 1px solid #FCD34D; padding: 20px; border-radius: 10px;">
            <p style="font-size: 1.25rem; font-weight: bold; color: #92400E;">👨‍👩‍👧‍👦 Strong Family Ties</p>
            <p style="color: #333; font-size: 0.95rem;">The family remains the core social structure.</p>
        </div>
        """, unsafe_allow_html=True)

    with v3:
        st.markdown(f"""
        <div style="background-color: #F3E8FF; border: 1px solid #DDA6FF; padding: 20px; border-radius: 10px;">
            <p style="font-size: 1.25rem; font-weight: bold; color: #6B21A8;">🌟 Resilience & Respect</p>
            <p style="color: #333; font-size: 0.95rem;">Facing challenges with a smile and honoring elders.</p>
        </div>
        """, unsafe_allow_html=True)

# 4. Footer
st.markdown("---")
st.markdown("<p style='text-align: center; color: #888; padding-bottom: 20px;'>🇵🇭 Creative, Resilient, and Proud of our Heritage. | Built with Python Streamlit. Built by Joaquin Respicio and Ardrich Galiza </p>", unsafe_allow_html=True)