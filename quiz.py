# quiz.py

class Quiz:
    """
    개별 퀴즈 하나를 표현하는 클래스
    
    속성:
        question (str): 문제 텍스트
        choices (list): 4개의 선택지
        answer (int): 정답 번호 (1~4)
    """
    
    def __init__(self, question: str, choices: list, answer: int):
        """
        Quiz 객체 초기화
        
        Args:
            question: 문제 텍스트
            choices: 선택지 4개 리스트
            answer: 정답 번호 (1~4)
        """
        self.question = question
        self.choices = choices
        self.answer = answer
    
    def display(self, number: int):
        """
        문제와 선택지를 출력하는 메서드
        
        Args:
            number: 문제 번호 (예: 1, 2, 3...)
        """
        print(f"\n----------------------------------------")
        print(f"[문제 {number}]")
        print(f"{self.question}")
        print()
        
        # 선택지 출력 (인덱스 0부터 시작이므로 +1)
        for i, choice in enumerate(self.choices):
            print(f"  {i + 1}. {choice}")
        print()
    
    def check_answer(self, user_answer: int) -> bool:
        """
        사용자 정답을 확인하는 메서드
        
        Args:
            user_answer: 사용자가 입력한 번호 (1~4)
            
        Returns:
            bool: 정답이면 True, 오답이면 False
        """
        return self.answer == user_answer
    
    def to_dict(self) -> dict:
        """
        Quiz 객체를 딕셔너리로 변환 (JSON 저장용)
        
        Returns:
            dict: {"question": ..., "choices": [...], "answer": ...}
        """
        return {
            "question": self.question,
            "choices": self.choices,
            "answer": self.answer
        }
    
    @classmethod
    def from_dict(cls, data: dict):
        """
        딕셔너리에서 Quiz 객체 생성 (JSON 불러오기용)
        
        Args:
            data: {"question": ..., "choices": [...], "answer": ...}
            
        Returns:
            Quiz: 새로운 Quiz 객체
        """
        return cls(
            question=data["question"],
            choices=data["choices"],
            answer=data["answer"]
        )