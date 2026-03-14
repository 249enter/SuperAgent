import streamlit as st
import datetime

st.set_page_config(page_title="249 Super Agent", page_icon="🤩", layout="centered")

st.title("🤩 249 Super Agent")
st.write("스마트폰과 PC 어디서든 접속 가능한 비디오 자동화 키오스크입니다.")

category_list = ["카테고리", "건강/과일", "건강/식품", "건강/음식", "건강/레시피", "쿠팡추천", "인생조언", "인생사연", "애완동물"]
style_list = ["엑셀 설정 따르기 (Auto)", "Cinematic", "Photography", "90s Retro Anime", "Oldschool Comic", "CGI Noir", "Claynimation", "Dark Fantasy", "Digital Painting", "Dreamcore", "Editorial Blur", "Felted", "Glowwave", "Golden Age Cinema", "Inkflow", "Moody Realism", "Old VHS", "Pixel Art", "Quiet Blue Hour", "Retro Line Art", "Silver Hue Analog", "Simple Flat Animation", "Soft Infrared", "Stylized 3Dtoon", "Sunny Nostalgia", "Synthwave", "Vintage Black & White", "Watercolor", "Whimsy Animation", "Y2K Analog"]
lang_list = ["한국어", "영어", "중국어", "일본어", "스페인어", "힌디어(인도)", "태국어", "베트남어", "인도네시아어"]

with st.form("order_form"):
    st.subheader("📝 기본 정보 입력")
    topic = st.text_input("주제 (직접 입력)")
    category = st.selectbox("카테고리", category_list)

    st.subheader("⚙️ 생성 옵션")
    col1, col2 = st.columns(2)
    
    with col1:
        script_mode = st.selectbox("대본 스타일", ["상품", "스토리", "정보"])
        vlen = st.selectbox("길이", ["60", "30"])
        scene_var = st.selectbox("장면", ["자동", "5~6", "8~10"])
        
    with col2:
        visual_style = st.selectbox("스타일", style_list)
        script_lang = st.selectbox("언어", lang_list)
        char_var = st.selectbox("글자수", ["자동", "140~160", "280~310"])

    submitted = st.form_submit_button("작업 실행 🌎 Super Agent", use_container_width=True)

if submitted:
    if not topic.strip():
        st.warning("먼저 주제를 입력해주세요.")
    else:
        st.success(f"✨ '{topic}' 주제로 영상 제작이 대기열에 등록되었습니다!")
        st.info("이 데이터는 향후 구글 스프레드시트(주문서)로 전송되어, 켜져 있는 집 PC가 작업을 시작하는 신호탄이 됩니다.")