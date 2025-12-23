import streamlit as st

# 페이지 설정
st.set_page_config(page_title="나의 파스텔 MBTI", page_icon="✨", layout="centered")

# 커스텀 CSS (파스텔 톤 및 감성 디자인)
st.markdown("""
    <style>
    .main {
        background-color: #fdfbfb;
    }
    .stApp {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    }
    h1 {
        color: #7a8ba8;
        font-family: 'Nanum Gothic', sans-serif;
        text-align: center;
        padding-bottom: 20px;
    }
    .question-box {
        background-color: rgba(255, 255, 255, 0.7);
        padding: 20px;
        border-radius: 15px;
        margin-bottom: 10px;
        border: 1px solid #e0e0e0;
    }
    .result-card {
        background-color: #ffffff;
        padding: 30px;
        border-radius: 20px;
        box-shadow: 0 10px 25px rgba(0,0,0,0.05);
        text-align: center;
        border-top: 10px solid #ffcfdf;
    }
    .stButton>button {
        background-color: #ffcfdf;
        color: #555;
        border-radius: 20px;
        border: none;
        padding: 10px 25px;
        font-weight: bold;
        transition: 0.3s;
    }
    .stButton>button:hover {
        background-color: #fec1d5;
        transform: scale(1.05);
    }
    </style>
    """, unsafe_allow_html=True)

# MBTI 질문 데이터 (총 12개)
questions = [
    {"q": "주말에는 주로 어떻게 시간을 보내나요?", "options": ["사람들을 만나며 에너지를 채운다", "집에서 혼자 쉬며 에너지를 채운다"], "type": "EI"},
    {"q": "새로운 사람을 만났을 때 당신은?", "options": ["먼저 말을 걸고 분위기를 주도한다", "상대방이 말을 걸 때까지 기다리는 편이다"], "type": "EI"},
    {"q": "파티나 모임에서 당신의 모습은?", "options": ["중심에서 즐겁게 대화한다", "벽 근처나 조용한 곳에서 친한 사람과 대화한다"], "type": "EI"},
    
    {"q": "사과를 보면 어떤 생각이 먼저 드나요?", "options": ["빨갛고 동그랗고 맛있겠다", "뉴턴의 사과? 백설공주? 사과 농장의 미래?"], "type": "SN"},
    {"q": "여행을 갈 때 당신이 더 선호하는 것은?", "options": ["유명한 맛집과 랜드마크 방문하기", "그 도시의 분위기에 젖어 상상에 빠지기"], "type": "SN"},
    {"q": "설명서를 읽을 때 당신은?", "options": ["적혀있는 순서대로 꼼꼼히 따라한다", "대충 훑어보고 직관적으로 조립한다"], "type": "SN"},
    
    {"q": "친구가 '나 우울해서 화분 샀어'라고 한다면?", "options": ["무슨 화분 샀어?", "왜 우울해? 무슨 일 있었어?"], "type": "TF"},
    {"q": "문제를 해결할 때 더 중요하게 생각하는 것은?", "options": ["객관적인 사실과 효율성", "주변 사람들의 감정과 관계"], "type": "TF"},
    {"q": "영화가 슬플 때 당신의 반응은?", "options": ["스토리가 논리적인지 분석하게 된다", "주인공의 감정에 이입되어 눈물이 난다"], "type": "TF"},
    
    {"q": "약속 장소에 갈 때 당신은?", "options": ["미리 경로와 시간을 확인하고 나간다", "준비되는 대로 적당히 시간 맞춰 나간다"], "type": "JP"},
    {"q": "과제를 하거나 업무를 볼 때 스타일은?", "options": ["미리 계획을 세워 여유 있게 끝낸다", "벼락치기의 스릴을 즐기며 마지막에 집중한다"], "type": "JP"},
    {"q": "방 정리를 할 때 당신의 스타일은?", "options": ["물건마다 정해진 위치가 있어야 마음이 편하다", "어디에 뭐가 있는지 나만 알면 상관없다"], "type": "JP"},
]

def calculate_mbti(answers):
    scores = {"E": 0, "I": 0, "S": 0, "N": 0, "T": 0, "F": 0, "J": 0, "P": 0}
    for i, ans in enumerate(answers):
        q_type = questions[i]["type"]
        if ans == 0: # 첫 번째 옵션 선택
            scores[q_type[0]] += 1
        else: # 두 번째 옵션 선택
            scores[q_type[1]] += 1
            
    mbti = ""
    mbti += "E" if scores["E"] >= scores["I"] else "I"
    mbti += "S" if scores["S"] >= scores["N"] else "N"
    mbti += "T" if scores["T"] >= scores["F"] else "F"
    mbti += "J" if scores["J"] >= scores["P"] else "P"
    return mbti

