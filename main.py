
import streamlit as st

# 페이지 기본 설정
st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="🍱",
    layout="centered"
)

# 앱 제목
st.title("💗 두근두근 급식실")
st.subheader("12월 21일 (월) 점심 메뉴 🍱")

st.write("오늘의 급식 메뉴에 하트를 눌러 주세요!")
st.divider()

# 오늘의 급식 메뉴
menus = [
    "🍚 추가밥",
    "🍲 영양닭죽",
    "🥩 돈육메추리알조림",
    "🦑 오징어초무침",
    "🥬 동치미",
    "🍠 군고구마",
    "🥛 흰우유"
]

# 메뉴별 하트 수를 저장하는 공간
# 처음에는 모든 메뉴의 하트 수를 0으로 설정
if "heart_counts" not in st.session_state:
    st.session_state.heart_counts = {
        menu: 0 for menu in menus
    }

# 메뉴를 한 줄씩 화면에 표시
for i, menu in enumerate(menus):

    # 메뉴 이름과 하트 버튼을 나란히 배치
    col1, col2 = st.columns([4, 1])

    with col1:
        st.markdown(f"### {menu}")

    with col2:
        # 버튼을 누르면 해당 메뉴의 하트 수 증가
        if st.button(
            f"❤️ {st.session_state.heart_counts[menu]}",
            key=f"heart_{i}",
            use_container_width=True
        ):
            st.session_state.heart_counts[menu] += 1

            # 버튼을 누른 결과를 바로 화면에 반영
            st.rerun()

    st.divider()

# 마무리 문구
st.markdown(
    "<h3 style='text-align: center;'>"
    "오늘도 맛있는 급식 먹고 힘내요! 💕"
    "</h3>",
    unsafe_allow_html=True
)
