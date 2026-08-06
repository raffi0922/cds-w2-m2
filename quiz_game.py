# quiz_game.py (퀴즈 풀기 기능만 먼저 구현)

from quiz import Quiz
from data import DEFAULT_QUIZZES
from utils import get_number_input


class QuizGame:
    """
    퀴즈 게임 전체를 관리하는 클래스
    """
    
    def __init__(self):
        self.quizzes = list(DEFAULT_QUIZZES)  # 기본 퀴즈 데이터 복사
        self.best_score = 0                   # 최고 점수 (정답 개수)
    
    def play_quiz(self):
        """퀴즈 풀기 기능"""
        
        # 퀴즈가 없는 경우 처리
        if not self.quizzes:
            print("\n📭 등록된 퀴즈가 없습니다. 퀴즈를 먼저 추가해주세요.")
            return
        
        total = len(self.quizzes)
        print(f"\n📝 퀴즈를 시작합니다! (총 {total}문제)")
        
        correct_count = 0  # 정답 개수
        
        # 각 퀴즈 순회
        for i, quiz in enumerate(self.quizzes):
            
            # 문제 출력
            quiz.display(i + 1)
            
            # 정답 입력받기 (utils 사용)
            user_answer = get_number_input("정답 입력: ", 1, 4)
            
            # 정답 확인
            if quiz.check_answer(user_answer):
                print("✅ 정답입니다!")
                correct_count += 1
            else:
                print(f"❌ 오답입니다. 정답은 {quiz.answer}번이었습니다.")
        
        # 결과 계산 (점수 = 정답수 / 전체 * 100)
        score = int((correct_count / total) * 100)
        
        print("\n========================================")
        print(f"🏆 결과: {total}문제 중 {correct_count}문제 정답! ({score}점)")
        
        # 최고 점수 갱신
        if correct_count > self.best_score:
            self.best_score = correct_count
            print("🎉 새로운 최고 점수입니다!")
        
        print("========================================")