# data.py
from quiz import Quiz

# 기본 상식 퀴즈 데이터 (5개 이상)
DEFAULT_QUIZZES = [
    # 🌍 역사/지리
    Quiz(
        question="대한민국의 수도는?",
        choices=["부산", "인천", "서울", "대전"],
        answer=3
    ),
    Quiz(
        question="한글을 창제한 조선의 왕은?",
        choices=["태조", "태종", "세종대왕", "성종"],
        answer=3
    ),
    
    # 🔬 과학
    Quiz(
        question="물의 화학식은?",
        choices=["CO2", "H2O", "O2", "NaCl"],
        answer=2
    ),
    Quiz(
        question="태양계에서 가장 큰 행성은?",
        choices=["토성", "천왕성", "해왕성", "목성"],
        answer=4
    ),
    
    # 🎬 영화/문화
    Quiz(
        question="영화 '기생충'으로 아카데미 작품상을 받은 감독은?",
        choices=["박찬욱", "봉준호", "김기덕", "이창동"],
        answer=2
    ),
    Quiz(
        question="마블 영화에서 타노스가 모은 인피니티 스톤의 개수는?",
        choices=["4개", "5개", "6개", "7개"],
        answer=3
    ),
    
    # 📚 일반 상식
    Quiz(
        question="Python 프로그래밍 언어를 만든 사람은?",
        choices=["Linus Torvalds", "Guido van Rossum", "James Gosling", "Bjarne Stroustrup"],
        answer=2
    ),
]