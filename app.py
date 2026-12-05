import streamlit as st

st.set_page_config(
    page_title="Textile Viva & Interview Prep Assistant",
    page_icon="🎓",
    layout="wide",
)

VIVA_BANK = [
    {
        "id": "spin_cv_draft",
        "domain": "Spinning",
        "level": "Viva / Core",
        "question": "What is yarn irregularity (CV%), and why does draft distribution in the blowroom and drawframe matter?",
        "keywords": ["spinning", "cv%", "irregularity", "draft", "drawframe", "blowroom", "evenness"],
        "key_answer": "CV% (Coefficient of Variation percentage) measures mass variation along a strand; proper drafting prevents roller drafting waves and periodic faults.",
        "points": [
            "CV% expresses standard deviation of mass as a percentage of mean mass, making comparisons across counts/linear densities reliable.",
            "Excessive or poorly distributed draft at drawframes or ring frames introduces draft waves and thick/thin places.",
            "Better opening and autoleveling upstream reduce fiber hooks and feed variations before fine drafting.",
        ],
        "examiner_tip": "State clearly how CV% differs from U% (mean deviation) and mention where drafting faults originate.",
    },
    {
        "id": "spin_twist_strength",
        "domain": "Spinning",
        "level": "Viva / Core",
        "question": "How does twist multiplier (TM) affect yarn strength, feel, and processing efficiency?",
        "keywords": ["twist", "tm", "twist multiplier", "strength", "yarn", "spinning"],
        "key_answer": "Increasing twist up to a critical level boosts inter-fiber cohesion and strength, but over-twisting reduces fiber obliquity contribution and lowers production.",
        "points": [
            "Under-twisted yarns slip easily under tension, reducing strength and causing end breaks during spinning or weaving.",
            "Optimal TM balances radial pressure between fibers with axial load sharing along the yarn axis.",
            "Higher twist makes yarn firmer and more abrasion-resistant, whereas softer twist gives fuller handle and loft.",
        ],
        "examiner_tip": "Connect twist choice directly to end-use—warp vs. weft vs. knitting yarn.",
    },
    {
        "id": "weave_shedding_picking",
        "domain": "Weaving",
        "level": "Viva / Core",
        "question": "Explain primary and secondary motions in a loom, and what causes warp end breakage during weaving.",
        "keywords": ["weaving", "loom", "shedding", "picking", "beating", "warp breakage", "stop motion"],
        "key_answer": "Primary motions (shedding, picking, beating up) form the fabric structure, while secondary motions (let-off, take-up) maintain constant tension and pick spacing.",
        "points": [
            "Shedding separates warp sheets to allow weft insertion; clean shed geometry prevents yarn friction and entanglement.",
            "High cyclic tension, sizing defects, lease reed/heald friction, or knot slippage drive warp breaks and loom stops.",
            "Consistent let-off and take-up keep picks per inch (PPI) uniform and prevent barre or starting marks.",
        ],
        "examiner_tip": "Give a practical mill example of how improper warp tension or shed timing affects fabric quality.",
    },
    {
        "id": "weave_fabric_structure",
        "domain": "Weaving",
        "level": "Interview",
        "question": "How do plain, twill, and satin weaves differ in float length, cover, and mechanical behavior?",
        "keywords": ["plain", "twill", "satin", "float", "cover", "weave", "drape"],
        "key_answer": "Float length increases from plain to twill to satin, trading maximum interlacing and stability for higher cover, luster, and drape.",
        "points": [
            "Plain weave has the shortest floats and highest interlacing points, giving firm stability and high abrasion resistance.",
            "Twill weaves show diagonal wales with longer floats, offering better drape and flexibility than plain weave.",
            "Satin/sateen weaves minimize intersections for longer floats, smooth surface luster, and soft drape, but lower snag resistance.",
        ],
        "examiner_tip": "Link float length directly to both visual appearance and wear durability.",
    },
    {
        "id": "dye_exhaust_fixation",
        "domain": "Dyeing",
        "level": "Viva / Core",
        "question": "In dyeing, what is the difference between exhaustion and fixation, and why does right-first-time (RFT) matter?",
        "keywords": ["dyeing", "exhaustion", "fixation", "rft", "right first time", "shade", "reactive"],
        "key_answer": "Exhaustion is dye uptake from the bath onto the fiber, whereas fixation is the chemical bonding or permanent retention of dye on the fiber.",
        "points": [
            "A fiber can show high initial exhaustion (especially with salt) while unfixed or hydrolyzed dye washes off later.",
            "Proper pH, temperature profile, and electrolyte/alkali control drive high fixation and washfastness.",
            "Right-First-Time (RFT) dyeing avoids re-dyeing or shading corrections, saving water, energy, steam, chemicals, and time.",
        ],
        "examiner_tip": "Emphasize that unfixed dye hurts both fastness ratings and effluent load.",
    },
    {
        "id": "dye_metamerism",
        "domain": "Dyeing",
        "level": "Interview",
        "question": "What is metamerism in color matching, and how do mills prevent shade mismatch under different lights?",
        "keywords": ["metamerism", "illuminant", "d65", "tl84", "shade", "spectrophotometer", "dyeing"],
        "key_answer": "Metamerism occurs when two samples match under one light source but look different under another due to different spectral reflectance curves.",
        "points": [
            "Two dyes can produce similar tristimulus values under one illuminant (e.g., D65 daylight) yet diverge under store or indoor lighting (e.g., TL84).",
            "Spectrophotometers evaluate spectral curves and metameric index across multiple standard illuminants before bulk approval.",
            "Selecting compatible dye combinations and controlling recipe formulation minimizes costly customer rejections.",
        ],
        "examiner_tip": "Mention checking under multiple illuminants rather than relying on a single lamp.",
    },
    {
        "id": "ai_defect_predictive",
        "domain": "AI in Textiles",
        "level": "Interview",
        "question": "How are computer vision and predictive analytics applied in modern textile manufacturing?",
        "keywords": ["ai", "computer vision", "defect detection", "predictive maintenance", "quality control", "manufacturing"],
        "key_answer": "Computer vision automates real-time surface and yarn/fabric defect inspection, while predictive models forecast machine wear and quality drift before downtime occurs.",
        "points": [
            "Vision systems inspect moving fabric or yarn packages continuously, flagging faults like holes, stains, or slubs faster than manual eyes alone.",
            "Sensor data (vibration, temperature, motor current, speed) feeds models that warn of bearing wear or spindle/loom issues early.",
            "Data-driven process control helps reduce waste, improve yield, and support sustainable resource use.",
        ],
        "examiner_tip": "Pair technical capability (vision/sensors) with real plant impact (reduced rework, downtime, or waste).",
    },
    {
        "id": "ai_data_limitations",
        "domain": "AI in Textiles",
        "level": "Viva / Interview",
        "question": "What practical challenges limit AI adoption in textile mills, and how can engineers address them?",
        "keywords": ["ai", "data quality", "legacy machines", "mill", "labeling", "adoption", "deployment"],
        "key_answer": "Noisy or missing mill data, older machinery without sensors, scarce labeled defect samples, and operator trust are major hurdles to practical AI deployment.",
        "points": [
            "Many spinning, weaving, and dyeing lines run legacy equipment that requires retrofitting sensors or PLC/ERP data integration.",
            "Rare defects create class imbalance, requiring careful data collection, domain features, and human-in-the-loop verification.",
            "Start with high-value, well-defined bottlenecks and validate outputs against shop-floor engineering standards.",
        ],
        "examiner_tip": "Show realistic engineering judgment—AI works best alongside domain knowledge and clean data, not as a magic black box.",
    },
]


