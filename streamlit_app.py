import os, traceback, importlib.util
import streamlit as st

APP_DIR = os.path.dirname(os.path.abspath(__file__))

def load_local_module(module_name: str, filename: str):
    path = os.path.join(APP_DIR, filename)
    if not os.path.exists(path):
        raise FileNotFoundError(f"Missing required file: {filename} (expected at {path})")
    spec = importlib.util.spec_from_file_location(module_name, path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Could not create import spec for {module_name} from {path}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

st.set_page_config(page_title="Kīlauea Trip Planner", page_icon="🌋", layout="wide")

# ---- Robust imports ----
try:
    live_data = load_local_module("live_data", "live_data.py")
    planner = load_local_module("planner", "planner.py")
    config = load_local_module("config", "config.py")
except Exception:
    st.error("Import failed. This usually means a missing file in the GitHub repo, or a dependency import error inside one of the modules.")
    st.code(traceback.format_exc())
    st.stop()

# ---------------- i18n ----------------
I18N = {
    "en": {
        "app_name": "Kīlauea Trip Planner",
        "app_tagline": "Plan your best 5‑day window in 2026 and check live activity during your trip.",
        "language": "Language",
        "nav_go_to": "Go to",
        "home": "🏁 Home",
        "planner": "📅 Choose dates (2026)",
        "pulse": "📡 Live Pulse (during trip)",
        "about": "ℹ️ About & Safety",
        "quick_tips": "Quick tips",
        "tip_1": "Night usually looks best (glow/fountains).",
        "tip_2": "Weather can block views even if lava is active.",
        "tip_3": "Always follow park closures and safety rules.",
        "start_here": "Start here in 30 seconds",
        "home_steps": "1) Go to **Choose dates (2026)** → pick your month range → grab a top window\n\n2) When you're in Hawaii, open **Live Pulse** daily → watch for a strong score + official updates\n\n3) Confirm with webcams + park info before driving out",
        "what_is": "What this app is / isn't",
        "is_1": "✅ Helps you choose windows with **dark skies** + a **drier-season prior**.",
        "is_2": "✅ Helps you monitor **short‑lead signals** during your trip.",
        "is_3": "❌ It cannot predict eruptions months ahead. Use it to plan + react smartly.",
        "top_picks": "Top picks (2026)",
        "score": "Score",
        "new_moon_near": "New moon near",
        "view_priors_note": "These are view-quality priors (dark + drier months), not eruption predictions.",
        "two_numbers": "Your two numbers",
        "view_quality": "View Quality (0–100)",
        "activity_likelihood": "Activity Likelihood (0–100)",
        "use_pulse": "Use Live Pulse",
        "next_step": "Next step",
        "next_step_sub": "Pick a date window that fits school/work, then keep it flexible.",
        "open_planner": "Open **Choose dates (2026)** in the sidebar.",
        "choose_window_title": "Choose your 5‑day window (2026)",
        "choose_window_caption": "Ranks 5‑day windows by **dark skies (new moon proximity)** and a simple **drier‑season prior**. No eruption prediction.",
        "controls": "Controls",
        "start_month": "Start month",
        "end_month": "End month",
        "show_top_n": "Show top N",
        "weight_dark": "Moon-darkness weight",
        "weight_dry": "Dry-season weight",
        "how_to_pick": "How to pick",
        "pick_1": "If you care about **lava glow at night**, keep darkness high.",
        "pick_2": "If you care about **clearer weather odds**, raise dry-season weight.",
        "pick_3": "Most people do fine with the defaults.",
        "best_window": "Best window",
        "nearest_new_moon": "Nearest New Moon",
        "top_results": "Top results",
        "timeline": "Score timeline (quick glance)",
        "planner_footer": "Once you choose dates, use **Live Pulse** during that window to decide the best viewing night.",
        "pulse_title": "Live Pulse (during your trip)",
        "pulse_caption": "Checks recent earthquakes near Kīlauea and turns them into a transparent 0–100 activity score. Not an official forecast.",
        "loc_lookback": "Location & lookback",
        "latitude": "Latitude",
        "longitude": "Longitude",
        "radius": "Radius (km)",
        "lookback": "Lookback window",
        "refresh": "🔄 Refresh now",
        "fetch_fail": "Failed to fetch live data.",
        "high": "High: check official updates + webcams, consider going tonight if viewing areas are open.",
        "med": "Medium: keep monitoring; confirm with official updates + webcams.",
        "low": "Low: quieter signals right now. Still check official sources for any active lava.",
        "quakes": "Quakes (lookback)",
        "max_mag": "Max magnitude",
        "as_of": "As of",
        "what_to_do": "What to do with this",
        "do_1": "Use this **daily** during your 5‑day window",
        "do_2": "If score rises fast, **check official USGS updates** and **webcams**",
        "do_3": "Then confirm **park access** before you drive out",
        "status": "Status (best‑effort placeholders)",
        "about_title": "About & Safety",
        "about_what": "What this app does",
        "about_a": "• **Planner:** ranks 5‑day windows in 2026 using view-quality priors (dark skies + drier-season prior).\n• **Live Pulse:** reads public earthquake data near Kīlauea and summarizes it.",
        "about_do": "What you should always do",
        "about_b": "• Follow **official USGS + National Park** updates.\n• Stay in **open, legal** viewing areas.\n• Be ready for sudden changes: weather, closures, gas, and traffic.",
        "about_simple": "If you want it even simpler",
        "about_c": "Tell me your preferred months and whether you care more about **dark skies** or **clear weather** and I can bake your defaults into the app.",
    },
    "zh": {
        "app_name": "基拉韦厄火山行程规划器",
        "app_tagline": "用于选择 2026 年最适合的 5 天游玩窗口，并在旅行期间查看实时活跃度。",
        "language": "语言",
        "nav_go_to": "导航",
        "home": "🏁 首页",
        "planner": "📅 选日期（2026）",
        "pulse": "📡 实时脉冲（旅行期间）",
        "about": "ℹ️ 说明与安全",
        "quick_tips": "小贴士",
        "tip_1": "一般来说，**夜间**观感最好（火光/喷发更明显）。",
        "tip_2": "即使有熔岩，**天气**也可能导致看不到（云/雾/雨）。",
        "tip_3": "务必遵守公园封闭区域与安全规则。",
        "start_here": "30 秒上手",
        "home_steps": "1）进入 **选日期（2026）** → 选月份范围 → 取一个高分 5 天游玩窗口\n\n2）到夏威夷后每天打开 **实时脉冲** → 分数高且官方更新同步时，考虑当晚出发\n\n3）出发前用摄像头与公园信息确认能见度与是否开放",
        "what_is": "这个工具能做什么 / 不能做什么",
        "is_1": "✅ 帮你用 **暗夜天空** + **相对干季** 的先验条件选日期窗口。",
        "is_2": "✅ 帮你在旅行期间跟踪 **短期信号**（小时/天级）。",
        "is_3": "❌ 不能提前几个月准确预测喷发；它更适合“计划 + 临场判断”。",
        "top_picks": "2026 推荐窗口（示例）",
        "score": "分数",
        "new_moon_near": "新月接近",
        "view_priors_note": "这些只是“观感先验”（暗夜 + 相对干季），不是喷发预测。",
        "two_numbers": "两个关键指标",
        "view_quality": "观感指数 (0–100)",
        "activity_likelihood": "活跃度指数 (0–100)",
        "use_pulse": "在“实时脉冲”查看",
        "next_step": "下一步",
        "next_step_sub": "先选一个适合你日程的窗口，然后保持行程灵活。",
        "open_planner": "从左侧栏打开 **选日期（2026）**。",
        "choose_window_title": "选择你的 5 天游玩窗口（2026）",
        "choose_window_caption": "按 **新月暗夜** 与 **相对干季** 进行排序（不预测喷发）。",
        "controls": "设置",
        "start_month": "起始月份",
        "end_month": "结束月份",
        "show_top_n": "显示前 N 个",
        "weight_dark": "暗夜权重（新月）",
        "weight_dry": "干季权重",
        "how_to_pick": "怎么选更合适",
        "pick_1": "想要夜间火光更震撼：把 **暗夜权重** 调高。",
        "pick_2": "更在意晴天几率：把 **干季权重** 调高。",
        "pick_3": "默认值一般就够用。",
        "best_window": "最佳窗口",
        "nearest_new_moon": "最近新月",
        "top_results": "排名结果",
        "timeline": "分数走势（快速预览）",
        "planner_footer": "选好日期后，在该窗口期间使用 **实时脉冲** 决定最佳观景夜。",
        "pulse_title": "实时脉冲（旅行期间）",
        "pulse_caption": "读取基拉韦厄附近地震数据并生成 0–100 的透明评分（非官方预测）。",
        "loc_lookback": "位置与回看窗口",
        "latitude": "纬度",
        "longitude": "经度",
        "radius": "半径（公里）",
        "lookback": "回看时间",
        "refresh": "🔄 刷新",
        "fetch_fail": "实时数据获取失败。",
        "high": "高：查看官方更新 + 摄像头，如观景点开放可考虑今晚出发。",
        "med": "中：持续观察；用官方更新 + 摄像头确认。",
        "low": "低：目前信号较弱；仍建议查看官方信息是否已有可见熔岩。",
        "quakes": "地震数量（回看窗口）",
        "max_mag": "最大震级",
        "as_of": "更新时间",
        "what_to_do": "怎么用这个分数",
        "do_1": "在 5 天游玩窗口内 **每天** 看一次",
        "do_2": "如果分数快速上升：看 **USGS 官方更新** + **摄像头**",
        "do_3": "出发前确认 **公园是否开放/封路**",
        "status": "状态（占位/可扩展）",
        "about_title": "说明与安全",
        "about_what": "这个工具做什么",
        "about_a": "• **日期规划：** 用暗夜 + 相对干季先验给 2026 年 5 天游玩窗口排序。\n• **实时脉冲：** 读取附近地震数据并汇总。",
        "about_do": "你必须一直做的事",
        "about_b": "• 以 **USGS 与国家公园官方信息** 为准。\n• 只在 **开放且合法** 的观景区域活动。\n• 随时准备应对：天气、封路、气体、拥堵。",
        "about_simple": "如果你想再简单一点",
        "about_c": "告诉我你更偏好月份，以及更看重 **暗夜** 还是 **晴天**，我可以把默认值写死在应用里。",
    },
}

# Persist language selection
if "lang" not in st.session_state:
    st.session_state["lang"] = "en"

def t(key: str) -> str:
    return I18N.get(st.session_state["lang"], I18N["en"]).get(key, key)

def pill(text: str):
    st.markdown(
        f"<span style='display:inline-block;padding:0.25rem 0.6rem;border-radius:999px;"
        f"border:1px solid rgba(120,120,120,0.35);font-size:0.9rem'>{text}</span>",
        unsafe_allow_html=True
    )

# ---------------- Sidebar nav + language toggle ----------------
with st.sidebar:
    st.markdown(f"# 🌋 {t('app_name')}")
    st.caption(t("app_tagline"))

    lang_label = t("language")
    lang_choice = st.selectbox(lang_label, ["English", "中文"], index=0 if st.session_state["lang"]=="en" else 1)
    st.session_state["lang"] = "en" if lang_choice == "English" else "zh"

    page = st.radio(t("nav_go_to"), [t("home"), t("planner"), t("pulse"), t("about")], index=0)
    st.divider()
    st.markdown(f"### {t('quick_tips')}")
    st.write(f"• {t('tip_1')}")
    st.write(f"• {t('tip_2')}")
    st.write(f"• {t('tip_3')}")

# ---------------- Home ----------------
if page == t("home"):
    st.markdown(f"# 🌋 {t('app_name')}")
    st.caption(t("app_tagline"))

    colA, colB, colC = st.columns([1.2,1,1])

    with colA:
        st.markdown(f"### {t('start_here')}")
        st.markdown(t("home_steps"))
        with st.expander(t("what_is")):
            st.write(t("is_1"))
            st.write(t("is_2"))
            st.write(t("is_3"))

    df = planner.rank_5day_windows_2026(month_range=(5,10), weights=planner.normalize_weights(0.35, 0.65))
    top3 = df.head(3)

    with colB:
        st.markdown(f"### {t('top_picks')}")
        for i, row in top3.iterrows():
            pill(f"#{i+1}  {row['start']} → {row['end']}")
            st.caption(f"{t('score')} {row['score']:.3f} • {t('new_moon_near')} {row['nearest_new_moon']}")
            st.write("")
        st.info(t("view_priors_note"))

    with colC:
        st.markdown(f"### {t('two_numbers')}")
        st.metric(t("view_quality"), int(round(top3.iloc[0]["score"]*100)))
        st.metric(t("activity_likelihood"), t("use_pulse"))

    st.divider()
    st.markdown(f"## ➡️ {t('next_step')}")
    st.caption(t("next_step_sub"))
    st.write(t("open_planner"))

# ---------------- Planner ----------------
elif page == t("planner"):
    st.markdown(f"# 📅 {t('choose_window_title')}")
    st.caption(t("choose_window_caption"))

    with st.expander(t("controls"), expanded=True):
        col1, col2, col3 = st.columns([1,1,1.2])
        with col1:
            start_month = st.slider(t("start_month"), 1, 12, 5)
            end_month   = st.slider(t("end_month"), 1, 12, 10)
            top_n = st.slider(t("show_top_n"), 5, 50, 15)
        with col2:
            prefer_dark = st.slider(t("weight_dark"), 0.0, 1.0, 0.65, 0.05)
            prefer_dry = st.slider(t("weight_dry"), 0.0, 1.0, 0.35, 0.05)
        with col3:
            st.markdown(f"### {t('how_to_pick')}")
            st.write(f"• {t('pick_1')}")
            st.write(f"• {t('pick_2')}")
            st.write(f"• {t('pick_3')}")

    weights = planner.normalize_weights(prefer_dry, prefer_dark)
    df = planner.rank_5day_windows_2026(month_range=(start_month, end_month), weights=weights)

    best = df.iloc[0].to_dict()
    colA, colB, colC = st.columns([1,1,1.2])
    with colA:
        st.metric(t("best_window"), f"{best['start']} → {best['end']}")
    with colB:
        st.metric(t("view_quality"), f"{best['score']*100:.0f} / 100")
    with colC:
        st.metric(t("nearest_new_moon"), best["nearest_new_moon"])

    st.progress(min(1.0, max(0.0, float(best["score"]))))

    st.markdown(f"### {t('top_results')}")
    st.dataframe(df.head(top_n), use_container_width=True)

    st.markdown(f"### {t('timeline')}")
    chart_df = df.copy()
    chart_df["start"] = chart_df["start"].astype(str)
    st.line_chart(chart_df.set_index("start")[["score"]].head(60))

    st.info(t("planner_footer"))

# ---------------- Live Pulse ----------------
elif page == t("pulse"):
    st.markdown(f"# 📡 {t('pulse_title')}")
    st.caption(t("pulse_caption"))

    with st.expander(t("loc_lookback"), expanded=False):
        col1, col2 = st.columns(2)
        with col1:
            lat = st.number_input(t("latitude"), value=float(config.KILAUEA_LAT), format="%.6f")
            lon = st.number_input(t("longitude"), value=float(config.KILAUEA_LON), format="%.6f")
        with col2:
            radius_km = st.slider(t("radius"), 5, 50, int(config.DEFAULT_RADIUS_KM))
            hours = st.selectbox(t("lookback"), [1, 6, 24, 72, 168], index=2)

    if st.button(t("refresh")):
        st.session_state["refresh"] = st.session_state.get("refresh", 0) + 1

    try:
        pulse = live_data.get_pulse(lat, lon, radius_km=radius_km, hours=hours)
    except Exception:
        st.error(t("fetch_fail"))
        st.code(traceback.format_exc())
        st.stop()

    score = float(pulse["activity_score"])
    score_clamped = max(0.0, min(100.0, score))

    colA, colB, colC = st.columns([1,1,1.6])
    with colA:
        st.metric(t("activity_likelihood"), f"{score_clamped:.0f} / 100")
        st.progress(score_clamped/100.0)
        if score_clamped >= 70:
            st.success(t("high"))
        elif score_clamped >= 40:
            st.warning(t("med"))
        else:
            st.info(t("low"))

    with colB:
        st.metric(t("quakes"), int(pulse["eq_count"]))
        st.metric(t("max_mag"), "—" if pulse["eq_mmax"] is None else f"{pulse['eq_mmax']:.1f}")
        st.metric(t("as_of"), pulse.get("status_time","—"))

    with colC:
        st.markdown(f"### {t('what_to_do')}")
        st.markdown(f"- {t('do_1')}\n- {t('do_2')}\n- {t('do_3')}")
        st.caption(pulse.get("latest_message",""))

    st.divider()
    st.markdown(f"### {t('status')}")
    st.json({k: pulse.get(k) for k in ["volcano_name","alert_level","aviation_color"]})

# ---------------- About ----------------
else:
    st.markdown(f"# ℹ️ {t('about_title')}")
    st.markdown(f"### {t('about_what')}")
    st.markdown(t("about_a"))
    st.markdown(f"### {t('about_do')}")
    st.markdown(t("about_b"))
    st.markdown(f"### {t('about_simple')}")
    st.markdown(t("about_c"))
