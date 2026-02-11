import streamlit as st
import streamlit.components.v1 as components

# ------------------------------------
# PAGE CONFIG
# ------------------------------------
st.set_page_config(
    page_title="For ❤️",
    page_icon="❤️",
    layout="centered"
)

# ------------------------------------
# HEART BACKGROUND (CSS ONLY)
# ------------------------------------
st.markdown(
    """
    <style>
    .stApp {
        background-color: #F9F8F6;
        overflow: hidden;
    }

    .heart {
        position: fixed;
        bottom: -20px;
        font-size: 20px;
        animation: floatUp 8s linear infinite;
        opacity: 0.7;
        z-index: 0;
    }

    @keyframes floatUp {
        0% { transform: translateY(0); opacity: 0.8; }
        100% { transform: translateY(-120vh); opacity: 0; }
    }
    </style>
    """,
    unsafe_allow_html=True
)

# floating hearts (HTML injected ONCE)
st.markdown(
    """
    <div class="heart" style="left:10%;">❤️</div>
    <div class="heart" style="left:20%; animation-delay:2s;">💖</div>
    <div class="heart" style="left:35%; animation-delay:4s;">❤️</div>
    <div class="heart" style="left:50%; animation-delay:1s;">💕</div>
    <div class="heart" style="left:65%; animation-delay:3s;">❤️</div>
    <div class="heart" style="left:80%; animation-delay:5s;">💘</div>
    """,
    unsafe_allow_html=True
)

# ------------------------------------
# PAGE STATE
# ------------------------------------
if "page" not in st.session_state:
    st.session_state.page = 1

# ------------------------------------
# PAGE 1 — LOVE QUOTES
# ------------------------------------
if st.session_state.page == 1:

    components.html(
        """
        <div style="
            background:#F7A5A5;
            padding:40px;
            border-radius:20px;
            text-align:center;
            font-family: Georgia, serif;
            box-shadow: 0 8px 25px rgba(0,0,0,0.08);
            position: relative;
            z-index: 1;
        ">
            <h1 style="color:#c9184a;">❤️ For You ❤️</h1>

            <p style="font-size:20px;">
                Every love story is beautiful,<br>
                but ours is my favorite.
            </p>

            <p style="font-size:18px; font-style:italic;">
                You are my bestest friend.
            </p>
        </div>
        """,
        height=260
    )

    
    if st.button("💌 Let's Move Ahead Baby..(click) 💌"):
        st.session_state.page = 2
        st.rerun()

# ------------------------------------
# PAGE 2 — VALENTINE QUESTION
# ------------------------------------
elif st.session_state.page == 2:

    components.html(
        """
        <div style="
            background:#F7A5A5;
            padding:45px;
            border-radius:20px;
            text-align:center;
            font-family: 'Times New Roman', serif;
            box-shadow: 0 8px 25px rgba(0,0,0,0.08);
            position: relative;
            z-index: 1;
        ">
            <h1 style="color:#c9184a; font-size:40px;">
                Do you accept unlimited hugs and kisses? ❤️
            </h1>

            <p style="font-size:20px;">
                From all my heart, with all my love,<br>
                I ask you this simple question…
            </p>

            <p style="font-size:18px; font-style:italic;">
                Today, tomorrow, and always —<br>
                will you choose me?
            </p>
        </div>
        """,
        height=320
    )

    st.write("")
    col1, col2 = st.columns(2)

    with col1:
        if st.button("❤️ Yes ❤️"):
            
            st.balloons()
            st.session_state.page=3
            st.rerun()

    with col2:
        if st.button("💖 Of course 💖"):
            st.balloons()
            st.session_state.page=4
            st.rerun()


elif st.session_state.page == 3:
    st.balloons()

    components.html(
        """
        <div style="
            background:#F7A5A5;
            padding:40px;
            border-radius:25px;
            text-align:center;
            font-family: Georgia, serif;
            box-shadow: 0 10px 30px rgba(0,0,0,0.1);
        ">
            <h1 style="color:#c9184a;">💞 Forever Us 💞</h1>

            <p style="font-size:20px;">
                This is how I feel every time I’m with you…"You just made your day better baby..😉 💖"
            </p>

            <img src="https://i.pinimg.com/originals/94/da/f4/94daf4fcc45a4afb878e1f9379d3b6fc.gif"
                 style="width:260px; margin-top:25px; border-radius:15px;">

            <p style="font-size:18px; font-style:italic;">
                Wrapped in love. Safe. Home. Always. ❤️
            </p>
        </div>
        """,
        height=650
    )
    if st.button("⬅️ Back to Start"):
        st.session_state.page = 1
        st.rerun()


    if st.button("⬅️ Back to Love"):
        st.session_state.page = 1
        st.rerun()
        
elif st.session_state.page == 4:
    st.balloons()
    st.snow()

    components.html(
        """
        <div style="
            background:#F7A5A5;
            padding:40px;
            border-radius:25px;
            text-align:center;
            font-family: Georgia, serif;
            box-shadow: 0 10px 30px rgba(0,0,0,0.1);
        ">
            <h1 style="color:#c9184a;">💞 Forever Us 💞</h1>

            <p style="font-size:20px;">
                By The Way I already knew the answer😁.. 💖"
            </p>

            <img src="https://gifdb.com/images/thumbnail/bear-hug-kiss-bubu-dudu-pdyvjfqgohc9pk18.gif"
                 style="width:260px; margin-top:25px; border-radius:15px;">

            <p style="font-size:18px; font-style:italic;">
                Wrapped in love. Safe. Home. Always. ❤️
            </p>
        </div>
        """,
        height=650
    )

    if st.button("⬅️ Back to Start"):
        st.session_state.page = 1
        st.rerun()


    if st.button("⬅️ Back to Love"):
        st.session_state.page = 1
        st.rerun()