def search_viva_bank(query: str, domain: str, level: str) -> list[dict]:
    """Filter and rank viva questions by domain, focus type, and user prompt/keywords."""
    q_clean = query.strip().lower()
    tokens = [t for t in q_clean.replace("?", " ").replace(",", " ").split() if len(t) > 1]
    ranked = []

    for item in VIVA_BANK:
        if domain != "All" and item["domain"] != domain:
            continue
        if level != "All" and level not in item["level"]:
            continue

        if not q_clean:
            ranked.append((1, item))
            continue

        corpus = " ".join([
            item["question"].lower(),
            item["domain"].lower(),
            item["key_answer"].lower(),
            " ".join(item["keywords"]).lower(),
            " ".join(item["points"]).lower(),
            item["examiner_tip"].lower(),
        ])

        score = 0
        if q_clean in corpus:
            score += 10
        for tok in tokens:
            if tok in item["domain"].lower():
                score += 4
            if any(tok in kw for kw in item["keywords"]):
                score += 3
            if tok in corpus:
                score += 1

        if score > 0:
            ranked.append((score, item))

    ranked.sort(key=lambda pair: pair[0], reverse=True)
    return [item for _, item in ranked]


def render_viva_card(entry: dict, practice_mode: bool, idx: int) -> None:
    """Render a structured viva/interview question card with optional self-check."""
    st.markdown(f"### {entry['question']}")
    st.caption(f"Domain: **{entry['domain']}**  |  Focus: **{entry['level']}**")

    if practice_mode:
        user_draft = st.text_area(
            "Draft your spoken/written viva answer first",
            key=f"draft_{entry['id']}_{idx}",
            height=90,
            placeholder="Write the main points you would say to the examiner or interviewer...",
        )
        reveal = st.checkbox("Show Model Answer & Examiner Tip", key=f"reveal_{entry['id']}_{idx}")
        if user_draft.strip() and not reveal:
            st.caption("Draft saved for this session. Tick the box above to compare with the model answer.")
        if not reveal:
            return

    st.success(f"**Direct Answer:** {entry['key_answer']}")
    st.markdown("**Structured Talking Points:**")
    for bullet in entry["points"]:
        st.markdown(f"- {bullet}")
    st.info(f"**Viva / Interview Tip:** {entry['examiner_tip']}")


