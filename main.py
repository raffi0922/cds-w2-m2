# main.py
def display_menu():
    print("\n========================================")
    print("        🎯 나만의 퀴즈 게임 🎯")
    print("========================================")
    print("1. 퀴즈 풀기")
    print("2. 퀴즈 추가")
    print("3. 퀴즈 목록")
    print("4. 점수 확인")
    print("5. 종료")
    print("========================================")


def main():
    print("프로그램을 시작합니다.")
    
    while True:
        display_menu()
        
        choice = input("선택: ").strip()  # 앞뒤 공백 제거
        
        if choice == "1":
            print("📝 퀴즈 풀기 (준비 중)")
        elif choice == "2":
            print("📌 퀴즈 추가 (준비 중)")
        elif choice == "3":
            print("📋 퀴즈 목록 (준비 중)")
        elif choice == "4":
            print("🏆 점수 확인 (준비 중)")
        elif choice == "5":
            print("👋 프로그램을 종료합니다.")
            break
        else:
            print("⚠️ 잘못된 입력입니다. 1-5 사이의 숫자를 입력하세요.")


# 이 파일을 직접 실행할 때만 main() 호출
if __name__ == "__main__":
    main()