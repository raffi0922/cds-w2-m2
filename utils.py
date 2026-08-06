# utils.py

def get_number_input(prompt: str, min_value: int, max_value: int) -> int:
    """
    숫자 입력을 받아 검증하는 함수
    - 앞뒤 공백 제거
    - 빈 입력 처리
    - 숫자 변환 실패 처리
    - 범위 검증
    """
    while True:
        try:
            user_input = input(prompt).strip()  # 앞뒤 공백 제거
            
            # 빈 입력 처리
            if not user_input:
                print(f"⚠️ 입력이 비어있습니다. {min_value}-{max_value} 사이의 숫자를 입력하세요.")
                continue
            
            # 숫자 변환 시도
            number = int(user_input)
            
            # 범위 확인
            if number < min_value or number > max_value:
                print(f"⚠️ {min_value}-{max_value} 사이의 숫자를 입력하세요.")
                continue
            
            return number  # 검증 통과 시 반환
            
        except ValueError:
            # int() 변환 실패 시 (예: "abc" 입력)
            print(f"⚠️ 숫자를 입력해주세요. (예: {min_value})")


def get_text_input(prompt: str) -> str:
    """
    텍스트 입력을 받는 함수
    - 빈 입력 처리
    """
    while True:
        user_input = input(prompt).strip()
        
        if not user_input:
            print("⚠️ 내용을 입력해주세요.")
            continue
        
        return user_input