def get_theme(mbti):
    themes = {
        "ENFP": {"desc": "자유로운 영혼의 활동가", "img": "무지개빛 솜사탕과 비눗방울 테마", "color": "#FFDEE9"},
        "INFJ": {"desc": "선의의 옹호자", "img": "새벽녘 안개 낀 숲과 촛불 테마", "color": "#E0C3FC"},
        "ESTP": {"desc": "모험을 즐기는 사업가", "img": "네온 사인이 빛나는 도심 테마", "color": "#FBAB7E"},
        "ISFJ": {"desc": "용감한 수호자", "img": "따뜻한 차 한 잔과 베이지색 니트 테마", "color": "#D4FC79"},
        "ENTP": {"desc": "뜨거운 논쟁을 즐기는 변론가", "img": "아이디어가 넘치는 복잡한 연구실 테마", "color": "#85FFBD"},
        "INTJ": {"desc": "용의주도한 전략가", "img": "미니멀한 서재와 체스판 테마", "color": "#A9C9FF"},
        "ENFJ": {"desc": "정의로운 사회운동가", "img": "함께 웃는 사람들과 햇살 테마", "color": "#FAACA8"},
        "INFP": {"desc": "열정적인 중재자", "img": "보랏빛 밤하늘과 별자리 테마", "color": "#B794F4"},
        "ESTJ": {"desc": "엄격한 관리자", "img": "정돈된 책상과 만년필 테마", "color": "#FEE140"},
        "ISTJ": {"desc": "청렴결백한 논리주의자", "img": "고요한 도서관과 원목 가구 테마", "color": "#E2E2E2"},
        "ESFP": {"desc": "자유로운 영혼의 연예인", "img": "화려한 꽃밭과 여름 축제 테마", "color": "#FF9A8B"},
        "ISFP": {"desc": "호기심 많은 예술가", "img": "수채화 물감과 들꽃 테마", "color": "#84fab0"},
        "ENTJ": {"desc": "대담한 통솔자", "img": "높은 빌딩 꼭대기의 야경 테마", "color": "#43e97b"},
        "INTP": {"desc": "논리적인 사색가", "img": "우주의 신비와 푸른 조명 테마", "color": "#5ee7df"},
        "ESFJ": {"desc": "사교적인 외교관", "img": "갓 구운 빵 냄새와 포근한 주방 테마", "color": "#f6d365"},
        "ISTP": {"desc": "만능 재주꾼", "img": "금속 부품과 빈티지 바이크 테마", "color": "#cfd9df"},
    }
    return themes.get(mbti, {"desc": "신비로운 존재", "img": "구름 위 산책 테마", "color": "#ffffff"})

# 앱 로직
st.markdown("<h1>🎨 나의 파스텔 MBTI 테스트</h1>", unsafe_allow_html=True)
st.write("<p style='text-align: center; color: #666;'>12가지 질문을 통해 당신의 성향과 어울리는 무드를 찾아보세요.</p>", unsafe_allow_html=True)

if 'answers' not in st.session_state:
    st.session_state.answers = [None] * 12

# 질문 출력
for i, q in enumerate(questions):
    st.markdown(f"<div class='question-box'>", unsafe_allow_html=True)
    st.write(f"**Q{i+1}. {q['q']}**")
    choice = st.radio(f"Select_{i}", q["options"], key=f"q_{i}", label_visibility="collapsed")
    st.session_state.answers[i] = 0 if choice == q["options"][0] else 1
    st.markdown("</div>", unsafe_allow_html=True)

# 결과 확인 버튼
if st.button("결과 확인하기 ✨"):
    if None in st.session_state.answers:
        st.warning("모든 질문에 답해주세요!")
    else:
        mbti_result = calculate_mbti(st.session_state.answers)
        theme_info = get_theme(mbti_result)
        
        st.balloons()
        st.markdown(f"""
            <div class="result-card" style="border-top-color: {theme_info['color']};">
                <h2 style="color: #444;">당신의 결과는...</h2>
                <h1 style="font-size: 60px; margin: 10px 0; color: {theme_info['color']}; text-shadow: 2px 2px 4px rgba(0,0,0,0.1);">{mbti_result}</h1>
                <h3 style="color: #666;">{theme_info['desc']}</h3>
                <hr style="border: 0; border-top: 1px solid #eee; margin: 20px 0;">
                <p style="font-size: 18px;">✨ <b>당신에게 어울리는 테마:</b></p>
                <p style="font-size: 22px; color: #555;">{theme_info['img']}</p>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("다시 검사하기"):
            st.rerun()

st.markdown("<p style='text-align: center; color: #aaa; font-size: 12px; margin-top: 50px;'>© 2024 Pastel MBTI. Created with Love.</p>", unsafe_allow_html=True)
