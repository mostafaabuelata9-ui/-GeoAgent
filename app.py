import streamlit as st
import time
import random

st.set_page_config(
    page_title="GeoAgent - الوكيل التعليمي الجغرافي",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

TIPS = [
    # Surveying tips
    "📐 **المساحة:** دقة التраверс تعتمد على ضبط الأجهزة ومراعاة الظروف الجوية",
    "📐 **المساحة:** مجموع الزوايا الداخلية في المضلع = (n-2) × 180°",
    "📐 **المساحة:** خطأ الإغلاق المسموح به في التраверس من الدرجة الأولى 1:10000",
    "📐 **المساحة:** تستخدم طريقة Height of Instrument لتسوية المسارات الطويلة",
    "📐 **المساحة:** دقة التثليث تعتمد على طول قاعدة المثلث ودقة قياس الزوايا",
    "📐 **Surveying:** 1 hectare = 10,000 m² = 10 dunams",
    "📐 **Surveying:** GNSS accuracy: Meter-level (single) to cm-level (RTK)",

    # GIS tips
    "🌍 **GIS:** الفرق بين Vector وRaster: الاتجاه يمثل الظواهر المتقطعة، الخلايا تمثل المستمرة",
    "🌍 **GIS:** تحليل التراكب (Overlay) هو أقوى أدوات التحليل المكاني",
    "🌍 **GIS:** الدقة المكانية تحدد أصغر مساحة يمكن تمثيلها في الخريطة",
    "🌍 **GIS:** Map Scale: كلما كان المقام أصغر، كانت الخريطة أكثر تفصيلاً",
    "🌍 **GIS:** WGS84 هو النظام الإحداثي العالمي الأكثر استخداماً",
    "🌍 **GIS:** Buffer analysis creates zones of specified distance around features",
    "🌍 **GIS:** Spatial interpolation predicts values at unsampled locations",

    # Cartography tips
    "🗺️ **الكارتوجرافيا:** خريطة ميركاتور تشوه المساحات عند القطبين",
    "🗺️ **الكارتوجرافيا:** جرينلاند تظهر بحجم أفريقيا في ميركاتور (أفريقيا أكبر بـ 14 مرة)",
    "🗺️ **الكارتوجرافيا:** كل الإسقاطات الخريطة تشوّه إما الشكل أو المساحة أو المسافة أو الاتجاه",
    "🗺️ **الكارتوجرافيا:** التدرج اللوني Sequential يستخدم للبيانات الكمية المتدرجة",
    "🗺️ **الكارتوجرافيا:** مقياس الرسم = المسافة على الخريطة / المسافة على الطبيعة",
    "🗺️ **Cartography:** Visual hierarchy guides the reader's eye through the map",
    "🗺️ **Cartography:** Thematic maps show data distribution, reference maps show location",

    # Image analysis tips
    "🛰️ **الاستشعار عن بعد:** NDVI = (NIR - Red) / (NIR + Red) — يقيس صحة الغطاء النباتي",
    "🛰️ **الاستشعار عن بعد:** الغطاء النباتي الصحي يعكس NIR بقوة ويمتص Red",
    "🛰️ **الاستشعار عن بعد:** القمر Landsat 9 يلتقط الأرض كل 16 يوماً بدقة 30 متراً",
    "🛰️ **الاستشعار عن بعد:** الأشعة تحت الحمراء الحرارية تقيس درجة حرارة سطح الأرض",
    "🛰️ **الاستشعار عن بعد:** التصنيف الخاضع للإشراف يحتاج إلى عينات تدريبية",
    "🛰️ **Remote Sensing:** Sentinel-2 provides 10m resolution every 5 days",
    "🛰️ **Remote Sensing:** Hyperspectral sensors have hundreds of narrow bands",
]

CHAT_REPLIES = {
    "مساحة": "أهلاً بك في قسم المساحة!\n\n"
             "المساحة هي علم قياس الأرض وتحديد المواقع النسبية والمطلقة للنقاط.\n\n"
             "**الفروع الرئيسية:**\n"
             "1. المساحة المستوية - للأراضي الصغيرة (تتجاهل كروية الأرض)\n"
             "2. المساحة الجيوديسية - للمساحات الكبيرة (تراعي كروية الأرض)\n"
             "3. المساحة التصويرية - من الصور الجوية والفضائية\n"
             "4. المساحة البحرية - للمسطحات المائية\n\n"
             "**الأجهزة المستخدمة:** total station, GPS/GNSS, مستوى (level), ثيودوليت",
    "gis": "مرحباً بك في نظام المعلومات الجغرافية!\n\n"
           "GIS هو نظام متكامل لإدخال، تخزين، معالجة، تحليل، وعرض البيانات المكانية.\n\n"
           "**المكونات الأساسية:**\n"
           "1. البيانات المكانية (Spatial Data)\n"
           "2. البيانات الوصفية (Attribute Data)\n"
           "3. البرمجيات (Software)\n"
           "4. الأجهزة (Hardware)\n"
           "5. الكوادر البشرية (People)\n\n"
           "**التحليلات المكانية الأساسية:**\n"
           "- Buffer (منطقة عازلة)\n"
           "- Overlay (تراكب)\n"
           "- Clip (قص)\n"
           "- Merge (دمج)\n"
           "- Intersect (تقاطع)",
    "خريطة": "الكارتوجرافيا هي فن وعلم صناعة الخرائط!\n\n"
             "**عناصر الخريطة الأساسية:**\n"
             "1. العنوان (Title)\n"
             "2. مفتاح الخريطة (Legend)\n"
             "3. مؤشر الشمال (North Arrow)\n"
             "4. مقياس الرسم (Scale Bar)\n"
             "5. الإطار (Neatline)\n"
             "6. شبكة الإحداثيات (Grid)\n"
             "7. المصادر والتوقيع (Credits)\n\n"
             "**مبادئ التصميم:** الوضوح، التباين، التوازن، التسلسل الهرمي",
    "صورة": "تحليل الصور والاستشعار عن بعد!\n\n"
            "**مكونات الصورة الفضائية:**\n"
            "- الدقة المكانية (Spatial Resolution)\n"
            "- الدقة الطيفية (Spectral Resolution)\n"
            "- الدقة الزمنية (Temporal Resolution)\n"
            "- الدقة الإشعاعية (Radiometric Resolution)\n\n"
            "**التطبيقات:**\n"
            "- رصد التغيرات البيئية\n"
            "- تقدير إنتاجية المحاصيل\n"
            "- اكتشاف التعديات على الأراضي\n"
            "- رسم الخرائط الجيولوجية\n"
            "- إدارة الكوارث الطبيعية",
    "مرحبا": "أهلاً وسهلاً بك في الوكيل التعليمي الجغرافي! 🌍\n\n"
             "أنا مساعدك التعليمي في:\n"
             "🗺️ هندسة المساحة\n"
             "🌍 تحليل GIS\n"
             "🗺️ الكارتوجرافيا ورسم الخرائط\n"
             "🛰️ تحليل الصور والاستشعار عن بعد\n\n"
             "يمكنك اختيار أي موضوع من القائمة الجانبية، أو اطرح سؤالك هنا!",
}


def init_session_state():
    if 'last_tip_time' not in st.session_state:
        st.session_state.last_tip_time = time.time()
    if 'current_tip' not in st.session_state:
        st.session_state.current_tip = random.choice(TIPS)
    if 'current_tip_index' not in st.session_state:
        st.session_state.current_tip_index = TIPS.index(st.session_state.current_tip)
    if 'page' not in st.session_state:
        st.session_state.page = "Home"
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []
    if 'last_activity' not in st.session_state:
        st.session_state.last_activity = time.time()


def check_tip_rotation():
    elapsed = time.time() - st.session_state.last_tip_time
    if elapsed >= 600:
        new_index = (st.session_state.current_tip_index + 1) % len(TIPS)
        st.session_state.current_tip = TIPS[new_index]
        st.session_state.current_tip_index = new_index
        st.session_state.last_tip_time = time.time()
        st.rerun()


def update_activity():
    st.session_state.last_activity = time.time()


def main():
    init_session_state()
    check_tip_rotation()

    with st.sidebar:
        st.markdown("""
        <div style='text-align: center; padding: 0.5rem; background: linear-gradient(135deg, #1a1a2e, #16213e); border-radius: 10px; margin-bottom: 1rem;'>
            <h2 style='color: #e94560; margin: 0;'>🌍 GeoAgent</h2>
            <p style='color: #a0a0a0; font-size: 0.8rem; margin: 0;'>الوكيل التعليمي الجغرافي</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("### 📋 Modules")
        pages = {
            "🏠 Home": "Home",
            "🗺️ Surveying": "Surveying",
            "🌍 GIS Analysis": "GIS",
            "🗺️ Cartography": "Cartography",
            "🛰️ Image Analysis": "Image Analysis",
        }

        for label, page in pages.items():
            if st.button(label, key=f"nav_{page}", use_container_width=True,
                         type="secondary" if st.session_state.page != page else "primary"):
                st.session_state.page = page
                update_activity()
                st.rerun()

        st.markdown("---")

        st.markdown("### 💡 Tip of the Session")
        tip_placeholder = st.empty()
        with tip_placeholder.container():
            st.info(st.session_state.current_tip)
            elapsed_min = int((time.time() - st.session_state.last_tip_time) / 60)
            remaining = max(0, 10 - elapsed_min)
            st.caption(f"🔄 Next tip in ~{remaining} min")

        if st.button("🔄 New Tip Now", use_container_width=True):
            new_index = (st.session_state.current_tip_index + random.randint(1, 5)) % len(TIPS)
            st.session_state.current_tip = TIPS[new_index]
            st.session_state.current_tip_index = new_index
            st.session_state.last_tip_time = time.time()
            st.rerun()

        st.markdown("---")
        st.markdown("### ⏱️ Session Info")
        st.caption(f"Active since: {time.strftime('%H:%M:%S', time.localtime(st.session_state.last_activity))}")

    render_page()


def render_page():
    page = st.session_state.page

    if page == "Home":
        show_home()
    elif page == "Surveying":
        from modules.surveying import show_surveying_menu
        show_surveying_menu()
    elif page == "GIS":
        from modules.gis_analysis import show_gis_menu
        show_gis_menu()
    elif page == "Cartography":
        from modules.cartography import show_cartography_menu
        show_cartography_menu()
    elif page == "Image Analysis":
        from modules.image_analysis import show_image_menu
        show_image_menu()


def show_home():
    col1, col2 = st.columns([2, 1])

    with col1:
        st.markdown("""
        <div style='padding: 2rem;'>
            <h1 style='font-size: 2.5rem; color: #2c3e50;'>🌍 GeoAgent</h1>
            <h2 style='color: #7f8c8d; font-weight: 300;'>الوكيل التعليمي التفاعلي لهندسة المساحة ونظم المعلومات الجغرافية</h2>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        ## 🎯 What is GeoAgent?

        An intelligent **educational agent** designed for professionals and students in:
        """)

        cards = st.columns(4)
        cards_data = [
            ("🗺️", "Surveying\nEngineering", "Traverse, leveling, COGO, area calculations with interactive tools"),
            ("🌍", "GIS\nAnalysis", "Spatial analysis, queries, data models, and interactive maps"),
            ("🗺️", "Cartography\n& Mapping", "Map projections, design principles, symbology, and layout"),
            ("🛰️", "Image\nAnalysis", "Remote sensing, NDVI, filtering, classification techniques"),
        ]

        for i, (emoji, title, desc) in enumerate(cards_data):
            with cards[i]:
                st.markdown(f"""
                <div style='background: linear-gradient(135deg, #f8f9fa, #e9ecef); padding: 1rem; border-radius: 10px; text-align: center; height: 160px;'>
                    <div style='font-size: 2rem;'>{emoji}</div>
                    <h4 style='margin: 0.5rem 0;'>{title}</h4>
                    <p style='font-size: 0.75rem; color: #666;'>{desc}</p>
                </div>
                """, unsafe_allow_html=True)

        st.markdown("---")
        st.markdown("""
        ### ✨ Features
        - ✅ **Interactive calculations** - Traverse, leveling, area, COGO
        - ✅ **Live visualizations** - Maps, charts, image processing
        - ✅ **Educational content** - Comprehensive lessons in all 4 domains
        - ✅ **Smart agent** - Ask questions and get expert answers
        - ✅ **💡 Tips every 10 minutes** - Continuous learning
        """)

    with col2:
        st.markdown("""
        <div style='background: linear-gradient(135deg, #2c3e50, #3498db); padding: 1.5rem; border-radius: 15px; color: white; margin-top: 2rem;'>
            <h3 style='text-align: center;'>💬 Chat with the Agent</h3>
        </div>
        """, unsafe_allow_html=True)

        chat_container = st.container()
        with chat_container:
            for msg in st.session_state.chat_history[-6:]:
                if msg['role'] == 'user':
                    st.markdown(f"""
                    <div style='background: #e8f4fd; padding: 0.5rem 1rem; border-radius: 15px 15px 5px 15px; margin: 0.5rem 0; text-align: right;'>
                        <b>You:</b> {msg['content']}
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f"""
                    <div style='background: #f0f0f0; padding: 0.5rem 1rem; border-radius: 15px 15px 15px 5px; margin: 0.5rem 0;'>
                        <b>🤖 GeoAgent:</b> {msg['content']}
                    </div>
                    """, unsafe_allow_html=True)

        with st.form(key="chat_form", clear_on_submit=True):
            user_input = st.text_input("Ask about surveying, GIS, cartography, or remote sensing:", placeholder="e.g., What is traverse surveying?")
            submitted = st.form_submit_button("Send", use_container_width=True)

            if submitted and user_input:
                st.session_state.chat_history.append({'role': 'user', 'content': user_input})
                update_activity()

                reply = get_ai_reply(user_input)
                st.session_state.chat_history.append({'role': 'bot', 'content': reply})

                elapsed_min = int((time.time() - st.session_state.last_tip_time) / 60)
                if elapsed_min >= 10:
                    check_tip_rotation()

                st.rerun()

        st.markdown("---")
        st.markdown("""
        <div style='font-size: 0.8rem; color: #95a5a6; text-align: center;'>
            <b>Quick keywords:</b><br>
            مساحة, GIS, خريطة, صورة, traverse, NDVI, projection
        </div>
        """, unsafe_allow_html=True)


def get_ai_reply(query):
    q = query.lower().strip()

    for keyword, reply in CHAT_REPLIES.items():
        if keyword in q:
            return reply

    if any(w in q for w in ['traverse', 'trav', 'triverse']):
        return ("**Traverse Surveying:**\n\n"
                "A traverse is a series of connected lines whose lengths and directions are measured.\n\n"
                "**Types:**\n"
                "- **Closed Traverse:** Returns to starting point or known points\n"
                "- **Open Traverse:** Does not close\n\n"
                "**Calculations:** Angle adjustment → Bearing → Latitude/Departure → Closure → Adjustment\n\n"
                "Try our **Traverse Calculator** in the Surveying module!")

    if any(w in q for w in ['ndvi', 'vegetation', 'vegetation index']):
        return ("**NDVI - Normalized Difference Vegetation Index**\n\n"
                "**Formula:** NDVI = (NIR - Red) / (NIR + Red)\n\n"
                "**Interpretation:**\n"
                "- > 0.3: Dense healthy vegetation\n"
                "- 0.1 - 0.3: Sparse vegetation\n"
                "- 0 - 0.1: Bare soil / Built-up\n"
                "- < 0: Water, clouds\n\n"
                "Try the **NDVI Calculator** in the Image Analysis module!")

    if any(w in q for w in ['buffer', 'buffer zone']):
        return ("**Buffer Analysis** creates zones of specified distance around geographic features.\n\n"
                "**Uses:**\n"
                "- Proximity analysis (e.g., 500m from river)\n"
                "- Environmental impact assessment\n"
                "- Service area mapping\n"
                "- Noise zone mapping\n\n"
                "Try it in the **GIS Analysis** module!")

    if any(w in q for w in ['projection', 'project', 'map projection']):
        return ("**Map Projections** transform the 3D Earth onto a 2D surface.\n\n"
                "**All projections distort!** Types of distortion:\n"
                "1. **Conformal** - Preserves shape (Mercator)\n"
                "2. **Equal-area** - Preserves area (Mollweide)\n"
                "3. **Equidistant** - Preserves distance from center\n"
                "4. **Azimuthal** - Preserves direction from center\n\n"
                "Explore in the **Cartography** module!")

    if any(w in q for w in ['level', 'leveling', 'تسوية']):
        return ("**Leveling** determines elevation differences between points.\n\n"
                "**Methods:**\n"
                "1. **Height of Instrument (HI):** HI = BM + BS → RL = HI - FS\n"
                "2. **Rise and Fall:** Direct difference between readings\n\n"
                "**Accuracy:** ±5mm per km for precise leveling\n\n"
                "Try the **Leveling Calculator** in the Surveying module!")

    if any(w in q for w in ['hello', 'hi', 'hey', 'marhaba', 'اهلا', 'السلام']):
        return CHAT_REPLIES["مرحبا"]

    return ("شكراً لسؤالك! 😊\n\n"
            "يمكنك استخدام الأقسام التالية للحصول على إجابة مفصلة:\n"
            "🗺️ **Surveying** - لحسابات المساحة والمقاطع\n"
            "🌍 **GIS Analysis** - للتحليلات المكانية والخرائط التفاعلية\n"
            "🗺️ **Cartography** - لتصميم الخرائط والإسقاطات\n"
            "🛰️ **Image Analysis** - لتحليل الصور ومعالجتها\n\n"
            "أو اكتب كلمة مفتاحية مثل: مساحة، GIS، خريطة، صورة، traverse، NDVI")


if __name__ == "__main__":
    main()
