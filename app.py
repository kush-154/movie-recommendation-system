import requests
import streamlit as st

# =============================
# CONFIG
# =============================
API_BASE = "http://127.0.0.1:8000"
TMDB_IMG_500 = "https://image.tmdb.org/t/p/w500"
TMDB_IMG_ORIGINAL = "https://image.tmdb.org/t/p/original"

st.set_page_config(
    page_title="CineMatch",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =============================
# STYLES
# =============================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap');
* { font-family: 'Poppins', sans-serif !important; }
.stApp { background: #0a0a0f; color: #fff; }
.block-container { padding: 1.5rem 2.5rem; max-width: 1400px; }
#MainMenu, footer, header { visibility: hidden; }

/* HERO */
.hero {
    background: linear-gradient(135deg, #0d0d1a 0%, #1a0a0a 50%, #1a0d00 100%);
    border: 1px solid rgba(229,9,20,0.25);
    border-radius: 24px;
    padding: 3rem 2rem;
    text-align: center;
    margin-bottom: 2rem;
    position: relative;
    overflow: hidden;
}
.hero::before {
    content: '';
    position: absolute;
    inset: 0;
    background: radial-gradient(ellipse at center, rgba(229,9,20,0.07) 0%, transparent 70%);
}
.hero h1 {
    font-size: 3rem;
    font-weight: 800;
    background: linear-gradient(135deg, #e50914 0%, #ff6b35 60%, #ffd700 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin: 0 0 0.4rem 0;
    position: relative;
}
.hero p {
    color: rgba(255,255,255,0.6);
    font-size: 1.05rem;
    font-weight: 300;
    margin: 0;
    position: relative;
}

/* SEARCH */
.stTextInput > div > div > input {
    background: #13131f !important;
    border: 2px solid rgba(229,9,20,0.3) !important;
    border-radius: 50px !important;
    color: white !important;
    padding: 14px 26px !important;
    font-size: 1rem !important;
    transition: all 0.3s !important;
}
.stTextInput > div > div > input:focus {
    border-color: #e50914 !important;
    box-shadow: 0 0 0 3px rgba(229,9,20,0.12) !important;
}
.stTextInput > div > div > input::placeholder {
    color: rgba(255,255,255,0.35) !important;
}
label[data-testid="stWidgetLabel"] { display: none !important; }

/* MOVIE CARD */
.mcard {
    background: #13131f;
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 14px;
    overflow: hidden;
    transition: transform 0.3s ease, box-shadow 0.3s ease, border-color 0.3s ease;
    position: relative;
    display: block;
    text-decoration: none !important;
}
a.mcard-link { display: block; text-decoration: none !important; }
a.mcard-link:hover .mcard {
    transform: translateY(-8px);
    box-shadow: 0 16px 40px rgba(229,9,20,0.25);
    border-color: rgba(229,9,20,0.5);
}
a.mcard-link:hover .card-overlay { opacity: 1; }
.card-overlay {
    position: absolute;
    inset: 0;
    background: linear-gradient(to top, rgba(160,0,10,0.92) 0%, rgba(229,9,20,0.35) 45%, transparent 75%);
    opacity: 0;
    transition: opacity 0.3s ease;
    border-radius: 14px;
    display: flex;
    align-items: flex-end;
    justify-content: center;
    padding-bottom: 56px;
    pointer-events: none;
}
.overlay-text {
    color: #fff;
    font-weight: 700;
    font-size: 0.95rem;
    letter-spacing: 0.5px;
    text-shadow: 0 2px 6px rgba(0,0,0,0.7);
    background: rgba(229,9,20,0.8);
    padding: 6px 18px;
    border-radius: 20px;
    border: 1px solid rgba(255,255,255,0.25);
}
.mcard-body { padding: 10px; }
.mcard-title {
    color: #fff;
    font-size: 0.85rem;
    font-weight: 600;
    text-align: center;
    min-height: 38px;
    display: flex;
    align-items: center;
    justify-content: center;
    line-height: 1.3;
    margin-bottom: 6px;
}
.no-poster {
    height: 260px;
    background: linear-gradient(135deg,#1a1a2e,#0f3460);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 3rem;
    border-radius: 14px 14px 0 0;
}
.badge-row { display:flex; justify-content:center; gap:6px; flex-wrap:wrap; margin-bottom:6px; }
.badge { padding: 3px 10px; border-radius: 20px; font-size: 0.75rem; font-weight: 700; }
.badge-yellow { background: linear-gradient(135deg,#f59e0b,#d97706); color:#000; }
.badge-green  { background: linear-gradient(135deg,#10b981,#059669); color:#fff; }
.badge-red    { background: linear-gradient(135deg,#e50914,#b91c1c); color:#fff; }

/* SECTION TITLE */
.sec-title {
    font-size: 1.4rem;
    font-weight: 700;
    color: #fff;
    margin: 2rem 0 1.2rem 0;
    display: flex;
    align-items: center;
    gap: 10px;
}
.sec-title::after {
    content: '';
    flex: 1;
    height: 2px;
    background: linear-gradient(90deg,#e50914,transparent);
    border-radius: 2px;
}

/* DETAIL PAGE */
.detail-hero {
    position: relative;
    border-radius: 24px;
    overflow: hidden;
    margin-bottom: 2rem;
    min-height: 120px;
}
.detail-backdrop {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    object-fit: cover;
    filter: brightness(0.25) blur(2px);
    border-radius: 24px;
}
.detail-hero-content {
    position: relative;
    z-index: 2;
    padding: 2.5rem;
    display: flex;
    gap: 2rem;
    align-items: flex-start;
}
.detail-poster {
    width: 200px;
    min-width: 200px;
    border-radius: 16px;
    box-shadow: 0 8px 32px rgba(0,0,0,0.6);
}
.detail-info { flex: 1; }
.detail-title {
    font-size: 2.5rem;
    font-weight: 800;
    color: #fff;
    line-height: 1.2;
    margin-bottom: 0.5rem;
}
.detail-tagline {
    color: rgba(255,255,255,0.5);
    font-style: italic;
    font-size: 1rem;
    margin-bottom: 1rem;
}
.detail-overview {
    color: rgba(255,255,255,0.75);
    font-size: 0.97rem;
    line-height: 1.9;
    font-weight: 300;
    margin: 1rem 0;
}
.genre-tag {
    background: rgba(229,9,20,0.12);
    border: 1px solid rgba(229,9,20,0.35);
    color: #ff6b6b;
    padding: 5px 14px;
    border-radius: 20px;
    font-size: 0.82rem;
    font-weight: 500;
    display: inline-block;
    margin: 3px;
}
.stat-box {
    background: rgba(0,0,0,0.4);
    border: 1px solid rgba(229,9,20,0.2);
    border-radius: 14px;
    padding: 1.2rem;
    text-align: center;
    backdrop-filter: blur(10px);
}
.stat-val { font-size: 1.5rem; font-weight: 700; color: #e50914; }
.stat-lbl { font-size: 0.78rem; color: rgba(255,255,255,0.5); margin-top: 3px; }

/* META ROW */
.meta-row {
    display: flex;
    flex-wrap: wrap;
    gap: 16px;
    margin: 1rem 0;
    align-items: center;
}
.meta-item {
    color: rgba(255,255,255,0.65);
    font-size: 0.9rem;
    display: flex;
    align-items: center;
    gap: 5px;
}

/* CAST CARD */
.cast-card {
    background: #13131f;
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 12px;
    overflow: hidden;
    text-align: center;
    padding-bottom: 10px;
}
.cast-name {
    color: #fff;
    font-size: 0.82rem;
    font-weight: 600;
    padding: 8px 6px 2px 6px;
    line-height: 1.3;
}
.cast-char {
    color: rgba(255,255,255,0.45);
    font-size: 0.75rem;
    padding: 0 6px;
}

/* BUTTONS */
.stButton > button {
    background: linear-gradient(135deg,#e50914,#b91c1c) !important;
    color: white !important;
    border: none !important;
    border-radius: 30px !important;
    font-weight: 600 !important;
    font-size: 0.85rem !important;
    padding: 8px 20px !important;
    transition: all 0.3s !important;
    width: 100% !important;
}
.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 6px 20px rgba(229,9,20,0.35) !important;
}

/* TABS */
.stTabs [data-baseweb="tab-list"] {
    background: #13131f;
    border-radius: 14px;
    padding: 5px;
    gap: 4px;
    border: 1px solid rgba(255,255,255,0.07);
}
.stTabs [data-baseweb="tab"] {
    border-radius: 10px;
    padding: 9px 22px;
    color: rgba(255,255,255,0.55) !important;
    font-weight: 500;
}
.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg,#e50914,#b91c1c) !important;
    color: #fff !important;
}

/* PROGRESS BAR (rating) */
.rating-bar-bg {
    background: rgba(255,255,255,0.1);
    border-radius: 10px;
    height: 8px;
    width: 100%;
    margin-top: 4px;
}
.rating-bar-fill {
    height: 8px;
    border-radius: 10px;
    background: linear-gradient(90deg,#e50914,#ffd700);
}

/* SIDEBAR */
[data-testid="stSidebar"] {
    background: #0d0d1a !important;
    border-right: 1px solid rgba(229,9,20,0.2) !important;
}
[data-testid="stSidebar"] * { color: white !important; }

/* SCROLLBAR */
::-webkit-scrollbar { width: 5px; }
::-webkit-scrollbar-track { background: #0a0a0f; }
::-webkit-scrollbar-thumb { background: #e50914; border-radius: 3px; }

hr { border:none; height:1px; background:linear-gradient(90deg,transparent,rgba(229,9,20,0.4),transparent); margin:1.5rem 0; }
.stAlert { background: rgba(229,9,20,0.08) !important; border: 1px solid rgba(229,9,20,0.25) !important; border-radius: 12px !important; }
.stSelectbox > div > div { background: #13131f !important; border: 1px solid rgba(229,9,20,0.3) !important; border-radius: 12px !important; color: white !important; }
.stSpinner > div { border-top-color: #e50914 !important; }
</style>
""", unsafe_allow_html=True)


# =============================
# SESSION STATE
# =============================
for k, v in {
    "view": "home",
    "selected_tmdb_id": None,
    "selected_title": "",
    "search_history": [],
    "home_category": "popular",
}.items():
    if k not in st.session_state:
        st.session_state[k] = v

# restore from query params
qp_view = st.query_params.get("view")
qp_id   = st.query_params.get("id")
if qp_view == "details" and qp_id:
    try:
        st.session_state.view = "details"
        st.session_state.selected_tmdb_id = int(qp_id)
    except:
        pass


# =============================
# ROUTING
# =============================
def goto_home():
    st.session_state.view = "home"
    st.query_params.clear()
    st.rerun()

def goto_details(tmdb_id: int, title: str = ""):
    st.session_state.view = "details"
    st.session_state.selected_tmdb_id = int(tmdb_id)
    st.session_state.selected_title = title
    st.query_params["view"] = "details"
    st.query_params["id"] = str(tmdb_id)
    st.rerun()


# =============================
# API FUNCTIONS
# =============================
@st.cache_data(ttl=300, show_spinner=False)
def api_home(category: str = "popular") -> list:
    try:
        r = requests.get(f"{API_BASE}/home", params={"category": category, "limit": 24}, timeout=15)
        return r.json() if r.ok else []
    except:
        return []

@st.cache_data(ttl=120, show_spinner=False)
def api_tmdb_search(query: str, page: int = 1) -> dict:
    try:
        r = requests.get(f"{API_BASE}/tmdb/search", params={"query": query, "page": page}, timeout=15)
        return r.json() if r.ok else {}
    except:
        return {}

@st.cache_data(ttl=300, show_spinner=False)
def api_movie_details(tmdb_id: int) -> dict:
    try:
        r = requests.get(f"{API_BASE}/movie/id/{tmdb_id}", timeout=15)
        return r.json() if r.ok else {}
    except:
        return {}

@st.cache_data(ttl=300, show_spinner=False)
def api_tfidf_recs(title: str) -> dict:
    try:
        r = requests.get(f"{API_BASE}/movie/search", params={"query": title, "tfidf_top_n": 12, "genre_limit": 12}, timeout=20)
        return r.json() if r.ok else {}
    except:
        return {}

@st.cache_data(ttl=300, show_spinner=False)
def api_genre_recs(tmdb_id: int) -> list:
    try:
        r = requests.get(f"{API_BASE}/recommend/genre", params={"tmdb_id": tmdb_id, "limit": 18}, timeout=15)
        return r.json() if r.ok else []
    except:
        return []

def parse_tmdb_results(data: dict, limit: int = 20) -> list:
    results = data.get("results", [])[:limit]
    return [
        {
            "tmdb_id": m.get("id"),
            "title": m.get("title", "Untitled"),
            "poster_url": f"{TMDB_IMG_500}{m['poster_path']}" if m.get("poster_path") else None,
            "vote_average": m.get("vote_average"),
            "release_date": m.get("release_date", ""),
        }
        for m in results
    ]


# =============================
# UI COMPONENTS
# =============================
def render_card(title, poster, rating=None, score=None, year="", tmdb_id=None):
    img = f"<img src='{poster}' style='width:100%;display:block;border-radius:14px 14px 0 0;'>" if poster else "<div class='no-poster'>🎬</div>"
    badges = ""
    if rating:
        try:
            badges += f"<span class='badge badge-yellow'>⭐ {float(rating):.1f}</span>"
        except:
            pass
    if score:
        try:
            badges += f"<span class='badge badge-green'>🎯 {float(score):.2f}</span>"
        except:
            pass
    if year:
        yr = str(year)[:4]
        if yr.isdigit():
            badges += f"<span class='badge badge-red'>📅 {yr}</span>"
    badge_row = f"<div class='badge-row'>{badges}</div>" if badges else ""
    card_html = f"""
    <div class='mcard'>
        {img}
        <div class='card-overlay'><span class='overlay-text'>🎬 View Details</span></div>
        <div class='mcard-body'>
            <div class='mcard-title'>{title}</div>
            {badge_row}
        </div>
    </div>"""
    if tmdb_id:
        return f"<a href='?view=details&id={tmdb_id}' target='_self' class='mcard-link' style='text-decoration:none;'>{card_html}</a>"
    return card_html

def poster_grid(cards: list, cols: int = 5, key_prefix: str = "g", show_score: bool = False):
    if not cards:
        st.info("🎬 No movies found.")
        return
    rows = (len(cards) + cols - 1) // cols
    idx = 0
    for _ in range(rows):
        colset = st.columns(cols, gap="small")
        for ci in range(cols):
            if idx >= len(cards):
                break
            m = cards[idx]; idx += 1
            with colset[ci]:
                st.markdown(render_card(
                    m.get("title", "Untitled"),
                    m.get("poster_url"),
                    m.get("vote_average"),
                    m.get("score") if show_score else None,
                    m.get("release_date", ""),
                    tmdb_id=m.get("tmdb_id")
                ), unsafe_allow_html=True)

def rating_bar(value: float, max_val: float = 10.0):
    pct = min(int((value / max_val) * 100), 100)
    st.markdown(f"""
    <div class='rating-bar-bg'>
        <div class='rating-bar-fill' style='width:{pct}%;'></div>
    </div>
    """, unsafe_allow_html=True)

def render_welcome():
    for col, (icon, title, desc) in zip(
        st.columns(4, gap="medium"),
        [
            ("🔍","Search","Find any movie instantly"),
            ("🤖","AI Picks","TF-IDF similarity engine"),
            ("🎭","By Genre","Same genre recommendations"),
            ("🌐","Live Data","Powered by TMDB API"),
        ]
    ):
        with col:
            st.markdown(f"""
            <div class='stat-box' style='padding:1.5rem;'>
                <div style='font-size:2rem;margin-bottom:0.6rem;'>{icon}</div>
                <div style='font-weight:700;font-size:0.95rem;color:#fff;margin-bottom:0.3rem;'>{title}</div>
                <div style='color:rgba(255,255,255,0.45);font-size:0.82rem;'>{desc}</div>
            </div>""", unsafe_allow_html=True)


# =============================
# SERVER CHECK
# =============================
def check_server():
    try:
        return requests.get(f"{API_BASE}/docs", timeout=3).ok
    except:
        return False

if not check_server():
    st.markdown("""
    <div class='hero'>
        <h1>🎬 CineMatch</h1>
        <p>AI-powered movie recommendations</p>
    </div>
    """, unsafe_allow_html=True)
    st.error("""
    ❌ **Backend server is not running!**

    Open a terminal and run:
    ```
    uvicorn main:app --reload
    ```
    Then refresh this page.
    """)
    st.stop()


# =============================
# SIDEBAR
# =============================
with st.sidebar:
    st.markdown("## 🎬 CineMatch")
    st.divider()
    if st.button("🏠 Home", use_container_width=True):
        goto_home()
    st.divider()
    st.markdown("**📂 Browse**")
    cat = st.selectbox("Category", options=["popular","top_rated","trending","upcoming","now_playing"],
        format_func=lambda x: {"popular":"🔥 Popular","top_rated":"⭐ Top Rated","trending":"📈 Trending",
                                "upcoming":"🎟️ Upcoming","now_playing":"🎦 Now Playing"}.get(x, x),
        label_visibility="collapsed")
    if st.button("Browse", use_container_width=True):
        st.session_state.home_category = cat
        st.session_state.view = "browse"
        st.rerun()
    st.divider()
    if st.session_state.search_history:
        st.markdown("**🕘 Recent**")
        for h in reversed(st.session_state.search_history[-5:]):
            if st.button(f"🔍 {h[:20]}", key=f"hist_{h}", use_container_width=True):
                st.session_state._pending_search = h
                st.rerun()
    st.divider()
    st.markdown("<div style='color:rgba(255,255,255,0.4);font-size:0.78rem;line-height:1.8;'>🎬 TF-IDF content filtering<br>🌐 TMDB real-time data<br>🤖 Cosine similarity engine</div>", unsafe_allow_html=True)


# =============================
# HERO
# =============================
st.markdown("""
<div class='hero'>
    <h1>🎬 CineMatch</h1>
    <p>AI-powered movie recommendations — search, discover, explore</p>
</div>
""", unsafe_allow_html=True)


# =============================
# SEARCH BAR
# =============================
_, sc, _ = st.columns([1, 3, 1])
with sc:
    keyword = st.text_input("s", placeholder="🔍  Search any movie... e.g. Inception, Avengers", label_visibility="collapsed")

if keyword and len(keyword.strip()) >= 2:
    kw = keyword.strip()
    if kw not in st.session_state.search_history:
        st.session_state.search_history.append(kw)
    with st.spinner("Searching..."):
        raw  = api_tmdb_search(kw)
        cards = parse_tmdb_results(raw, limit=20)
    total = raw.get("total_results", len(cards))
    st.markdown(f"<div class='sec-title'>🔍 \"{kw}\" <span style='font-size:0.9rem;color:rgba(255,255,255,0.4);font-weight:400;'>— {total} results</span></div>", unsafe_allow_html=True)
    if cards:
        poster_grid(cards, cols=5, key_prefix="srch")
    else:
        st.warning("No results found.")
    st.stop()


# =============================
# VIEW: HOME
# =============================
if st.session_state.view == "home":
    render_welcome()
    for label, cat, prefix in [
        ("🔥 Popular Right Now", "popular",   "pop"),
        ("📈 Trending Today",    "trending",  "trnd"),
        ("⭐ Top Rated",         "top_rated", "top"),
    ]:
        st.markdown(f"<div class='sec-title'>{label}</div>", unsafe_allow_html=True)
        with st.spinner(f"Loading {label}..."):
            cards = api_home(cat)
        poster_grid(cards, cols=6, key_prefix=prefix)


# =============================
# VIEW: BROWSE
# =============================
elif st.session_state.view == "browse":
    cat   = st.session_state.home_category
    label = {"popular":"🔥 Popular","top_rated":"⭐ Top Rated","trending":"📈 Trending",
             "upcoming":"🎟️ Upcoming","now_playing":"🎦 Now Playing"}.get(cat, cat)
    col_b, _ = st.columns([1,6])
    with col_b:
        if st.button("← Back"): goto_home()
    st.markdown(f"<div class='sec-title'>{label}</div>", unsafe_allow_html=True)
    with st.spinner(f"Loading {label}..."):
        cards = api_home(cat)
    poster_grid(cards, cols=6, key_prefix="browse")


# =============================
# VIEW: DETAILS
# =============================
elif st.session_state.view == "details":
    tmdb_id = st.session_state.selected_tmdb_id

    col_b, _ = st.columns([1, 6])
    with col_b:
        if st.button("← Back"):
            goto_home()

    with st.spinner("Loading movie details..."):
        data = api_movie_details(tmdb_id)

    if not data:
        st.error("❌ Could not load movie details.")
        st.stop()

    # ── pull fields ──
    title     = data.get("title", "Untitled")
    overview  = data.get("overview", "No overview available.")
    genres    = data.get("genres", [])
    release   = data.get("release_date", "")
    year      = release[:4] if release else "N/A"
    rating    = data.get("vote_average") or 0
    votes     = data.get("vote_count") or 0
    runtime   = data.get("runtime")
    tagline   = data.get("tagline", "")
    poster    = data.get("poster_url")
    backdrop  = data.get("backdrop_url")
    cast      = data.get("cast", [])        # list of {name, character, profile_url}
    directors = data.get("directors", [])   # list of names

    # ── HERO with backdrop ──
    st.markdown("<div class='detail-hero'>", unsafe_allow_html=True)
    if backdrop:
        st.markdown(f"<img class='detail-backdrop' src='{backdrop}'>", unsafe_allow_html=True)
    st.markdown("<div class='detail-hero-content'>", unsafe_allow_html=True)

    left, right = st.columns([1, 3], gap="large")

    with left:
        if poster:
            st.image(poster, use_container_width=True)
        else:
            st.markdown("<div class='no-poster' style='height:300px;border-radius:16px;'>🎬</div>", unsafe_allow_html=True)

    with right:
        # Title
        st.markdown(f"<div class='detail-title'>{title}</div>", unsafe_allow_html=True)

        # Tagline
        if tagline:
            st.markdown(f"<div class='detail-tagline'>\" {tagline} \"</div>", unsafe_allow_html=True)

        # Genres
        if genres:
            g_html = "".join([f"<span class='genre-tag'>{g['name'] if isinstance(g, dict) else g}</span>" for g in genres])
            st.markdown(f"<div style='margin-bottom:1rem;'>{g_html}</div>", unsafe_allow_html=True)

        # Meta row
        meta = []
        if year != "N/A":   meta.append(f"📅 {year}")
        if runtime:          meta.append(f"⏱️ {runtime} min")
        if directors:        meta.append(f"🎬 {', '.join(directors[:2])}")
        if votes:            meta.append(f"🗳️ {int(votes):,} votes")
        if meta:
            meta_html = "  ·  ".join([f"<span class='meta-item'>{m}</span>" for m in meta])
            st.markdown(f"<div class='meta-row'>{meta_html}</div>", unsafe_allow_html=True)

        # Rating bar
        if rating:
            st.markdown(f"""
            <div style='margin:1rem 0;'>
                <div style='display:flex;justify-content:space-between;margin-bottom:4px;'>
                    <span style='color:rgba(255,255,255,0.6);font-size:0.85rem;'>TMDB Rating</span>
                    <span style='color:#ffd700;font-weight:700;font-size:1.1rem;'>⭐ {float(rating):.1f} / 10</span>
                </div>
                <div class='rating-bar-bg'>
                    <div class='rating-bar-fill' style='width:{min(int(float(rating)*10),100)}%;'></div>
                </div>
            </div>
            """, unsafe_allow_html=True)

        # Stats row
        s1, s2, s3, s4 = st.columns(4)
        for col, val, lbl in zip(
            [s1, s2, s3, s4],
            [f"⭐ {float(rating):.1f}", f"📅 {year}", f"⏱️ {runtime or 'N/A'}", f"🗳️ {int(votes):,}"],
            ["Rating", "Year", "Runtime", "Votes"]
        ):
            with col:
                st.markdown(f"""
                <div class='stat-box'>
                    <div class='stat-val' style='font-size:1.1rem;'>{val}</div>
                    <div class='stat-lbl'>{lbl}</div>
                </div>""", unsafe_allow_html=True)

        # Overview
        st.markdown(f"<div class='detail-overview'>{overview}</div>", unsafe_allow_html=True)

    st.markdown("</div></div>", unsafe_allow_html=True)

    # ── CAST ──
    if cast:
        st.markdown("<div class='sec-title'>🎭 Cast</div>", unsafe_allow_html=True)
        cast_cols = st.columns(min(len(cast[:8]), 8), gap="small")
        for col, member in zip(cast_cols, cast[:8]):
            with col:
                profile = member.get("profile_url")
                name    = member.get("name", "")
                char    = member.get("character", "")
                st.markdown(f"""
                <div class='cast-card'>
                    {'<img src="'+profile+'" style="width:100%;border-radius:12px 12px 0 0;">' if profile else '<div class="no-poster" style="height:120px;font-size:2rem;">👤</div>'}
                    <div class='cast-name'>{name}</div>
                    <div class='cast-char'>{char}</div>
                </div>""", unsafe_allow_html=True)

    # ── RECOMMENDATIONS ──
    st.markdown("<div class='sec-title'>🎯 You Might Also Like</div>", unsafe_allow_html=True)
    tab1, tab2 = st.tabs(["🤖 AI Similar (TF-IDF)", "🎭 Same Genre"])

    with tab1:
        with st.spinner("Fetching AI recommendations..."):
            bundle      = api_tfidf_recs(title)
            tfidf_items = bundle.get("tfidf_recommendations", [])
        tfidf_cards = []
        for item in tfidf_items:
            card = item.get("tmdb") or {}
            if card:
                card["score"] = item.get("score", 0)
                tfidf_cards.append(card)
        if tfidf_cards:
            poster_grid(tfidf_cards, cols=5, key_prefix="tfidf", show_score=True)
        else:
            st.info("No AI recommendations found.")

    with tab2:
        with st.spinner("Fetching genre matches..."):
            genre_cards = api_genre_recs(tmdb_id)
        if genre_cards:
            poster_grid(genre_cards, cols=5, key_prefix="genre")
        else:
            st.info("No genre recommendations available.")