def main() -> None:
    st.title("🎓 Textile Viva & Interview Prep Assistant")
    st.write(
        "Practice structured viva and technical interview answers across **Spinning**, **Weaving**, "
        "**Dyeing**, and **AI in Textiles** using preset questions, custom prompts, or self-test mode."
    )

    with st.sidebar:
        st.header("Session Controls")
        selected_domain = st.selectbox(
            "Subject Domain",
            ["All", "Spinning", "Weaving", "Dyeing", "AI in Textiles"],
        )
        selected_level = st.selectbox(
            "Preparation Type",
            ["All", "Viva", "Interview"],
        )
        practice_mode = st.toggle("Self-Test / Practice Mode", value=False)

        st.divider()
        preset_list = [f"[{item['domain']}] {item['question']}" for item in VIVA_BANK]
        chosen_preset = st.selectbox("Quick Viva Question", ["— Browse all matching —"] + preset_list)

    prompt_query = st.text_input(
        "Ask a viva/interview question or enter a topic",
        placeholder="Example: What causes warp breakage in weaving, or how does AI help in quality control?",
    )

    effective_query = prompt_query.strip()
    if not effective_query and chosen_preset != "— Browse all matching —":
        effective_query = chosen_preset.split("] ", 1)[-1]

    matches = search_viva_bank(effective_query, selected_domain, selected_level)

    if effective_query:
        st.markdown(f"**Active Prompt / Filter:** `{effective_query}`")

    if not matches:
        st.warning(
            "No matching questions found. Try resetting the domain/preparation filter or searching terms like "
            "`CV%`, `twist`, `shedding`, `metamerism`, `exhaustion`, or `computer vision`."
        )
        return

    render_viva_card(matches[0], practice_mode=practice_mode, idx=0)

    if len(matches) > 1:
        st.divider()
        st.subheader("More Practice Questions")
        for i, item in enumerate(matches[1:], start=1):
            with st.expander(f"{item['domain']} — {item['question']}"):
                render_viva_card(item, practice_mode=practice_mode, idx=i)


if __name__ == "__main__":
    main()
