from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# 1. 교구 데이터베이스 정의
tools_db = [
    {
        "name": "수 모형",
        "icon": "🔢",
        "keywords": ["덧셈", "뺄셈", "더하기", "빼기", "수의 크기", "받아올림", "받아내림",
                     "연산", "자릿수", "일의 자리", "십의 자리", "백의 자리", "계산", "숫자", "수"],
        "description": "기본적인 연산 원리와 자릿수 개념을 익히는데 좋습니다."
    },
    {
        "name": "칠교판",
        "icon": "📐",
        "keywords": ["도형", "넓이", "삼각형", "사각형", "모양", "채우기", "기하",
                     "조각", "퍼즐", "평면도형", "직사각형", "정사각형", "모양 만들기"],
        "description": "도형의 감각과 공간 지각 능력을 키우는데 효과적입니다."
    },
    {
        "name": "분수 막대",
        "icon": "📊",
        "keywords": ["분수", "단위분수", "크기 비교", "전체와 부분", "나눗셈", "나누기",
                     "분자", "분모", "진분수", "가분수", "대분수", "분수의 덧셈", "분수의 뺄셈",
                     "통분", "약분"],
        "description": "추상적인 분수 개념을 시각적으로 이해할 수 있습니다."
    },
    {
        "name": "도형판 (지오보드)",
        "icon": "📌",
        "keywords": ["다각형", "꼭짓점", "변", "둘레", "넓이", "대칭", "선대칭", "점대칭",
                     "오각형", "육각형", "각", "각도", "도형의 성질"],
        "description": "도형의 성질을 탐구하고 다양한 모양을 만들어볼 수 있습니다."
    },
    {
        "name": "시계",
        "icon": "🕐",
        "keywords": ["시각", "시간", "시침", "분침", "몇 시", "달력", "초침",
                     "오전", "오후", "1시간", "30분", "하루", "분", "초"],
        "description": "시간의 흐름과 시계 보는 법을 학습할 수 있습니다."
    },
    {
        "name": "쌓기나무",
        "icon": "🧱",
        "keywords": ["입체도형", "위에서 본 모양", "앞에서 본 모양", "옆에서 본 모양",
                     "개수", "공간", "블록", "정육면체", "직육면체", "쌓기", "층"],
        "description": "3차원 공간 감각과 입체 도형의 성질을 파악합니다."
    }
]


def recommend_tool(text):
    if not text:
        return []

    text = text.strip()
    recommendations = []

    for tool in tools_db:
        matched_keywords = []
        for keyword in tool["keywords"]:
            if keyword in text:
                matched_keywords.append(keyword)

        if matched_keywords:
            score = len(matched_keywords)
            recommendations.append({
                "name": tool["name"],
                "icon": tool["icon"],
                "description": tool["description"],
                "score": score,
                "matched_keywords": matched_keywords,
                "relevance_percent": min(100, int((score / len(tool["keywords"])) * 100))
            })

    recommendations.sort(key=lambda x: x["score"], reverse=True)
    return recommendations


@app.route("/")
def index():
    return render_template("index.html", tools=tools_db)


@app.route("/recommend", methods=["POST"])
def recommend():
    data = request.get_json()
    text = data.get("text", "")
    results = recommend_tool(text)
    return jsonify(results)
