# =====================================================
#  Rozgar Agent - Right Career, Right Job, Safe Pakistan
#  pip install streamlit fpdf2
#  python -m streamlit run app.py
#  Total Pages: 10
# =====================================================
import streamlit as st
from fpdf import FPDF

st.set_page_config(page_title="Rozgar Agent", page_icon="💼", layout="wide")

# ================= LOGIN / SIGNUP =================
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "user_name" not in st.session_state:
    st.session_state.user_name = ""
if "users" not in st.session_state:
    st.session_state.users = {}

if not st.session_state.logged_in:
    st.markdown("""
    <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
    padding: 40px; border-radius: 25px; text-align: center; box-shadow: 0 10px 30px rgba(0,0,0,0.3);">
        <h1 style="color: white; font-size: 48px; margin: 0;">💼 Rozgar Agent</h1>
        <p style="color: white; font-size: 20px; margin-top: 10px;">Right Career, Right Job, Safe Pakistan 🇵🇰</p>
        <p style="color: #f0f0f0;">Your Career Partner - From Learning to Earning</p>
    </div>
    """, unsafe_allow_html=True)
    st.write("")
    t1, t2 = st.tabs(["🔑 Login", "📝 Signup"])
    with t1:
        e = st.text_input("Email", placeholder="e.g. waseem@gmail.com", key="le")
        p = st.text_input("Password", type="password", key="lp")
        if st.button("✅ Submit - Login", type="primary", use_container_width=True):
            if not e or not p:
                st.warning("Please enter Email and Password.")
            else:
                st.session_state.logged_in = True
                st.session_state.user_name = e.split("@")[0]
                st.success(f"Welcome, {st.session_state.user_name}! 🎉")
                st.rerun()
    with t2:
        n = st.text_input("Full Name", placeholder="Waseem Haider", key="sn")
        e2 = st.text_input("Email", placeholder="waseem@gmail.com", key="se")
        p2 = st.text_input("Create Password", type="password", key="sp")
        p3 = st.text_input("Confirm Password", type="password", key="scp")
        if st.button("✅ Submit - Create Account", type="primary", use_container_width=True):
            if not n or not e2 or not p2:
                st.warning("Please fill all boxes.")
            elif p2 != p3:
                st.error("Passwords do not match.")
            else:
                st.session_state.users[e2] = p2
                st.success(f"Congratulations {n}! Account created. Now Login. 🎉")
                st.balloons()
    st.stop()

# ================= BEAUTIFUL STYLE =================
st.markdown("""
<style>
    .stApp { background: linear-gradient(180deg, #0f0c29, #302b63, #24243e); }
    header[data-testid="stHeader"] { background: transparent; }
    header[data-testid="stHeader"] * { color: white !important; }
    .stApp h1, .stApp h2, .stApp h3, .stApp h4, .stApp label, .stApp p, .stApp li { color: white; }
    .stApp input, .stApp textarea { color: #111 !important; background: white !important; border-radius: 12px !important; }
    .stApp div[data-baseweb="select"] div { color: #111 !important; }
    div[data-baseweb="popover"] li, div[data-baseweb="popover"] li * { color: #111 !important; }
    .stApp div[data-testid="stAlert"] * { color: #111 !important; }
    .stApp button[data-testid="stBaseButton-primary"] {
        background: linear-gradient(90deg, #00c6ff, #0072ff) !important;
        border: none; border-radius: 15px !important; padding: 10px;
        box-shadow: 0 4px 15px rgba(0,114,255,0.4);
    }
    .stApp button[data-testid="stBaseButton-primary"] p { color: white !important; font-weight: 700; }
    .stApp button[data-testid="stBaseButton-secondary"] { border-radius: 15px !important; border: 1px solid #ffffff33 !important; }
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%) !important;
        border-right: 2px solid #e94560; padding-top: 10px;
    }
    section[data-testid="stSidebar"] div[role="radiogroup"] label {
        background: rgba(255,255,255,0.08) !important;
        border: 1px solid rgba(255,255,255,0.15) !important;
        border-radius: 15px !important; padding: 12px 15px !important;
        margin-bottom: 8px !important; width: 100% !important; transition: all 0.2s;
    }
    section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
        background: rgba(255,255,255,0.18) !important; border-color: #00c6ff !important; transform: translateX(5px);
    }
    section[data-testid="stSidebar"] div[role="radiogroup"] label p { color: white !important; font-size: 16px !important; font-weight: 600 !important; }
    section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) {
        background: linear-gradient(90deg, #00c6ff, #0072ff) !important; border: none !important;
        box-shadow: 0 4px 15px rgba(0,198,255,0.5) !important;
    }
    section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) p { color: white !important; font-weight: 800 !important; }
    section[data-testid="stSidebar"] div[role="radiogroup"] label > div:first-child { display: none !important; }
    section[data-testid="stSidebar"] button { border-radius: 15px !important; background: linear-gradient(90deg, #e94560, #ff6a00) !important; border: none !important; width: 100% !important; }
    section[data-testid="stSidebar"] button p { color: white !important; font-weight: 700 !important; }
    .banner { background: linear-gradient(120deg, #ff6a00, #ee0979, #6a11cb); padding: 40px 30px; border-radius: 25px; text-align: center; box-shadow: 0 10px 30px rgba(0,0,0,0.4); margin-bottom: 25px; }
    .banner h1 { font-size: 48px; margin: 0; color: white; }
    .banner p { font-size: 19px; color: #f1f1f1; }
    .card { background: white; border-radius: 20px; padding: 22px; min-height: 150px; margin-bottom: 15px; box-shadow: 0 8px 20px rgba(0,0,0,0.25); transition: transform 0.2s; border-top: 6px solid #00c6ff; }
    .card:hover { transform: translateY(-5px); }
    .stApp .card .card-title { color: #111 !important; font-size: 22px; font-weight: 800; }
    .stApp .card p { color: #555 !important; font-size: 15px; }
    .good { background: linear-gradient(90deg, #00b894, #00cec9); padding: 15px; border-radius: 15px; color: white !important; }
    .medium { background: linear-gradient(90deg, #fdcb6e, #e17055); padding: 15px; border-radius: 15px; color: white !important; }
    .poor { background: linear-gradient(90deg, #e17055, #d63031); padding: 15px; border-radius: 15px; color: white !important; }
    .stat-box { background: rgba(255,255,255,0.12); border: 1px solid rgba(255,255,255,0.2); border-radius: 18px; padding: 18px; text-align: center; backdrop-filter: blur(10px); }
    .stat-box h2 { font-size: 32px; margin: 0; }
    .stat-box p { font-size: 14px; color: #ddd !important; margin: 0; }
    .profile-card { background: linear-gradient(135deg, #667eea, #764ba2); padding: 18px; border-radius: 20px; text-align: center; margin-bottom: 15px; box-shadow: 0 6px 20px rgba(0,0,0,0.3); }
    .profile-card h3 { color: white !important; margin: 0; font-size: 20px; }
    .profile-card p { color: #e0e0e0 !important; margin: 5px 0 0 0; font-size: 13px; }
    .story-card { background: white; border-radius: 20px; padding: 22px; margin-bottom: 15px; box-shadow: 0 8px 20px rgba(0,0,0,0.25); border-left: 6px solid #fdcb6e; }
    .story-card h3 { color: #111 !important; margin: 0 0 8px 0; }
    .story-card p { color: #555 !important; margin: 0; }
    /* Roadmap Expander - White Box */
    div[data-testid="stExpander"] { background: white; border-radius: 18px; border: none; box-shadow: 0 6px 18px rgba(0,0,0,0.25); margin-bottom: 12px; }
    div[data-testid="stExpander"] p, div[data-testid="stExpander"] li, div[data-testid="stExpander"] h4 { color: #111 !important; }
    div[data-testid="stExpander"] summary p { color: #111 !important; font-weight: 800 !important; font-size: 17px !important; }
</style>
""", unsafe_allow_html=True)

