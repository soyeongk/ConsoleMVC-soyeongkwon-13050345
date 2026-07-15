# ConsoleMVC PoC

S-Semi 반도체 시료 생산주문관리 시스템(SampleOrderSystem) 본 프로젝트 구현에 앞서,
Model / View / Controller 계층이 명확히 분리되는지 검증하기 위한 콘솔 기반 PoC이다.

데이터는 메모리에만 존재하며, JSON 파일 저장 등 영속성은 이 PoC의 범위가 아니다
(별도 PoC에서 다룬다).

## 실행 방법

```
python main.py
```

Python 3 표준 라이브러리만 사용하며 별도 설치가 필요한 패키지는 없다.

## 계층별 책임

- **Model** (`app/models`): `Sample`, `Order` 데이터 구조와 메모리 저장소(`SampleRepository`,
  `OrderRepository`)를 정의한다. 조회/추가/재고 차감 등 순수 데이터 로직만 가지며 입출력을
  다루지 않는다.
- **View** (`app/views`): 콘솔 입력을 받고 결과를 출력하는 역할만 담당한다. 비즈니스 로직이나
  데이터 검증은 포함하지 않는다.
- **Controller** (`app/controllers`): View로부터 입력을 받아 Model을 조작하고, 그 결과를 다시
  View로 전달하는 흐름을 담당한다. `MainController`가 메인 메뉴 루프를 돌며 `SampleController`와
  `OrderController`로 라우팅한다.

## 메인 메뉴

1. 시료 등록
2. 시료 조회 (전체 목록 / 이름 검색)
3. 시료 주문(예약)
4. 종료
