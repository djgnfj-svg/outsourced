def filter_number(num):
    category_map = {
        63: "아우터",
        34: "신발",
        64: "상의",
        65: "하의",
        9: "가방",
        66: "지갑",
        7: "패션잡화",
        11: "테크",
        67: "켈렉터블", 
        46: "뷰티",
        43: "캠핑",
        68: "가구/리빙",
        54: "시계",
        
        # 1아우터
        22: "자켓",
        21: "아노락",
        72: "코트",
        20: "패딩",
        73: "기타_아우터",
        
        #2신발
        1: "스니커즈",
        37: "샌들_슬리퍼",
        70: "플랫",
        69: "로퍼",
        55: "더비_레이스업",
        62: "힐_펌프스",
        35: "부츠",
        71: "기타_신발",
        
        #3상의
        27: "반팔",
        26: "긴팔",
        75: "가디건",
        28: "셔츠",
        23: "후드",
        74: "후드집업",
        24: "스웨트셔츠",
        76: "슬리브리스",
        77: "원피스",
        25: "니트",
        78: "기타_상의",
        
        #4하의
        29: "바지",
        30: "반바지",
        50: "스커트",
        79: "레깅스",
        80: "기타_하의",
        
        #5가방
        81: "미니백",
        82: "백팩",
        84: "숄더백",
        87: "토트백",
        83: "크로스백",
        86: "클러치",
        85: "더플백",
        88: "에코백",
        89: "캐리어",
        90: "기타_가방",
        
        #6지갑
        95: "반지갑",
        96: "장지갑",
        97: "카드_지갑",
        98: "체인_지갑",
        99: "기타_지갑",

        #7패션잡화
        100: "귀걸이",
        101: "목걸이",
        102: "팔찌",
        142: "반지",
        53: "기타_주얼리",
        103: "비니",
        104: "버킷햇",
        105: "볼캡",
        106: "기타_모자",
        52: "벨트",
        59: "아이웨어",
        57: "스카프",
        107: "머플러",
        108: "키링",
        109: "넥타이",
        110: "장갑",
        148: "양말",
        111: "기타_패션잡화",

        #8컬렉터블
        114: "베어브릭",
        44: "레고",
        116: "LP_CD",
        117: "기타_컬렉터블",

        #9뷰티
        112: "니치_향수",
        113: "패션_향수",
        143: "립 메이크업",
        144: "베이스 메이크업",
        145: "기타_뷰티",
        
        #10테크
        56: "스마트폰",
        31: "스마트워치",
        130: "케이스",
        134 : "스피커",
        136 : "마우스",
        51: "테블릿",
        131: "노트북",
        133: "헤드폰_이어폰",
        135: "키보드",
        33: "주변기기",
        61: "리퍼비시",
        138: "게임 타이틀",
        139: "기타테크",

        #11캠핑
        140: "테이블",
        122: "컵/보틀",
        118: "텐트",
        123: "기타_캠핑",

        #12가구/리빙
        121: "식기",
        125: "의자",
        126: "쿠션",
        127: "러그",
        129: "기타_가구/리빙",

        #13 시계
        91: "전자_시계"
    }
    
    return category_map.get(num, "해당하는 카테고리가 없습니다.")

