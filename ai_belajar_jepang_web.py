import streamlit as st
import random

# ===== DATABASE KOSAKATA =====
vocabulary = [
    {"jp": "こんにちは", "id": "halo"},
    {"jp": "ありがとう", "id": "terima kasih"},
    {"jp": "さようなら", "id": "selamat tinggal"},
    {"jp": "すみません", "id": "permisi"},
    {"jp": "はい", "id": "ya"},
    {"jp": "いいえ", "id": "tidak"},
    {"jp": "水", "id": "air"},
    {"jp": "ご飯", "id": "nasi"},
]

# ===== SESSION STATE =====
if "score" not in st.session_state:
    st.session_state.score = 0

if "current_word" not in st.session_state:
    st.session_state.current_word = random.choice(vocabulary)

# ===== UI =====
st.set_page_config(page_title="AI Belajar Bahasa Jepang", page_icon="🇯🇵")

st.title("🇯🇵 AI Belajar Bahasa Jepang")
st.write("Belajar kosakata Jepang dengan kuis interaktif")

# ===== MENU =====
menu = st.sidebar.selectbox(
    "Pilih Menu",
    ["📘 Kosakata", "🤖 Kuis", "ℹ️ Tentang Aplikasi"]
)

# ===== KOSAKATA =====
if menu == "📘 Kosakata":
    st.subheader("Daftar Kosakata Jepang")
    for word in vocabulary:
        st.write(f"*{word['jp']}* — {word['id']}")

# ===== KUIS =====
elif menu == "🤖 Kuis":
    st.subheader("Kuis Bahasa Jepang")

    st.write(
        f"Apa arti dari kata Jepang berikut?"
    )

    st.markdown(
        f"## {st.session_state.current_word['jp']}"
    )

    user_answer = st.text_input("Jawaban kamu:")

    if st.button("Cek Jawaban"):
        correct_answer = st.session_state.current_word["id"]

        if user_answer.lower() == correct_answer:
            st.success("✅ Benar! Hebat!")
            st.session_state.score += 1
        else:
            st.error(f"❌ Salah. Jawaban benar: *{correct_answer}*")

        st.session_state.current_word = random.choice(vocabulary)

    st.info(f"🎯 Skor kamu: {st.session_state.score}")

# ===== ABOUT =====
elif menu == "ℹ️ Tentang Aplikasi":
    st.subheader("Tentang")
    st.write(
        """
        Aplikasi ini dibuat untuk membantu belajar bahasa Jepang
        secara sederhana dan menyenangkan.

        Versi ini bisa dikembangkan menjadi:
        - AI percakapan bahasa Jepang
        - Koreksi kalimat otomatis
        - Pronunciation audio
        - Aplikasi mobile
        """
    )

st.caption("🚀 Dibuat dengan Python & Streamlit")