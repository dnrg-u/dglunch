
import streamlit as st

# =====================================
# 페이지 기본 설정
# =====================================
st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="💗",
    layout="centered"
)

# =====================================
# 앱 제목
# =====================================
st.title("💗 두근두근 급식실")
st.subheader("12월 21일 (월) 점심 메뉴 🍱")

st.write("오늘의 급식 메뉴에 하트를 눌러 주세요!")
st.divider()

# =====================================
# 급식 메뉴와 메뉴별 그림 주소
# =====================================
menus = [
    {
        "name": "추가밥",
        "image": "https://greatsong.github.io/screens/meal/d/ffd61b1c73.webp"
    },
    {
        "name": "영양닭죽",
        "image": "https://greatsong.github.io/screens/meal/d/fd51d3a46a.webp"
    },
    {
        "name": "돈육메추리알조림",
        "image": "https://greatsong.github.io/screens/meal/d/a83c6acd75.webp"
    },
    {
        "name": "오징어초무침",
        "image": "https://greatsong.github.io/screens/meal/d/800f37310d.webp"
    },
    {
        "name": "동치미",
        "image": "https://greatsong.github.io/screens/meal/d/79163127dc.webp"
    },
    {
        "name": "군고구마",
        "image": "https://greatsong.github.io/screens/meal/d/2a390e876f.webp"
    },
    {
        "name": "흰우유",
        "image": "https://greatsong.github.io/screens/meal/d/d09169bac5.webp"
    }
]

# =====================================
# 메뉴별 하트 수 저장
# =====================================

# 처음 실행할 때 모든 메뉴의 하트 수를 0으로 설정
if "heart_counts" not in st.session_state:
    st.session_state.heart_counts = {
        menu["name"]: 0 for menu in menus
    }

# =====================================
# 메뉴 화면 표시
# =====================================

for i, menu in enumerate(menus):

    # 메뉴 그림, 메뉴 이름, 하트 버튼을 배치할 공간 만들기
    col1, col2, col3 = st.columns([1, 3, 1])

    # 왼쪽: 메뉴 그림
    with col1:
        st.image(
            menu["image"],
            width=85
        )

    # 가운데: 메뉴 이름
    with col2:
        st.markdown(f"### {menu['name']}")

    # 오른쪽: 하트 버튼
    with col3:

        # 현재 하트 수를 버튼에 표시
        heart_count = st.session_state.heart_counts[menu["name"]]

        # 버튼을 누르면 해당 메뉴의 하트 수만 1 증가
        if st.button(
            f"❤️ {heart_count}",
            key=f"heart_{i}",
            use_container_width=True
        ):
            st.session_state.heart_counts[menu["name"]] += 1

            # 변경된 하트 수를 화면에 바로 반영
            st.rerun()

    # 메뉴 사이 구분선
    st.divider()

# =====================================
# 마지막 인사말
# =====================================
st.markdown(
    """
    <h3 style="text-align: center; color: #E75480;">
        오늘도 맛있는 급식 먹고 힘내요! 💕
    </h3>
    """,
    unsafe_allow_html=True
)
