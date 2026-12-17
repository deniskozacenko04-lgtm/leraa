
import streamlit as st
from pathlib import Path

# Налаштування сторінки
st.set_page_config(
    page_title="Для Леры ❤️",
    page_icon="🐱",
    layout="centered"
)

# Шлях до файлів
BASE_DIR = Path(__file__).parent

# Стилізація
st.markdown("""
<style>
    .main {
        background-color: #fff7f8;
    }

    .block-container {
        max-width: 650px;
        padding-top: 3rem;
    }

    h1 {
        text-align: center;
        color: #d66b86;
        font-size: 32px !important;
    }

    .message {
        text-align: center;
        color: #bd617a;
        font-size: 23px;
        font-weight: 600;
        padding: 15px 5px;
    }

    .small-message {
        text-align: center;
        font-size: 19px;
        color: #777777;
        margin-top: 15px;
    }

    div.stButton > button {
        width: 100%;
        border-radius: 15px;
        height: 50px;
        font-size: 18px;
        border: 1px solid #e8a4b5;
    }
</style>
""", unsafe_allow_html=True)


# Початковий екран
if "page" not in st.session_state:
    st.session_state.page = 1


def next_page():
    st.session_state.page += 1


# ЕКРАН 1
if st.session_state.page == 1:

    st.title("Ты болеешь?")

    st.image(
        BASE_DIR / "images.jpg",
        width="stretch"
    )

    col1, col2 = st.columns(2)

    with col1:
        st.button(
            "Да ❤️",
            on_click=next_page,
            width="stretch"
        )

    with col2:
        st.button(
            "Нет",
            on_click=next_page,
            width="stretch"
        )


# ЕКРАН 2
elif st.session_state.page == 2:

    st.image(
        BASE_DIR / "5f140d83f1f1d36ec871582cddddf411.png",
        width="stretch"
    )

    st.markdown(
        '<div class="message">'
        'У кошечки боли, у собачки боли, '
        'а у Леры не боли ❤️'
        '</div>',
        unsafe_allow_html=True
    )

    st.button(
        "Далее →",
        on_click=next_page,
        width="stretch"
    )


# ЕКРАН 3
elif st.session_state.page == 3:

    st.image(
        BASE_DIR / "55169_87355.jpg",
        width="stretch"
    )

    st.markdown(
        '<div class="message">'
        'Котик принес тебе теплый чай и фрукты. Не играй в модника и носи шапку) ❤️'
        '</div>',
        unsafe_allow_html=True
    )