PAGES = ["🏠 Home","🧠 AI Career Test","📅 30-Day Roadmap","📄 ATS CV Builder","🎤 AI Mock Interview","🛡️ Fake Job Detector","💻 Freelance Guide","💰 Salary Calculator","🎓 Internship Finder","🏆 Success Stories"]
if "menu" not in st.session_state: st.session_state["menu"] = PAGES[0]
def go_to_page(n): st.session_state["menu"] = n

with st.sidebar:
    st.markdown(f"""
    <div class="profile-card">
        <div style="font-size: 45px;">👨‍🎓</div>
        <h3>Welcome, {st.session_state.user_name} 👋</h3>
        <p>Student • University of Rasul</p>
        <p>⭐ Level: Beginner • 🔥 Active Today</p>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("<h2 style='text-align:center; color:white;'>📌 MENU</h2>", unsafe_allow_html=True)
    page = st.radio("Choose a page", PAGES, key="menu", label_visibility="collapsed")
    st.write("")
    if st.button("🚪 Logout", use_container_width=True):
        st.session_state.logged_in = False; st.session_state.user_name = ""; st.rerun()
    st.write("")
    st.markdown("""
    <div style="background: rgba(255,255,255,0.08); padding: 15px; border-radius: 15px; text-align: center; border: 1px solid rgba(255,255,255,0.15);">
        <p style="color: #00c6ff !important; font-weight: 700; margin: 0;">💡 Tip of the Day</p>
        <p style="color: #ddd !important; font-size: 13px; margin-top: 5px;">Learn 1 skill daily.<br>Your future will thank you!</p>
    </div>
    """, unsafe_allow_html=True)

# ================= PAGE 1: HOME =================
if page == "🏠 Home":
    st.markdown("""<div class="banner"><h1>💼 Rozgar Agent</h1><p>Right Career, Right Job, Safe Pakistan 🇵🇰</p><p>Find your career • Build your CV • Practice interviews • Stay safe from fake jobs</p></div>""", unsafe_allow_html=True)
    c1,c2,c3,c4 = st.columns(4)
    c1.markdown('<div class="stat-box"><h2>10</h2><p>Pages</p></div>', unsafe_allow_html=True)
    c2.markdown('<div class="stat-box"><h2>100%</h2><p>Free</p></div>', unsafe_allow_html=True)
    c3.markdown('<div class="stat-box"><h2>🇵🇰</h2><p>Made in Pakistan</p></div>', unsafe_allow_html=True)
    c4.markdown('<div class="stat-box"><h2>⭐</h2><p>Student Friendly</p></div>', unsafe_allow_html=True)
    st.write("")
    cards = [
        ("🧠","AI Career Test","Find the career that suits you","#00c6ff"),
        ("📅","30-Day Roadmap","Learn a new skill in 30 days","#ff6a00"),
        ("📄","ATS CV Builder","Build your CV and download it as PDF","#00b894"),
        ("🎤","AI Mock Interview","Practice interviews and get a score","#6c5ce7"),
        ("🛡️","Fake Job Detector","Protect yourself from fake jobs","#e17055"),
        ("💻","Freelance Guide","Create your Fiverr / Upwork account","#0984e3"),
        ("💰","Salary Calculator","Check your expected salary","#fdcb6e"),
        ("🎓","Internship Finder","Find internships in Pakistan","#00cec9"),
        ("🏆","Success Stories","Get motivated by real stories","#fd79a8"),
    ]
    for s in range(0,len(cards),3):
        cols = st.columns(3)
        for col,(icon,title,detail,color) in zip(cols,cards[s:s+3]):
            col.markdown(f"""<div class="card" style="border-top: 6px solid {color};"><div class="card-title">{icon} {title}</div><p>{detail}</p></div>""", unsafe_allow_html=True)
    st.button("🚀 Get Started", type="primary", on_click=go_to_page, args=("🧠 AI Career Test",))

# ================= PAGE 2: CAREER TEST =================
elif page == "🧠 AI Career Test":
    st.title("🧠 AI Career Test")
    st.write("Answer the questions below, then click Submit to see your result.")
    o1 = ["Computer / Coding","Talking to people","Design / Drawing","Numbers / Accounts"]
    o2 = ["Learning new things","Explaining things to others","Thinking creatively","Organizing things"]
    o3 = ["Online work from home","Team work in an office","Freelance, my own schedule","Bank / Company office"]
    a1 = st.radio("1) What do you enjoy doing?", o1)
    a2 = st.radio("2) What is your best habit?", o2)
    a3 = st.radio("3) What work environment do you want?", o3)
    if st.button("✅ Submit - See Result", type="primary"):
        careers = ["Software / Web Developer","Sales / Teaching / HR","Graphic / UI Designer","Accountant / Finance"]
        pts=[0,0,0,0]; pts[o1.index(a1)]+=1; pts[o2.index(a2)]+=1; pts[o3.index(a3)]+=1
        st.success(f"✅ Best career for you: **{careers[pts.index(max(pts))]}**")
        st.info("Now go to the '30-Day Roadmap' page to start learning.")

# ================= PAGE 3: ROADMAP - FULL COURSE =================
elif page == "📅 30-Day Roadmap":
    st.title("📅 30-Day Roadmap - Full Course")
    st.write("Select a skill, then **click on any Week** to open it. Inside you will get full lessons, videos and practice tasks.")
    skill = st.selectbox("Which skill do you want to learn?", ["Web Development", "Graphic Design", "Digital Marketing"])

    if skill == "Web Development":
        st.success("🌐 Web Development - 30 Days - HTML, CSS, JavaScript, GitHub")
        # WEEK 1
        with st.expander("📂 Week 1: HTML & CSS - Click to Open 👈"):
            st.markdown("""
            **🎯 What is HTML?**
            HTML is the structure of a website. Jaise insan ka dhancha (skeleton) hota hai, waise hi website ka dhancha HTML hota hai. Har website - Facebook, YouTube, Rozee.pk - sab HTML se banti hai.

            **🎨 What is CSS?**
            CSS is the beauty of a website. Colors, fonts, buttons, layout - sab CSS se banta hai. HTML bina CSS ke bilkul saada lagta hai.

            **📚 Day 1-2: HTML Basics**
            - What is HTML, Tags, Headings (h1 to h6), Paragraph, Links, Images, Lists, Tables, Forms
            - Tool: VS Code (Free) download karo

            **📚 Day 3-5: CSS Basics**
            - Colors, Background, Fonts, Margin, Padding, Border, Flexbox
            - Button ko beautiful banana, Card banana

            **📚 Day 6-7: Practice Project**
            - Apni Personal Portfolio Website banao - Apna naam, photo, skills, contact
            """)
            st.link_button("▶️ Watch HTML Full Course in Urdu ↗", "https://www.youtube.com/results?search_query=html+css+full+course+in+urdu", type="primary")
            st.link_button("📖 Learn HTML Free - W3Schools ↗", "https://www.w3schools.com/html/", type="secondary")
            st.markdown("**✅ Practice Task:** Apni 1 page ki website banao - Naam, Photo, 3 Skills, Contact Button.")
            st.checkbox("✅ Week 1 Done - I learned HTML & CSS", key="web_w1")

        # WEEK 2
        with st.expander("📂 Week 2: JavaScript Basics - Click to Open 👈"):
            st.markdown("""
            **⚡ What is JavaScript?**
            JavaScript website ko Zinda karta hai. Button dabane pe kuch ho, form check ho, menu khule - ye sab JavaScript hai.

            **📚 Day 8-10: JS Basics**
            - Variables, Data Types, If-Else, Loops, Functions
            - Example: `let name = "Waseem"; alert("Hello " + name)`

            **📚 Day 11-14: DOM + Events**
            - Button click pe text change karna
            - Form validation - Agar email khali ho to error dikhao
            - Dark Mode button banana
            """)
            st.link_button("▶️ Watch JavaScript Course in Urdu ↗", "https://www.youtube.com/results?search_query=javascript+course+in+urdu+for+beginners", type="primary")
            st.markdown("**✅ Practice Task:** Ek Calculator banao - 2 numbers likho, Add / Subtract button dabao, jawab aaye.")
            st.checkbox("✅ Week 2 Done - I learned JavaScript", key="web_w2")

        # WEEK 3
        with st.expander("📂 Week 3: Project - To-Do App - Click to Open 👈"):
            st.markdown("""
            **📝 What is To-Do App?**
            Ek app jisme kaam likho, tick karo, delete karo. Ye har interview me poocha jata hai.

            **📚 Day 15-21: Project Steps**
            1. HTML me Input + Add Button + List banao
            2. CSS se usko beautiful banao - White Card, Blue Button
            3. JavaScript se Add / Delete / Tick ka kaam karo
            4. LocalStorage se data save karo - Refresh pe bhi rahe
            """)
            st.link_button("▶️ Watch To-Do App Project Tutorial ↗", "https://www.youtube.com/results?search_query=todo+app+html+css+javascript+project", type="primary")
            st.markdown("**✅ Practice Task:** Apna To-Do App complete karo aur screenshot le lo.")
            st.checkbox("✅ Week 3 Done - I built To-Do App", key="web_w3")

        # WEEK 4
        with st.expander("📂 Week 4: GitHub + CV - Click to Open 👈"):
            st.markdown("""
            **💻 What is GitHub?**
            GitHub ek website hai jahan apna code save karte hain. Company wale pehle GitHub dekhte hain - tumne kya banaya hai?

            **📚 Day 22-30: Final Steps**
            1. GitHub.com pe Free Account banao
            2. Apna To-Do App + Portfolio upload karo
            3. README likho - Ye project kya hai, kaise chalega
            4. CV Builder page pe ja ke apna CV banao aur GitHub link add karo
            """)
            st.link_button("▶️ Watch GitHub Full Tutorial in Urdu ↗", "https://www.youtube.com/results?search_query=github+tutorial+in+urdu", type="primary")
            st.link_button("🔗 Open GitHub.com - Create Account ↗", "https://github.com/join", type="secondary")
            st.markdown("**✅ Practice Task:** GitHub pe 2 projects upload karo aur link CV me daalo.")
            st.checkbox("✅ Week 4 Done - I uploaded to GitHub", key="web_w4")

    elif skill == "Graphic Design":
        st.success("🎨 Graphic Design - 30 Days - Canva, Figma, Color, Portfolio")
        with st.expander("📂 Week 1: Canva & Figma Basics - Click to Open 👈"):
            st.markdown("""
            **🎨 What is Graphic Design?**
            Logo, Poster, Thumbnail, Social Media Post - sab Graphic Design hai. Har business ko designer chahiye hota hai.

            **📚 Day 1-7: Basics**
            - Canva.com pe Free Account banao (Mobile se bhi chalega)
            - Figma download karo - Professional tool hai
            - Colors: Red = Energy, Blue = Trust, Green = Growth
            - Fonts: Heading ke liye Bold, Text ke liye Simple
            """)
            st.link_button("▶️ Watch Canva Full Course in Urdu ↗", "https://www.youtube.com/results?search_query=canva+full+course+in+urdu", type="primary")
            st.markdown("**✅ Practice Task:** Apna 1 Logo + 1 YouTube Thumbnail banao.")
            st.checkbox("✅ Week 1 Done - I learned Canva", key="design_w1")
        with st.expander("📂 Week 2: Colors, Fonts & Layouts - Click to Open 👈"):
            st.markdown("""
            **📚 Day 8-14: Design Rules**
            - 3 Color Rule: Ek design me 3 se zyada color mat use karo
            - Alignment: Sab kuch seedha hona chahiye
            - White Space: Design ko saans lene do, bharo mat
            - Inspiration: Behance.net pe top designers ke kaam dekho
            """)
            st.link_button("▶️ Watch Graphic Design Rules ↗", "https://www.youtube.com/results?search_query=graphic+design+basics+in+urdu", type="primary")
            st.markdown("**✅ Practice Task:** 3 alag alag Posters banao - Ek Shop ka, Ek School ka, Ek YouTube ka.")
            st.checkbox("✅ Week 2 Done - I learned Design Rules", key="design_w2")
        with st.expander("📂 Week 3: 5 Designs - Click to Open 👈"):
            st.markdown("""
            **📚 Day 15-21: Practice**
            1. Logo Design - Kisi dukaan ke liye
            2. Visiting Card
            3. Instagram Post
            4. YouTube Thumbnail
            5. CV Design
            """)
            st.link_button("🔗 Open Canva - Start Designing ↗", "https://www.canva.com", type="primary")
            st.markdown("**✅ Practice Task:** 5 designs complete karo aur ek folder me save karo.")
            st.checkbox("✅ Week 3 Done - I made 5 Designs", key="design_w3")
        with st.expander("📂 Week 4: Portfolio on Behance - Click to Open 👈"):
            st.markdown("""
            **📚 Day 22-30: Portfolio**
            - Behance.net pe Free Account banao
            - Apne 5 best designs upload karo
            - Har design ke neeche likho - Ye kis ke liye banaya, kya soch ke banaya
            - Fiverr pe Gig banao - 'I will design logo / poster'
            """)
            st.link_button("🔗 Open Behance - Make Portfolio ↗", "https://www.behance.net", type="primary")
            st.markdown("**✅ Practice Task:** Behance portfolio ka link CV me daalo.")
            st.checkbox("✅ Week 4 Done - My Portfolio is Ready", key="design_w4")

    else: # Digital Marketing
        st.success("📣 Digital Marketing - 30 Days - SEO, Social Media, Facebook Ads")
        with st.expander("📂 Week 1: SEO & Social Media Basics - Click to Open 👈"):
            st.markdown("""
            **🔍 What is SEO?**
            SEO matlab Google me apni website ko upar lana. Jab koi 'Best Biryani in Lahore' likhe to tumhari shop pehle aaye.

            **📱 What is Social Media Marketing?**
            Facebook / Instagram / TikTok pe business ko mashhoor karna.

            **📚 Day 1-7: Basics**
            - SEO: Keywords, Title, Description, Google Business Profile
            - Social Media: Page banana, Bio likhna, Daily Post ka plan
            """)
            st.link_button("▶️ Watch Digital Marketing Course in Urdu ↗", "https://www.youtube.com/results?search_query=digital+marketing+full+course+in+urdu", type="primary")
            st.markdown("**✅ Practice Task:** Ek Facebook Page banao - Kisi shop ya apne naam ka.")
            st.checkbox("✅ Week 1 Done - I learned SEO & Social Media", key="dm_w1")
        with st.expander("📂 Week 2: Facebook / Instagram Ads - Click to Open 👈"):
            st.markdown("""
            **💰 What are Facebook Ads?**
            Rs. 500 me apna ad 5000 logon tak pahuncha sakte ho. Dukaan wale isi ke liye marketer ko paise dete hain.

            **📚 Day 8-14: Ads**
            - Meta Ads Manager kya hai?
            - Target Audience: Age, City, Interest (e.g. Lahore, 18-30, Fashion)
            - Budget: Roz Rs. 300-500 se shuru karo
            - Ad Design: Achi Photo + Short Text + Call Button
            """)
            st.link_button("▶️ Watch Facebook Ads Course in Urdu ↗", "https://www.youtube.com/results?search_query=facebook+ads+course+in+urdu", type="primary")
            st.markdown("**✅ Practice Task:** Ek Dummy Ad banao - Photo + Text + Target Audience likho.")
            st.checkbox("✅ Week 2 Done - I learned Facebook Ads", key="dm_w2")
        with st.expander("📂 Week 3: Real Business Page - Click to Open 👈"):
            st.markdown("""
            **📚 Day 15-21: Real Work**
            - Apne mohalle ki kisi dukaan ka page free me manage karo
            - Roz 1 Post, 1 Reel, 1 Story dalo
            - Comments ka jawab do
            - Har hafte Report banao - Kitne logon ne dekha, kitne ne message kiya
            """)
            st.link_button("🔗 Open Meta Business Suite ↗", "https://business.facebook.com", type="primary")
            st.markdown("**✅ Practice Task:** 7 din tak roz 1 post dalo aur screenshot lo.")
            st.checkbox("✅ Week 3 Done - I managed a Page", key="dm_w3")
        with st.expander("📂 Week 4: Report & Client - Click to Open 👈"):
            st.markdown("""
            **📚 Day 22-30: Final**
            - Report banao: Pehle 100 followers the, ab 500 hain. 10 messages aaye.
            - Ye Report apne CV me daalo
            - 2-3 dukaan walon ko dikhao - 'Main apki shop ka page bhi aise chala sakta hun'
            - Fiverr / Upwork pe 'Social Media Manager' ki Gig banao
            """)
            st.link_button("🔗 Open Fiverr - Make Gig ↗", "https://www.fiverr.com", type="primary")
            st.markdown("**✅ Practice Task:** Apni pehli client report banao.")
            st.checkbox("✅ Week 4 Done - I am Ready for Clients", key="dm_w4")

    st.caption("💡 Tip: Har Week ko kholo, video dekho, task karo, phir tick karo ✅")

# ================= PAGE 4: CV BUILDER =================
elif page == "📄 ATS CV Builder":
    st.title("📄 ATS CV Builder")
    st.write("Fill in your details below, then click Submit to see your ATS Score and download your CV.")
    name = st.text_input("Full Name")
    c1,c2 = st.columns(2)
    email = c1.text_input("Email"); phone = c2.text_input("Phone")
    summary = st.text_area("About You (2-3 lines)")
    skills = st.text_input("Skills (separate with commas) - e.g. Python, Excel, Communication")
    exp = st.text_area("Experience / Projects"); edu = st.text_area("Education")
    if st.button("✅ Submit - Build CV and Show Score", type="primary"):
        score=0
        if name: score+=10
        if email and "@" in email: score+=10
        if phone: score+=10
        if len(summary)>40: score+=20
        if len(skills.split(","))>=4: score+=20
        if len(exp)>40: score+=20
        if edu: score+=10
        st.subheader(f"📊 ATS Score: {score}/100"); st.progress(score/100)
        if score<70: st.warning("Your score is low. Fill in the empty sections to improve your CV.")
        else: st.success("Great job! Your CV looks good 👍")
        def clean(t): return t.encode("latin-1","replace").decode("latin-1")
        def make_pdf():
            pdf=FPDF(); pdf.add_page()
            pdf.set_font("Helvetica","B",22); pdf.cell(0,12,clean(name),new_x="LMARGIN",new_y="NEXT")
            pdf.set_font("Helvetica","",11); pdf.cell(0,8,clean(f"{email}  |  {phone}"),new_x="LMARGIN",new_y="NEXT"); pdf.ln(4)
            for h,tx in [("SUMMARY",summary),("SKILLS",skills),("EXPERIENCE",exp),("EDUCATION",edu)]:
                if tx:
                    pdf.set_font("Helvetica","B",13); pdf.cell(0,9,h,new_x="LMARGIN",new_y="NEXT")
                    pdf.set_font("Helvetica","",11); pdf.multi_cell(0,6,clean(tx),new_x="LMARGIN",new_y="NEXT"); pdf.ln(3)
            return bytes(pdf.output())
        if name:
            st.download_button("⬇️ Download CV as PDF", data=make_pdf(), file_name=f"{name.replace(' ','_')}_CV.pdf", mime="application/pdf")

# ================= PAGE 5: MOCK INTERVIEW =================
elif page == "🎤 AI Mock Interview":
    st.title("🎤 AI Mock Interview")
    st.write("Select a question, write your answer, then click Submit to get your score.")
    qs = {
        "Tell me about yourself.": ["name","experience","skills","education","project","work","study"],
        "Why are you a good fit for this job?": ["skills","learn","hard work","team","experience","company","contribute"],
        "What is your biggest weakness?": ["learn","improve","weakness","working on","better","practice"],
        "Where do you see yourself in 5 years?": ["learn","grow","career","manager","improve","lead","skills"],
    }
    q = st.selectbox("Choose a question", list(qs.keys()))
    ans = st.text_area("Write your answer here", height=150, placeholder="Write your answer here...")
    if st.button("✅ Submit - Get My Score", type="primary"):
        if not ans.strip(): st.error("Please write your answer first.")
        else:
            sc=0; words=len(ans.split()); low=ans.lower()
            if words>=15: sc+=2
            if words>=40: sc+=2
            found=[k for k in qs[q] if k in low]; sc+=min(len(found),3)
            for w in ["i did","i worked","i built","i created","for example","project"]:
                if w in low: sc+=2; break
            if any(c.isdigit() for c in ans): sc+=1
            sc=min(sc,10)
            st.subheader(f"🎯 Your score: {sc}/10")
            if sc>=7: st.markdown('<div class="good">✅ Good answer!</div>', unsafe_allow_html=True)
            elif sc>=4: st.markdown('<div class="medium">🟡 You can do better</div>', unsafe_allow_html=True)
            else: st.markdown('<div class="poor">🔴 Your answer is too short, please try again</div>', unsafe_allow_html=True)
            st.write("**Tips to improve:**")
            if words<40: st.write("- Give a longer answer (at least 40 words).")
            if not any(c.isdigit() for c in ans): st.write("- Mention a number or result (e.g. 3 projects, 2 years).")

# ================= PAGE 6: FAKE JOB DETECTOR =================
elif page == "🛡️ Fake Job Detector":
    st.title("🛡️ Fake Job Detector")
    st.write("Paste the job post below, then click Submit. The result will show after you click Submit.")
    post = st.text_area("Paste the job post here", height=220, placeholder="Paste the job post here...")
    if st.button("✅ Submit - Check This Job", type="primary"):
        if not post.strip(): st.warning("Please paste the job post first, then click Submit.")
        else:
            text=post.lower(); risk=0; reasons=[]
            has_no_fee = any(x in text for x in ["no fee","no fees","no charges","no registration fee","without fee","free to apply"])
            if has_no_fee: st.success("✅ Good sign: Company clearly says 'No Fee' - Real companies never charge fees.")
            flags = [
                ("registration fee","They ask for money to apply for the job",40,True),
                ("security fee","They ask for a security deposit",40,True),
                ("advance","Advance payment is mentioned",30,True),
                ("fee","Fees are mentioned (real companies do not charge fees)",20,True),
                ("easypaisa","They ask you to send money via Easypaisa / JazzCash",30,False),
                ("jazzcash","They ask you to send money via Easypaisa / JazzCash",30,False),
                ("no experience","No experience needed, but the salary is very high",10,False),
                ("earn daily","Promises daily earnings",20,False),
                ("daily payment","Promises daily earnings",20,False),
                ("100% guaranteed","Promises a 100% guarantee",25,False),
                ("urgent","Pressure to act quickly (urgent)",10,False),
                ("whatsapp","Asks you to contact only through WhatsApp",15,False),
                ("gmail.com","Uses a free email (Gmail) instead of a company email",10,False),
                ("yahoo.com","Uses a free email (Yahoo) instead of a company email",10,False),
                ("work from home","Work from home (check it together with the other signs)",5,False),
                ("copy paste","Copy-paste work with high salary - common scam",25,False),
                ("cnic","Asks for CNIC / Bank details before interview",25,False),
            ]
            for ph,rs,pts,fee in flags:
                if fee and has_no_fee: continue
                if ph in text and rs not in reasons: risk+=pts; reasons.append(rs)
            if "office" in text and "address" in text: risk-=10
            if "rozee.pk" in text or "linkedin" in text: risk-=5
            risk=max(0,min(risk,100))
            st.subheader(f"⚠️ Risk Score: {risk}/100"); st.progress(risk/100)
            if risk>=50: st.error("🚨 This job looks FAKE! Do not pay any money.")
            elif risk>=20: st.warning("🟡 This job looks suspicious. Verify the company yourself.")
            else: st.success("✅ No major red flags found. Still, check the company website."); st.balloons()
            if reasons:
                st.write("**Suspicious things found:**")
                for r in reasons: st.write(f"- {r}")
            else: st.write("**No suspicious things found. This job looks safe.**")
            st.info("Remember: you never need to pay money to get a real job.")
    else: st.info("👆 Paste the job post above, then click Submit.")

# ================= PAGE 7: FREELANCE GUIDE =================
elif page == "💻 Freelance Guide":
    st.title("💻 Freelance Guide")
    st.write("A simple guide to creating your Fiverr and Upwork accounts.")
    c1,c2,c3 = st.columns(3)
    c1.link_button("🟢 Open Fiverr ↗","https://www.fiverr.com",type="primary")
    c2.link_button("🔵 Open Upwork ↗","https://www.upwork.com",type="primary")
    c3.link_button("💳 Open Payoneer ↗","https://www.payoneer.com",type="primary")
    st.write("")
    t1,t2,t3 = st.tabs(["Fiverr","Upwork","Tips for Pakistan"])
    with t1:
        st.header("🟢 How to create a Fiverr account")
        st.link_button("👉 Open Fiverr.com - Join Now","https://www.fiverr.com/join",type="primary")
        st.markdown("""
1. Go to **fiverr.com** and click **Join**.
2. Sign up with your email (or with Google).
3. Verify your email (a link will arrive in your inbox).
4. Click **Become a Seller**.
5. Build your profile: a **clear photo**, your name and a short introduction.
6. Choose your **skills** and languages (Urdu, English).
7. Verify your phone number.
8. Create your first **Gig** - Good title, 3 packages, good images.
9. Connect **Payoneer** or a bank account to receive payments.
        """)
    with t2:
        st.header("🔵 How to create an Upwork account")
        st.link_button("👉 Open Upwork.com - Sign Up Now","https://www.upwork.com/nx/signup/",type="primary")
        st.markdown("""
1. Go to **upwork.com**, click **Sign Up** and choose **Freelancer**.
2. Create an account with email and password, then verify your email.
3. Choose your **skills** and category.
4. Write a **professional title** (e.g. *Web Developer | Python | Streamlit*).
5. Write your **overview** (your experience and what you can do).
6. Add education, experience, hourly rate and clear photo.
7. Verify your identity (CNIC / passport + video selfie).
8. Use **Connects** to send proposals to jobs.
        """)
    with t3:
        st.header("🇵🇰 Tips for freelancers in Pakistan")
        st.link_button("💳 Create Payoneer Account (For Payments)","https://www.payoneer.com",type="primary")
        st.markdown("""
- Create a **Payoneer** account - your Fiverr / Upwork payments are received there.
- Keep only **one** account on each platform.
- Take **small orders** at the start to collect reviews.
- Reply to clients within **24 hours**.
- Do not take payments outside the platform.
- **Avoid scams:** if someone asks for money to give you a job, say no.
        """)
    st.success("First learn a skill (Roadmap page), then create your account here 🚀")

# ================= PAGE 8: SALARY CALCULATOR =================
elif page == "💰 Salary Calculator":
    st.title("💰 Salary Calculator")
    st.write("Select your skill and experience, then click Submit to see your expected salary in Pakistan.")
    skill = st.selectbox("Select Your Skill / Career", ["Web Developer", "Graphic Designer", "Digital Marketer", "Data Analyst", "Video Editor", "Content Writer"])
    exp = st.selectbox("Your Experience", ["Fresher (0 Year)", "1 Year", "2 Years", "3+ Years"])
    city = st.selectbox("Your City", ["Lahore", "Karachi", "Islamabad", "Mandi Bahauddin", "Other"])
    if st.button("✅ Submit - Calculate My Salary", type="primary"):
        salaries = {
            "Web Developer": {"Fresher (0 Year)": "Rs. 40,000 - 70,000", "1 Year": "Rs. 70,000 - 120,000", "2 Years": "Rs. 120,000 - 200,000", "3+ Years": "Rs. 200,000 - 350,000"},
            "Graphic Designer": {"Fresher (0 Year)": "Rs. 30,000 - 50,000", "1 Year": "Rs. 50,000 - 90,000", "2 Years": "Rs. 90,000 - 150,000", "3+ Years": "Rs. 150,000 - 250,000"},
            "Digital Marketer": {"Fresher (0 Year)": "Rs. 35,000 - 60,000", "1 Year": "Rs. 60,000 - 100,000", "2 Years": "Rs. 100,000 - 180,000", "3+ Years": "Rs. 180,000 - 300,000"},
            "Data Analyst": {"Fresher (0 Year)": "Rs. 50,000 - 80,000", "1 Year": "Rs. 80,000 - 140,000", "2 Years": "Rs. 140,000 - 220,000", "3+ Years": "Rs. 220,000 - 400,000"},
            "Video Editor": {"Fresher (0 Year)": "Rs. 30,000 - 55,000", "1 Year": "Rs. 55,000 - 95,000", "2 Years": "Rs. 95,000 - 160,000", "3+ Years": "Rs. 160,000 - 280,000"},
            "Content Writer": {"Fresher (0 Year)": "Rs. 25,000 - 45,000", "1 Year": "Rs. 45,000 - 80,000", "2 Years": "Rs. 80,000 - 130,000", "3+ Years": "Rs. 130,000 - 220,000"},
        }
        result = salaries[skill][exp]
        st.success(f"🎉 Your Expected Salary in {city} is:")
        st.subheader(f"💰 {result} / month")
        st.info(f"Tip: If you learn {skill} + English + 2 projects, you can get the higher side of this salary.")
        st.write("**Top Companies Hiring:** Systems Ltd, NetSol, 10Pearls, Arbisoft, and many Software Houses in Lahore / Islamabad.")

# ================= PAGE 9: INTERNSHIP FINDER =================
elif page == "🎓 Internship Finder":
    st.title("🎓 Internship Finder")
    st.write("Find the best internships in Pakistan. Click any button to open the website.")
    st.subheader("🔍 Choose Your Field")
    field = st.selectbox("Select Field", ["IT / Software", "Marketing", "Design", "Finance / Accounts"])
    if st.button("✅ Submit - Show Internships", type="primary"):
        st.success(f"Showing Internships for: **{field}**")
        if field == "IT / Software":
            st.markdown("""
            **1. Systems Ltd Internship** - Lahore / Islamabad - Paid
            **2. NetSol Internship** - Lahore - Paid
            **3. Google Summer of Code** - Online - Paid in Dollars
            **4. Punjab IT Board (PITB) Internship** - Lahore - Government
            """)
            c1,c2 = st.columns(2)
            c1.link_button("🔗 Rozee.pk Internships ↗","https://www.rozee.pk/internship-jobs",type="primary")
            c2.link_button("🔗 LinkedIn Internships ↗","https://www.linkedin.com/jobs/internship-jobs",type="primary")
        elif field == "Marketing":
            st.markdown("""
            **1. Daraz Marketing Internship** - Karachi / Lahore - Paid
            **2. Jazz Marketing Internship** - Islamabad - Paid
            **3. Foodpanda Marketing Internship** - Karachi - Paid
            """)
            c1,c2 = st.columns(2)
            c1.link_button("🔗 Rozee.pk Internships ↗","https://www.rozee.pk/internship-jobs",type="primary")
            c2.link_button("🔗 Indeed Internships ↗","https://pk.indeed.com/jobs?q=internship",type="primary")
        elif field == "Design":
            st.markdown("""
            **1. Design Agency Internship** - Lahore - Paid / Unpaid
            **2. Upwork / Fiverr** - Start as a freelancer designer
            **3. Behance Internships** - Online
            """)
            st.link_button("🔗 Behance Jobs ↗","https://www.behance.net/joblist",type="primary")
        else:
            st.markdown("""
            **1. Bank Alfalah Internship** - Karachi / Lahore - Paid
            **2. HBL Internship** - All Pakistan - Paid
            **3. KPMG / PwC Internship** - Karachi / Lahore - Paid
            """)
            st.link_button("🔗 Rozee.pk Finance Internships ↗","https://www.rozee.pk/internship-jobs",type="primary")
        st.info("Tip: Apply with the CV you made in CV Builder page. A good CV increases your chance by 80%.")

# ================= PAGE 10: SUCCESS STORIES - CLICKABLE =================
elif page == "🏆 Success Stories":
    st.title("🏆 Success Stories")
    st.write("Real stories of Pakistani students who started from zero and became successful. Get motivated!")
    st.info("Note: These are example success stories to motivate you. Click the button below each story to go to the original learning platform.")
    st.markdown("""<div class="story-card" style="border-left: 6px solid #00c6ff;"><h3>👨‍💻 Ahmed - From Mandi Bahauddin to Software House</h3><p>Ahmed was a student from a small village. He learned Python from YouTube for 6 months. Today he works in a software house in Lahore and earns Rs. 150,000 per month.</p></div>""", unsafe_allow_html=True)
    st.link_button("▶️ Watch Same Python Course on YouTube - Like Ahmed ↗", "https://www.youtube.com/results?search_query=python+course+for+beginners+in+urdu", type="primary")
    st.write("")
    st.markdown("""<div class="story-card" style="border-left: 6px solid #ff6a00;"><h3>👩‍🎨 Ayesha - Graphic Designer on Fiverr</h3><p>Ayesha started with Canva on her mobile. She made her first logo for Rs. 500. Today she has 200+ reviews on Fiverr and earns in Dollars every month.</p></div>""", unsafe_allow_html=True)
    st.link_button("🟢 See Real Fiverr Designers - Like Ayesha ↗", "https://www.fiverr.com/categories/graphics-design", type="primary")
    st.write("")
    st.markdown("""<div class="story-card" style="border-left: 6px solid #00b894;"><h3>🧑‍💼 Bilal - Digital Marketer</h3><p>Bilal had no job after graduation. He learned Facebook Ads from free courses. Today he manages ads for 5 shops in his city and earns Rs. 120,000 per month.</p></div>""", unsafe_allow_html=True)
    st.link_button("🔵 Learn Same Facebook Ads Course - Like Bilal ↗", "https://www.facebook.com/business/learn", type="primary")
    st.write("")
    st.markdown("""<div class="story-card" style="border-left: 6px solid #6c5ce7;"><h3>👨‍🎓 Usman - From Intern to Manager</h3><p>Usman did a free internship for 3 months without salary. He worked hard and learned. After 2 years, he is now a Team Lead in the same company.</p></div>""", unsafe_allow_html=True)
    st.link_button("💼 See Real Internships on LinkedIn - Like Usman ↗", "https://www.linkedin.com/jobs/internship-jobs", type="primary")
    st.write("")
    st.success("💡 Your story can be next! Start today - Go to Roadmap page and start Week 1.")
    st.button("🚀 Start My Success Story - Go to Roadmap", type="primary",
              on_click=go_to_page, args=("📅 30-Day Roadmap",))