def filter_setting():
    result = []
    while True:
        if len(result) > 0:
            print("현재 설정된 카테고리")
            for r in result:
                print(filter_number(r))
            input_msg = '카테고리를 추가하시겠습니까? (y/n): '
        else :
            input_msg = '카테고리를 설정하시겠습니까? (y/n): '
        user_input = input(input_msg)
        if user_input == 'y':
            print('메인 카테고리를 선택해주세요.')
            print('1. 아우터 2. 신발 3. 상의 4. 하의 5. 가방 6. 지갑 7. 패션잡화 8. 컬렉터블 9. 뷰티 10. 테크 11. 캠핑 12. 가구/리빙')
            main_category = input('메인 카테고리를 선택해주세요: ')
            if main_category == '1':
                print('서브 카테고리를 선택해주세요.')
                print('1. 자켓 2. 아노락 3. 코트 4. 패딩 5. 기타 아우터 6. 전체보기')
                sub_category = input('서브 카테고리를 선택해주세요: ')
                if sub_category == '1':
                    result.append(22)
                elif sub_category == '2':
                    result.append(21)
                elif sub_category == '3':
                    result.append(72)
                elif sub_category == '4':
                    result.append(20)
                elif sub_category == '5':
                    result.append(73)
                elif sub_category == '6':
                    result.append(63)
                else :
                    print('\n'*100)
                    print('잘못된 입력입니다.')
                    continue

            elif main_category == '2':
                print('서브 카테고리를 선택해주세요.')
                print('1. 스니커즈 2. 샌들/슬리퍼 3. 플랫 4. 로퍼 5. 더비/레이스업 6. 힐/펌프스 7. 부츠 8. 기타 신발 9. 전체보기')
                sub_category = input('서브 카테고리를 선택해주세요: ')
                if sub_category == '1':
                    result.append(1)
                elif sub_category == '2':
                    result.append(37)
                elif sub_category == '3':
                    result.append(70)
                elif sub_category == '4':
                    result.append(69)
                elif sub_category == '5':
                    result.append(55)
                elif sub_category == '6':
                    result.append(62)
                elif sub_category == '7':
                    result.append(35)
                elif sub_category == '8':
                    result.append(71)
                elif sub_category == '9':
                    result.append(34)
                else :
                    print('\n'*100)
                    print('잘못된 입력입니다.')
                    continue
            elif main_category == '3':
                print('서브 카테고리를 선택해주세요.')
                print('1. 반팔 2. 긴팔 3. 가디건 4. 셔츠 5. 후드 6. 후드집업 7. 스웨트셔츠 8. 슬리브리스 9. 원피스 10. 니트 11. 기타 상의 12. 전체보기')
                sub_category = input('서브 카테고리를 선택해주세요: ')
                if sub_category == '1':
                    result.append(27)
                elif sub_category == '2':
                    result.append(26)
                elif sub_category == '3':
                    result.append(75)
                elif sub_category == '4':
                    result.append(28)
                elif sub_category == '5':
                    result.append(23)
                elif sub_category == '6':
                    result.append(74)
                elif sub_category == '7':
                    result.append(24)
                elif sub_category == '8':
                    result.append(76)
                elif sub_category == '9':
                    result.append(77)
                elif sub_category == '10':
                    result.append(25)
                elif sub_category == '11':
                    result.append(78)
                elif sub_category == '12':
                    result.append(64)
                else :
                    print('\n'*100)
                    print('잘못된 입력입니다.')
                    continue
            elif main_category == '4':
                print('서브 카테고리를 선택해주세요.')
                print('1. 바지 2. 반바지 3. 스커트 4. 레깅스 5. 기타 하의 6. 전체보기')
                sub_category = input('서브 카테고리를 선택해주세요: ')
                if sub_category == '1':
                    result.append(29)
                elif sub_category == '2':
                    result.append(30)
                elif sub_category == '3':
                    result.append(50)
                elif sub_category == '4':
                    result.append(79)
                elif sub_category == '5':
                    result.append(80)
                elif sub_category == '6':
                    result.append(65)
                else :
                    print('\n'*100)
                    print('잘못된 입력입니다.')
                    continue
            elif main_category == '5':
                print('서브 카테고리를 선택해주세요.')
                print('1. 미니백 2. 백팩 3. 숄더백 4. 토트백 5. 크로스백 6. 클러치 7. 더플백 8. 에코백 9. 기타가방 10. 캐리어 11. 전체보기')
                sub_category = input('서브 카테고리를 선택해주세요: ')
                if sub_category == '1':
                    result.append(81)
                elif sub_category == '2':
                    result.append(82)
                elif sub_category == '3':
                    result.append(84)
                elif sub_category == '4':
                    result.append(87)
                elif sub_category == '5':
                    result.append(83)
                elif sub_category == '6':
                    result.append(86)
                elif sub_category == '7':
                    result.append(85)
                elif sub_category == '8':
                    result.append(88)
                elif sub_category == '9':
                    result.append(90)
                elif sub_category == '10':
                    result.append(89)
                elif sub_category == '11':
                    result.append(9)
            elif main_category == '6':
                print('서브 카테고리를 선택해주세요.')
                print('1. 반지갑 2. 장지갑 3. 카드지갑 4. 체인지갑 5. 기타지갑 6. 전체보기')
                sub_category = input('서브 카테고리를 선택해주세요: ')
                if sub_category == '1':
                    result.append(95)
                elif sub_category == '2':
                    result.append(96)
                elif sub_category == '3':
                    result.append(97)
                elif sub_category == '4':
                    result.append(98)
                elif sub_category == '5':
                    result.append(99)
                elif sub_category == '6':
                    result.append(66)
                else :
                    print('\n'*100)
                    print('잘못된 입력입니다.')
                    continue
            elif main_category == '7':
                print('서브 카테고리를 선택해주세요.')
                print('1. 귀걸이 2. 목걸이 3. 팔찌 4. 반지 5. 기타주얼리 6. 비니 7. 버킷햇 8. 볼캡 9. 기타모자 10. 벨트 11. 아이웨어 12. 스카프 13. 머플러 14. 키링 15. 넥타이 16. 장갑 17. 양말 18. 기타패션잡화 19. 전체보기')
                sub_category = input('서브 카테고리를 선택해주세요: ')
                if sub_category == '1':
                    result.append(100)
                elif sub_category == '2':
                    result.append(101)
                elif sub_category == '3':
                    result.append(102)
                elif sub_category == '4':
                    result.append(142)
                elif sub_category == '5':
                    result.append(53)
                elif sub_category == '6':
                    result.append(103)
                elif sub_category == '7':
                    result.append(104)
                elif sub_category == '8':
                    result.append(105)
                elif sub_category == '9':
                    result.append(106)
                elif sub_category == '10':
                    result.append(52)
                elif sub_category == '11':
                    result.append(59)
                elif sub_category == '12':
                    result.append(57)
                elif sub_category == '13':
                    result.append(107)
                elif sub_category == '14':
                    result.append(108)
                elif sub_category == '15':
                    result.append(109)
                elif sub_category == '16':
                    result.append(110)
                elif sub_category == '17':
                    result.append(148)
                elif sub_category == '18':
                    result.append(111)
                elif sub_category == '19':
                    result.append(7)
                else :
                    print('\n'*100)
                    print('잘못된 입력입니다.')
                    continue
            elif main_category == '8':
                print('서브 카테고리를 선택해주세요.')
                print('1. 베어브릭 2. 레고 3. LP_CD 4. 기타컬렉터블 5. 전체보기')
                sub_category = input('서브 카테고리를 선택해주세요: ')
                if sub_category == '1':
                    result.append(114)
                elif sub_category == '2':
                    result.append(44)
                elif sub_category == '3':
                    result.append(116)
                elif sub_category == '4':
                    result.append(117)
                elif sub_category == '5':
                    result.append(67)
                else :
                    print('\n'*100)
                    print('잘못된 입력입니다.')
                    continue
            elif main_category == '9':
                print('서브 카테고리를 선택해주세요.')
                print('1. 니치향수 2. 패션향수 3. 립메이크업 4. 베이스메이크업 5. 기타뷰티 6. 전체보기')
                sub_category = input('서브 카테고리를 선택해주세요: ')
                if sub_category == '1':
                    result.append(112)
                elif sub_category == '2':
                    result.append(113)
                elif sub_category == '3':
                    result.append(143)
                elif sub_category == '4':
                    result.append(144)
                elif sub_category == '5':
                    result.append(145)
                elif sub_category == '6':
                    result.append(46)
                else :
                    print('\n'*100)
                    print('잘못된 입력입니다.')
                    continue
            elif main_category == '10':
                print('서브 카테고리를 선택해주세요.')
                print('1. 스마트폰 2. 스마트워치 3. 케이스 4. 스피커 5. 마우스 6. 테블릿 7. 노트북 8. 헤드폰/이어폰 9. 키보드 10. 주변기기 11. 리퍼비시 12. 게임타이틀 13. 기타테크 14. 전체보기')
                sub_category = input('서브 카테고리를 선택해주세요: ')
                if sub_category == '1':
                    result.append(56)
                elif sub_category == '2':
                    result.append(31)
                elif sub_category == '3':
                    result.append(130)
                elif sub_category == '4':
                    result.append(134)
                elif sub_category == '5':
                    result.append(136)
                elif sub_category == '6':
                    result.append(51)
                elif sub_category == '7':
                    result.append(131)
                elif sub_category == '8':
                    result.append(133)
                elif sub_category == '9':
                    result.append(135)
                elif sub_category == '10':
                    result.append(33)
                elif sub_category == '11':
                    result.append(61)
                elif sub_category == '12':
                    result.append(138)
                elif sub_category == '13':
                    result.append(139)
                elif sub_category == '14':
                    result.append(11)
                else :
                    print('\n'*100)
                    print('잘못된 입력입니다.')
                    continue
            elif main_category == '11':
                print('서브 카테고리를 선택해주세요.')
                print('1. 테이블 2. 컵/보틀 3. 텐트 4. 기타캠핑 5. 전체보기')
                sub_category = input('서브 카테고리를 선택해주세요: ')
                if sub_category == '1':
                    result.append(140)
                elif sub_category == '2':
                    result.append(122)
                elif sub_category == '3':
                    result.append(118)
                elif sub_category == '4':
                    result.append(123)
                elif sub_category == '5':
                    result.append(43)
                else :
                    print('\n'*100)
                    print('잘못된 입력입니다.')
                    continue
            elif main_category == '12':
                print('서브 카테고리를 선택해주세요.')
                print('1. 식기 2. 의자 3. 쿠션 4. 러그 5. 기타가구/리빙 6. 전체보기')
                sub_category = input('서브 카테고리를 선택해주세요: ')
                if sub_category == '1':
                    result.append(121)
                elif sub_category == '2':
                    result.append(125)
                elif sub_category == '3':
                    result.append(126)
                elif sub_category == '4':
                    result.append(127)
                elif sub_category == '5':
                    result.append(129)
                elif sub_category == '6':
                    result.append(68)
                else :
                    print('\n'*100)
                    print('잘못된 입력입니다.')
                    continue
        elif user_input == 'n':
            return result
        else :
            print('\n'*100)
            print('잘못된 입력입니다.')
            continue
