# -*- coding: utf-8 -*-
from pathlib import Path

SECTIONS = [
    ("basics", "바이브 코딩 기본", "AI에게 일을 시킬 때 자주 쓰는 말부터 알아 두세요."),
    ("layout", "레이아웃", "화면을 위에서 아래, 왼쪽에서 오른쪽으로 나누는 뼈대예요."),
    ("nav", "메뉴 · 내비", "원하는 페이지로 이동하게 돕는 장치들이에요."),
    ("container", "컨테이너", "내용물을 담는 상자예요. 이름만 알아도 원하는 창을 시킬 수 있어요."),
    ("input", "입력", "누르거나 적어 넣는 요소예요. 신청, 검색, 설정에 쓰여요."),
    ("feedback", "피드백 · 상태", "지금 무슨 일이 일어나는지 사용자에게 보여 주는 표시예요."),
    ("style", "스타일", "여백, 모서리, 색처럼 인상을 결정하는 디테일이에요."),
]

# Each term: id, section, ko, en, desc, prompt, demo_html
TERMS = []

def t(id, section, ko, en, desc, prompt, demo):
    TERMS.append(dict(id=id, section=section, ko=ko, en=en, desc=desc, prompt=prompt, demo=demo))

# ----- 기본 -----
t("prompt","basics","프롬프트","Prompt",
  "AI에게 원하는 결과를 말로 설명하는 요청이에요. 구체적일수록 잘 만들어 줘요.",
  "비개발자도 이해할 수 있게, 단계별로 짧게 설명해 주고 예시 문장도 같이 적어 줘",
  """<div class="chat"><div class="bubble me">토스처럼 흰 배경에, 신청 버튼을 크게 만들어 줘</div><div class="bubble">알겠어요. 모바일 먼저 흰 화면과 큰 버튼을 넣을게요.</div></div>""")

t("frontend","basics","프론트엔드","Frontend",
  "사용자가 보고 누르는 화면 부분을 말해요. 버튼, 메뉴, 색깔이 여기 해당해요.",
  "프론트엔드는 모바일 먼저, 토스처럼 흰 배경에 큰 제목과 둥근 카드로 만들어 줘",
  """<div class="fe-be"><div class="box"><b>프론트엔드</b>화면 · 버튼</div><span class="arr">→</span><div class="box" style="opacity:.55"><b>사용자</b>보고 누름</div></div>""")

t("backend","basics","백엔드","Backend",
  "화면 뒤에서 데이터를 저장하고 계산하는 서버 쪽 일을 말해요.",
  "문의 내용을 저장하는 간단한 백엔드를 만들어 줘. 아직 서버가 없으면 로컬에 저장되게 해 줘",
  """<div class="fe-be"><div class="box"><b>화면</b>신청하기</div><span class="arr">→</span><div class="box"><b>백엔드</b>저장 · 계산</div></div>""")

t("deploy","basics","배포","Deploy",
  "완성된 사이트를 인터넷에 올려 다른 사람이 볼 수 있게 하는 일이에요.",
  "이 페이지를 GitHub Pages에 배포하고, 접속 주소를 알려 줘",
  """<div class="live-url"><div class="u"><i class="dot-g"></i> 라이브</div><div style="margin-top:6px;font-weight:800;letter-spacing:-.02em">mysite.github.io</div></div>""")

t("bug","basics","버그","Bug",
  "기대한 대로 동작하지 않는 오류예요. 어디서, 무엇이 안 되는지 구체적으로 알려 주세요.",
  "모바일에서 햄버거 메뉴를 열면 배경이 스크롤되는 버그를 고쳐 줘",
  """<div class="bug">오류: 메뉴를 열어도 닫히지 않아요</div>""")

t("refactor","basics","리팩터","Refactor",
  "겉모습은 그대로 두고, 코드를 더 읽기 쉽고 단단하게 정리하는 일이에요.",
  "기능은 그대로 두고, 중복된 스타일을 정리해서 리팩터해 줘",
  """<div class="refac"><pre>color:#3182F6
color:#3182F6
color:#3182F6</pre><span>→</span><pre class="ok">--blue:#3182F6
color:var(--blue)</pre></div>""")

t("component","basics","컴포넌트","Component",
  "버튼처럼 여러 곳에서 다시 쓰는 작은 조각이에요. 한 번 만들면 반복해서 쓸 수 있어요.",
  "버튼을 컴포넌트로 분리하고, 기본·강조·비활성 세 가지 스타일을 만들어 줘",
  """<div class="comps"><button class="a">강조</button><button class="b">기본</button><button class="c">비활성</button></div>""")

# ----- 레이아웃 -----
t("header","layout","헤더","Header",
  "모든 페이지 맨 위에 고정되어 로고와 메뉴가 들어가는 띠예요.",
  "상단에 로고와 메뉴가 있는 헤더를 고정해 줘. 스크롤해도 따라오게 해 줘",
  """<div class="mini-page"><div class="hd"><span>AI랩</span><span>☰</span></div><div class="ct"><div class="main"><i class="ghost lg"></i><i class="ghost sm"></i><i class="ghost" style="width:80%;margin-top:6px"></i></div></div></div>""")

t("footer","layout","푸터","Footer",
  "페이지 맨 아래에 있는 안내 영역이에요. 저작권이나 링크가 종종 들어가요.",
  "하단에 간단한 푸터를 넣고, 저작권 표기와 이용 안내 링크만 넣어 줘",
  """<div class="mini-page"><div class="ct"><div class="main"><i class="ghost lg"></i><i class="ghost sm"></i></div></div><div class="ft">© AI빌더스랩</div></div>""")

t("navbar","layout","내비게이션 바","Navigation bar",
  "다른 페이지로 이동할 수 있게 모아 둔 메뉴 막대예요.",
  "상단 내비게이션 바에 홈, 강의, 용어집, 문의 메뉴를 넣어 줘",
  """<div class="mini-page"><div class="hd"><span>AI랩</span></div><div class="nav"><span class="on">홈</span><span>강의</span><span>용어집</span><span>문의</span></div><div class="ct"><div class="main"><i class="ghost lg"></i><i class="ghost sm"></i></div></div></div>""")

t("sidebar","layout","사이드바","Sidebar",
  "화면 왼쪽이나 오른쪽에 붙어 있는 보조 메뉴 영역이에요.",
  "데스크탑에서는 왼쪽에 사이드바를 고정하고, 모바일에서는 숨겼다가 버튼으로 열리게 해 줘",
  """<div class="mini-page"><div class="hd"><span>AI랩</span></div><div class="ct"><div class="side"></div><div class="main"><i class="ghost lg"></i><i class="ghost sm"></i></div></div></div>""")

t("hero","layout","히어로 섹션","Hero section",
  "페이지를 열자마자 가장 먼저 보이는 큰 첫 화면이에요. 핵심 메시지와 버튼이 들어가요.",
  "첫 화면에 큰 제목과 한 줄 설명, 신청하기 버튼이 있는 히어로 섹션을 만들어 줘",
  """<div class="hero-mini"><b>오늘 바로<br>시작해 보세요</b><span>4주 과정, 주 1회</span><button class="mini-btn" type="button" tabindex="-1">신청하기</button></div>""")

t("grid","layout","그리드","Grid",
  "카드나 이미지를 가로세로 칸에 맞춰 반듯하게 배치하는 방식이에요.",
  "강의 카드를 데스크탑은 3열, 모바일은 1열 그리드로 배치해 줘",
  """<div class="grid-mini"><i></i><i></i><i></i><i></i></div>""")

t("alignment","layout","그리드 정렬","Grid alignment",
  "요소의 위치와 간격을 16px처럼 일정한 기준선에 맞추는 정렬 규칙이에요. 카드를 몇 열로 나누는 그리드와 함께 쓰면, 칸 안의 위치까지 반듯해져요.",
  "모든 요소를 16px 그리드 정렬 기준선에 맞춰 줘",
  """<div class="align-demo" data-widget="align">
  <div class="align-board">
    <i class="a"></i><i class="b"></i><i class="c"></i>
  </div>
  <button type="button" class="mini-btn" data-snap>16px에 맞추기</button>
</div>""")

t("responsive","layout","반응형","Responsive",
  "휴대폰, 태블릿, 컴퓨터 화면 너비에 따라 레이아웃이 저절로 맞춰지는 설계예요.",
  "390px 휴대폰과 1280px 데스크탑 모두에서 깨지지 않게 반응형으로 맞춰 줘",
  """<div class="resp" data-widget="responsive">
  <div class="resp-seg"><button type="button" class="on" data-size="phone">휴대폰</button><button type="button" data-size="desk">컴퓨터</button></div>
  <div class="resp-frame phone"><div class="in"><div class="a"></div><div class="b"><i class="ghost lg"></i><i class="ghost sm"></i><i class="ghost" style="width:80%"></i></div></div></div>
</div>""")

# ----- 메뉴 -----
t("hamburger","nav","햄버거 메뉴","Hamburger menu",
  "줄 세 개 아이콘을 누르면 숨겨 둔 메뉴가 펼쳐지는 버튼이에요. 휴대폰 화면에서 많이 써요.",
  "상단에 햄버거 메뉴를 넣고, 누르면 오른쪽에서 메뉴가 슬라이드되게 해 줘",
  """<div class="phone" data-widget="hamburger">
  <div class="pbar"><span class="mark"></span>
    <button class="hb" type="button" aria-label="메뉴 열기"><i></i><i></i><i></i></button>
  </div>
  <div class="pbody"><div class="ghost lg"></div><div class="ghost sm"></div><div class="ghost" style="width:80%;margin-top:8px"></div></div>
  <div class="scrim"></div>
  <div class="drawer"><div style="font-size:11px;color:var(--ink3);margin-bottom:4px">메뉴</div><a href="#hamburger">홈</a><a href="#hamburger">강의</a><a href="#hamburger">문의</a></div>
</div>""")

t("tabs","nav","탭","Tabs",
  "같은 자리에서 내용만 바꿔 보여주는 메뉴예요. 눌러도 페이지가 새로 열리지는 않아요.",
  "소개, 커리큘럼, 후기 탭을 만들고, 눌러도 페이지가 바뀌지 않고 내용만 바뀌게 해 줘",
  """<div class="tabs" data-widget="tabs">
  <div class="tabbar">
    <button type="button" class="on" data-tab="0">소개</button>
    <button type="button" data-tab="1">커리큘럼</button>
    <button type="button" data-tab="2">후기</button>
  </div>
  <div class="tabpanel">성인을 위한 AI 활용 수업이에요.</div>
</div>""")

t("breadcrumb","nav","브레드크럼","Breadcrumb",
  "지금 페이지가 어디쯤인지 홈 > 강의 > 용어집처럼 경로를 보여 주는 표시예요.",
  "페이지 상단에 홈 > 강의 > 바이브 코딩 같은 브레드크럼을 넣어 줘",
  """<div class="crumbs"><span>홈</span><span class="sep">›</span><span>강의</span><span class="sep">›</span><b>용어집</b></div>""")

t("dropdown","nav","드롭다운","Dropdown",
  "버튼을 누르면 아래로 목록이 펼쳐져 하나를 고를 수 있는 메뉴예요.",
  "헤더의 강의 메뉴를 누르면 하위 과정이 드롭다운으로 펼쳐지게 해 줘",
  """<div class="dd" data-widget="dropdown">
  <button type="button" class="dd-btn">강의 선택</button>
  <div class="dd-list">
    <button type="button">입문 4주</button>
    <button type="button">심화 4주</button>
    <button type="button">1:1 집중</button>
  </div>
</div>""")

t("pagination","nav","페이지네이션","Pagination",
  "긴 목록을 1, 2, 3쪽처럼 나눠서 넘겨 보게 하는 장치예요.",
  "목록은 한 페이지에 10개씩 보여 주고, 아래에 페이지네이션을 넣어 줘",
  """<div class="pager" data-widget="pager">
  <button type="button" class="on">1</button>
  <button type="button">2</button>
  <button type="button">3</button>
  <button type="button">›</button>
</div>""")

# ----- 컨테이너 -----
t("card","container","카드","Card",
  "제목, 설명, 이미지를 둥근 상자 안에 묶어 한 덩어리로 보여 주는 상자예요.",
  "각 강의를 둥근 카드로 만들고, 썸네일, 제목, 가격이 들어가게 해 줘",
  """<div class="mini-card"><div class="thumb"></div><h4>바이브 코딩 입문</h4><p>4주 · 주 1회</p></div>""")

t("modal","container","모달","Modal",
  "배경을 어둡게 덮고 가운데 떠서, 확인이나 입력을 먼저 받게 하는 창이에요.",
  "신청하기를 누르면 배경이 어두워지고, 가운데에 신청 모달이 뜨게 해 줘",
  """<div class="stage" data-widget="modal">
  <button type="button" class="mini-btn" data-open>신청하기</button>
  <div class="overlay">
    <div class="modal-box" role="dialog" aria-label="신청 확인">
      <h4>신청할까요?</h4>
      <p>심화반 4회 과정을 예약합니다.</p>
      <div class="cta-row">
        <button type="button" class="mini-btn ghost" data-close>닫기</button>
        <button type="button" class="mini-btn" data-close>확인</button>
      </div>
    </div>
  </div>
</div>""")

t("bottomsheet","container","바텀시트","Bottom sheet",
  "휴대폰 화면 아래에서 위로 올라오는 창이에요. 선택지나 간단한 확인에 잘 써요.",
  "모바일에서 필터를 누르면 아래에서 바텀시트가 올라오게 해 줘",
  """<div class="stage" data-widget="sheet">
  <button type="button" class="mini-btn" data-open>필터</button>
  <div class="sheet-scrim" data-close></div>
  <div class="sheet">
    <div class="handle"></div>
    <div style="font-weight:800;margin-bottom:8px">정렬</div>
    <div style="font-size:13px;font-weight:600;color:var(--ink2);display:flex;flex-direction:column;gap:6px">
      <span>최신순</span><span>인기순</span><span>가격낮은순</span>
    </div>
    <button type="button" class="mini-btn" data-close style="width:100%;margin-top:12px">적용</button>
  </div>
</div>""")

t("accordion","container","아코디언","Accordion",
  "제목을 누르면 내용이 펼쳐지고, 다시 누르면 접히는 목록이에요.",
  "자주 묻는 질문은 아코디언으로 만들고, 한 번에 하나만 펼쳐지게 해 줘",
  """<div class="acc" data-widget="accordion">
  <div class="acc-item open">
    <button type="button">수업은 몇 번인가요?</button>
    <div class="panel">주 1회, 4주 과정이에요.</div>
  </div>
  <div class="acc-item">
    <button type="button">준비물이 있나요?</button>
    <div class="panel">노트북만 있으면 돼요.</div>
  </div>
  <div class="acc-item">
    <button type="button">온라인도 되나요?</button>
    <div class="panel">대면과 온라인을 함께 진행해요.</div>
  </div>
</div>""")

t("carousel","container","캐러셀","Carousel",
  "여러 장의 이미지나 카드를 좌우로 밀어 넘기는 슬라이드예요.",
  "후기 카드를 좌우로 넘기는 캐러셀로 만들고, 아래에 점을 넣어 줘",
  """<div class="car" data-widget="carousel">
  <div class="car-view">
    <div class="car-slide on">“처음인데도 바로 만들었어요”</div>
    <div class="car-slide">“말로 시키니 홈페이지가 생겼어요”</div>
    <div class="car-slide">“용어만 알아도 결과물이 달라요”</div>
  </div>
  <div class="car-nav">
    <button type="button" data-prev aria-label="이전">‹</button>
    <div class="dots"><i class="on"></i><i></i><i></i></div>
    <button type="button" data-next aria-label="다음">›</button>
  </div>
</div>""")

# ----- 입력 -----
t("button","input","버튼 · CTA","Button / CTA",
  "누르라고 만든 가장 중요한 버튼이에요. CTA는 신청하기처럼 다음 행동을 유도하는 버튼이에요.",
  "메인 CTA는 토스 블루, 흰 글씨, 둥근 모서리로 만들고 하단에 고정해 줘",
  """<div class="cta-row"><button type="button" class="cta-main">신청하기</button><button type="button" class="cta-sub">둘러보기</button></div>""")

t("affordance","input","어포던스","Affordance",
  "버튼처럼 누를 수 있다는 것을 모양과 상태로 알려 주는 시각적 단서예요. 평평한 글자와 볼록한 버튼이 한눈에 구분되면 어디를 눌러야 할지 바로 알아요.",
  "누를 수 있는 요소에만 어포던스를 넣어 줘",
  """<div class="aff-demo" data-widget="affordance">
  <span class="aff-flat">안내 문구</span>
  <button type="button" class="aff-btn">눌러 보세요</button>
</div>""")

t("toggle","input","토글","Toggle",
  "켜고 끄는 스위치예요. 알림 켜기처럼 두 가지 상태만 있을 때 써요.",
  "알림 받기 항목에 토글 스위치를 넣고, 켜고 끈 상태가 분명하게 보이게 해 줘",
  """<div class="sw-wrap">알림 받기 <button type="button" class="switch on" data-widget="switch" aria-pressed="true" aria-label="알림 받기"></button></div>""")

t("checkbox","input","체크박스","Checkbox",
  "여러 개를 동시에 고를 수 있는 네모 선택 상자예요.",
  "관심 분야를 여러 개 고를 수 있게 체크박스로 만들어 줘",
  """<div class="check">
  <label class="opt"><input type="checkbox" checked> 쇼츠 제작</label>
  <label class="opt"><input type="checkbox" checked> 블로그 자동화</label>
  <label class="opt"><input type="checkbox"> 홈페이지</label>
</div>""")

t("radio","input","라디오","Radio",
  "여러 선택지 중 하나만 고를 수 있는 동그란 버튼이에요.",
  "수업 시간대는 오전, 저녁, 주말 중 하나만 고르는 라디오 버튼으로 해 줘",
  """<div class="radio">
  <label class="opt"><input type="radio" name="slot" checked> 평일 오전</label>
  <label class="opt"><input type="radio" name="slot"> 평일 저녁</label>
  <label class="opt"><input type="radio" name="slot"> 주말</label>
</div>""")

t("input","input","인풋","Input",
  "이름이나 이메일처럼 글자를 직접 입력하는 칸이에요.",
  "이름과 연락처 인풋은 크게, 라벨은 위에, 오류가 나면 빨간 안내가 보이게 해 줘",
  """<div class="field"><label for="demo-name">이름</label><input id="demo-name" type="text" value="김빌더" autocomplete="off"></div>""")

t("placeholder","input","플레이스홀더","Placeholder",
  "입력하기 전에 칸 안에 회색으로 힌트를 보여 주는 안내 문구예요.",
  "검색창 플레이스홀더에 '찾고 싶은 용어를 입력하세요'라고 넣어 줘",
  """<div class="field"><label for="demo-ph">검색</label><input id="demo-ph" type="text" placeholder="찾고 싶은 용어를 입력하세요" autocomplete="off"></div>""")

t("searchbar","input","검색창","Search bar",
  "단어를 입력해 목록이나 페이지 안에서 원하는 항목을 찾는 칸이에요.",
  "상단에 검색창을 넣고, 입력하는 대로 아래 카드가 걸러지게 해 줘",
  """<div class="search-demo">
  <svg width="16" height="16" viewBox="0 0 24 24" fill="none" aria-hidden="true"><circle cx="11" cy="11" r="7" stroke="#8B95A1" stroke-width="2"/><path d="M20 20l-3.5-3.5" stroke="#8B95A1" stroke-width="2" stroke-linecap="round"/></svg>
  <input type="search" placeholder="햄버거, 스켈레톤..." autocomplete="off" aria-label="데모 검색창">
</div>""")

# ----- 피드백 -----
t("skeleton","feedback","스켈레톤","Skeleton",
  "진짜 내용이 오기 전에, 회색 뼈대 모양으로 불러오는 중임을 보여 주는 화면이에요.",
  "데이터 불러오는 동안 카드 자리에 반짝이는 스켈레톤을 보여 줘",
  """<div class="sk"><div class="sk-row"><div class="sk-ava"></div><div class="sk-col"><div class="sk-line" style="width:70%;margin-top:0"></div><div class="sk-line" style="width:44%"></div></div></div><div class="sk-line"></div><div class="sk-line" style="width:82%"></div></div>""")

t("spinner","feedback","스피너 · 로딩","Spinner / Loading",
  "동그란 원이 돌아가며 아직 작업 중이라는 걸 알려 주는 표시예요.",
  "제출 버튼을 누르면 버튼 안에 스피너가 돌아가고, 끝날 때까지 다시 못 누르게 해 줘",
  """<div class="spin-row"><div class="spin" aria-hidden="true"></div>불러오는 중</div>""")

t("toast","feedback","토스트","Toast",
  "화면 위에 잠깐 떴다가 스스로 사라지는 짧은 알림이에요.",
  "복사 버튼을 누르면 '복사했어요' 토스트가 잠깐 뜨게 해 줘",
  """<div class="stage" data-widget="toast">
  <button type="button" class="mini-btn" data-open>복사하기</button>
  <div class="toast">복사했어요</div>
</div>""")

t("snackbar","feedback","스낵바","Snackbar",
  "화면 아래쪽에 잠깐 나타나며, 실행 취소처럼 버튼을 같이 둘 수 있는 알림이에요.",
  "삭제하면 아래 스낵바에 '삭제했어요'와 실행 취소 버튼이 3초간 보이게 해 줘",
  """<div class="stage" data-widget="snackbar">
  <button type="button" class="mini-btn" data-open>삭제</button>
  <div class="snack"><span>삭제했어요</span><button type="button" data-close>실행 취소</button></div>
</div>""")

t("tooltip","feedback","툴팁","Tooltip",
  "버튼이나 아이콘에 마우스를 올리거나 짧게 누르면 옆에 뜨는 짧은 설명이에요.",
  "물음표 아이콘에 마우스를 올리거나 누르면, '수강생만 볼 수 있어요' 툴팁이 뜨게 해 줘",
  """<div class="tip-wrap" data-widget="tooltip">수강 자료
  <button type="button" class="tip-btn" aria-label="도움말">?</button>
  <span class="tip">수강생만 볼 수 있어요</span>
</div>""")

t("badge","feedback","배지","Badge",
  "아이콘이나 메뉴 모서리에 붙는 작은 숫자나 점이에요. 새 알림 개수를 보여 줄 때 많이 써요.",
  "알림 아이콘 오른쪽 위에 안 읽은 개수가 빨간 배지로 보이게 해 줘",
  """<div class="bell-wrap" aria-label="알림 3개">
  <svg width="22" height="22" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M6 9a6 6 0 1 1 12 0c0 7 2 7 2 9H4c0-2 2-2 2-9Z" stroke="#191F28" stroke-width="1.8"/><path d="M10 20a2 2 0 0 0 4 0" stroke="#191F28" stroke-width="1.8" stroke-linecap="round"/></svg>
  <span class="badge-n">3</span>
</div>""")

t("empty","feedback","빈 상태","Empty state",
  "아직 데이터가 없을 때, 빈 화면 대신 안내 문구와 다음 행동을 보여 주는 화면이에요.",
  "검색 결과가 없으면 그림과 '아직 맞는 용어가 없어요' 문구, 초기화 버튼을 보여 줘",
  """<div class="empty-demo">
  <div class="ill"><svg width="22" height="22" viewBox="0 0 24 24" fill="none"><circle cx="11" cy="11" r="7" stroke="#3182F6" stroke-width="2"/><path d="M20 20l-3.5-3.5" stroke="#3182F6" stroke-width="2" stroke-linecap="round"/></svg></div>
  <strong>아직 맞는 용어가 없어요</strong>
  <span style="font-size:12px">다른 단어로 검색해 보세요</span>
</div>""")

t("hover","feedback","호버","Hover",
  "마우스 커서를 올렸을 때 색이나 그림자가 바뀌는 효과예요. 휴대폰에서는 누르는 순간으로 대신해요.",
  "카드에 마우스를 올리면 살짝 떠 오르고 그림자가 진해지게 해 줘. 모바일은 터치 강조만 해 줘",
  """<div class="hov" tabindex="0"><b>커서를 올려 보세요</b><span>그림자가 진해지고 떠 올라요</span></div>""")

# ----- 스타일 -----
t("spacing","style","패딩 · 마진","Padding / Margin",
  "패딩은 상자 안쪽 여백, 마진은 상자 바깥 여백이에요. 답답해 보이지 않게 숨 쉴 공간을 만들어요.",
  "카드 안 패딩은 24px, 카드 사이 마진은 16px로 여백을 여유 있게 해 줘",
  """<div><div class="box-out"><div class="box-in"><div class="box-core">내용</div></div></div>
  <div class="sp-legend"><span><i class="m"></i>마진</span><span><i class="p"></i>패딩</span></div></div>""")

t("spacescale","style","스페이싱 스케일","Spacing scale",
  "모든 여백과 간격을 8의 배수(8px, 16px, 24px 등)처럼 정해진 단위로 맞추는 규칙이에요. 들쭉날쭉한 숫자 대신 같은 자를 쓰면 화면이 정돈돼 보여요.",
  "모든 간격을 8의 배수 스페이싱 스케일로 맞춰 줘",
  """<div class="ss-demo" aria-hidden="true">
  <div><i style="width:8px"></i><span>8</span></div>
  <div><i style="width:16px"></i><span>16</span></div>
  <div><i style="width:24px"></i><span>24</span></div>
  <div><i style="width:32px"></i><span>32</span></div>
</div>""")

t("radius","style","라운드 · 보더 레디어스","Border radius",
  "모서리를 둥글게 깎는 정도예요. 보더 레디어스라고도 불러요. 값이 클수록 더 부드러운 인상이 나요.",
  "카드와 버튼 보더 레디어스를 12px로 통일해 줘",
  """<div class="round-row">
  <span style="border-radius:4px" title="4px"></span>
  <span style="border-radius:12px" title="12px"></span>
  <span style="border-radius:24px" title="24px"></span>
</div>""")

t("shadow","style","그림자","Shadow",
  "상자 뒤에 옅은 그림자를 넣어 떠 보이게 하는 효과예요.",
  "카드 그림자는 아주 옅게, 호버할 때만 조금 진해지게 해 줘",
  """<div class="sh-row">
  <span style="box-shadow:0 1px 2px rgba(0,27,55,.06)"></span>
  <span style="box-shadow:0 4px 14px rgba(0,27,55,.10)"></span>
  <span style="box-shadow:0 12px 28px rgba(0,27,55,.16)"></span>
</div>""")

t("darkmode","style","다크모드","Dark mode",
  "배경을 어둡게, 글자를 밝게 바꾸는 화면 테마예요. 밤에 눈이 덜 부시게 할 때 써요.",
  "오른쪽 위에 다크모드 토글을 넣고, 배경과 글자색이 같이 바뀌게 해 줘",
  """<div class="dark-stage" data-widget="dark">
  <div class="row">화면 테마 <button type="button" class="switch" aria-pressed="false" aria-label="다크모드"></button></div>
  <p>밝은 화면과 어두운 화면을 오갈 수 있어요.</p>
</div>""")

t("icon","style","아이콘","Icon",
  "글자 대신 의미를 전달하는 작은 그림이에요. 검색 돋보기, 하트, 집 모양이 대표적이에요.",
  "메뉴는 글자 옆에 간단한 아이콘을 넣고, 색은 본문과 맞춰 줘",
  """<div class="icon-row" aria-hidden="true">
  <div class="ic"><svg width="20" height="20" viewBox="0 0 24 24" fill="none"><path d="M4 10.5 12 4l8 6.5V20a1 1 0 0 1-1 1h-5v-6H10v6H5a1 1 0 0 1-1-1v-9.5Z" stroke="#191F28" stroke-width="1.8" stroke-linejoin="round"/></svg></div>
  <div class="ic"><svg width="20" height="20" viewBox="0 0 24 24" fill="none"><circle cx="11" cy="11" r="7" stroke="#191F28" stroke-width="1.8"/><path d="M20 20l-3.5-3.5" stroke="#191F28" stroke-width="1.8" stroke-linecap="round"/></svg></div>
  <div class="ic"><svg width="20" height="20" viewBox="0 0 24 24" fill="none"><path d="M12 20s-7-4.4-7-10a4.2 4.2 0 0 1 7-3 4.2 4.2 0 0 1 7 3c0 5.6-7 10-7 10Z" stroke="#191F28" stroke-width="1.8" stroke-linejoin="round"/></svg></div>
</div>""")

t("font","style","폰트","Font",
  "글자 모양과 굵기, 크기를 말해요. 제목은 굵고 크게, 본문은 읽기 쉽게 맞춰 주세요.",
  "글꼴은 Pretendard로 하고, 제목은 굵게 크게, 본문은 16px에 줄간격 여유 있게 해 줘",
  """<div class="font-demo"><div class="lg">제목은 굵고 크게</div><div class="md">본문은 조금 작고, 줄간격을 여유 있게 하면 읽기 좋아요.</div></div>""")

t("hierarchy","style","비주얼 하이어라키","Visual hierarchy",
  "크기, 굵기, 색으로 무엇을 먼저 볼지 시선 순서를 정하는 규칙이에요. 제목이 설명보다 먼저 눈에 들어오면 화면을 읽기 쉬워져요.",
  "제목만 키워서 비주얼 하이어라키를 나눠 줘",
  """<div class="vh-demo">
  <b>오늘 바로 신청하세요</b>
  <span>4주 과정, 주 1회 수업</span>
  <i>자세한 일정은 아래에서 확인해요</i>
</div>""")

t("contrast","style","명도 대비","Contrast ratio",
  "글자와 배경의 밝기 차이예요. 본문은 4.5:1 이상이어야 읽기 편해요. 차이가 작으면 글자가 흐려 보여요.",
  "본문 텍스트 명도 대비를 4.5:1 이상으로 올려 줘",
  """<div class="ct-demo" data-widget="contrast">
  <div class="ct-sample low">흐린 글자 2.1:1</div>
  <div class="ct-sample ok">또렷한 글자 7:1</div>
  <button type="button" class="mini-btn ghost" data-boost>대비 올려 보기</button>
</div>""")

t("typescale","style","타입 스케일","Type scale",
  "제목, 소제목, 본문처럼 글자 크기를 정해진 몇 단계로만 통일해서 쓰는 규칙이에요. 크기가 제각각이면 화면이 산만해 보여요.",
  "글자 크기를 다섯 단계 타입 스케일로만 써 줘",
  """<div class="ts-demo">
  <div class="s1">제목 32</div>
  <div class="s2">소제목 24</div>
  <div class="s3">본문 16</div>
  <div class="s4">보조 14</div>
  <div class="s5">캡션 12</div>
</div>""")

assert len(TERMS) == 51, len(TERMS)

SECTION_LABEL = {s[0]: s[1] for s in SECTIONS}
TAB_COPY = [
    "성인을 위한 AI 활용 수업이에요.",
    "주 1회 2시간, 4주 동안 실습해요.",
    "말로 시키니 홈페이지가 생겼어요.",
]

def esc(s):
    return (s.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;").replace('"',"&quot;"))

cards = []
for item in TERMS:
    keys = " ".join([item["ko"], item["en"], item["desc"], item["prompt"], SECTION_LABEL[item["section"]]]).lower()
    cards.append(f'''
<article class="term" id="{item["id"]}" data-section="{item["section"]}" data-keys="{esc(keys)}">
  <h3 class="term-k">{esc(item["ko"])}<span class="term-e">{esc(item["en"])}</span></h3>
  <p class="desc">{esc(item["desc"])}</p>
  <div class="demo">{item["demo"]}</div>
  <div class="prompt">
    <div class="lbl">이렇게 말해 보세요</div>
    <code>{esc(item["prompt"])}</code>
    <button type="button" class="copy" data-copy="{esc(item["prompt"])}">복사</button>
  </div>
</article>''')

# group by section
grouped = []
for sid, title, lead in SECTIONS:
    body = "\n".join(c for item, c in zip(TERMS, cards) if item["section"]==sid)
    grouped.append(f'''
<section class="sec" id="sec-{sid}" data-sec="{sid}">
  <div class="sec-head">
    <h2>{esc(title)}</h2>
    <p>{esc(lead)}</p>
  </div>
  <div class="grid">
    {body}
  </div>
</section>''')

chips = ['<button type="button" class="chip" data-filter="all" aria-pressed="true">전체</button>']
for sid, title, _ in SECTIONS:
    short = title.replace(" · ", "·")
    chips.append(f'<button type="button" class="chip" data-filter="{sid}" aria-pressed="false">{esc(short)}</button>')

html = f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>바이브 코딩 UI·UX 용어집</title>
<meta name="description" content="AI에게 사이트를 시켜 만들 때 쓰는 UI·UX 용어를, 그림과 예시 문장으로 정리한 용어집이에요.">
<meta name="theme-color" content="#3182F6">
<meta property="og:title" content="바이브 코딩 UI·UX 용어집">
<meta property="og:description" content="햄버거 메뉴, 스켈레톤처럼 자주 쓰는 말을 예시와 함께 배워요.">
<meta property="og:type" content="website">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='9' fill='%233182F6'/%3E%3Ctext x='16' y='22' font-size='16' font-weight='800' text-anchor='middle' fill='white' font-family='sans-serif'%3EV%3C/text%3E%3C/svg%3E">
<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="style.css">
</head>
<body>
<header class="hero">
  <div class="wrap">
    <p class="pill">AI빌더스랩 · 바이브 코딩</p>
    <h1>바이브 코딩<br><span class="blue">UI·UX 용어집</span></h1>
    <p class="sub">코드를 몰라도 돼요. 이름을 알고 말하면, AI가 원하는 화면을 더 잘 만들어 줘요. 그림을 눌러 보고, 아래 문장을 복사해 그대로 붙여 보세요.</p>
    <div class="meta">
      <span>용어 {len(TERMS)}개</span>
      <span>가장 많이 쓰는 말 위주</span>
      <span>예시 문장 복사</span>
    </div>
  </div>
</header>

<div class="tools">
  <div class="wrap">
    <div class="search" id="searchBox">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" aria-hidden="true"><circle cx="11" cy="11" r="7" stroke="currentColor" stroke-width="2"/><path d="M20 20l-3.5-3.5" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>
      <input id="q" type="search" placeholder="햄버거, 스켈레톤, 모달..." autocomplete="off" enterkeyhint="search" aria-label="용어 검색">
      <button type="button" class="clear" id="clearQ" aria-label="검색어 지우기">×</button>
    </div>
    <div class="chips" role="tablist" aria-label="분류">
      {''.join(chips)}
    </div>
  </div>
</div>

<main class="wrap">
  {''.join(grouped)}
  <div class="empty" id="emptyState">
    <div class="ill" style="font-size:28px">🔍</div>
    <strong>아직 맞는 용어가 없어요</strong>
    다른 단어로 검색해 보거나, 전체를 다시 살펴보세요.
    <div><button type="button" id="reset">검색 초기화</button></div>
  </div>
</main>

<footer>
  <div class="wrap">
    <div class="brand">AI빌더스랩</div>
    바이브 코딩할 때 쓰는 UI·UX 말을 모아 둔 학습용 페이지예요. 개인 정보는 담지 않았어요.
  </div>
</footer>

<script>
(function(){{
  const q = document.getElementById('q');
  const box = document.getElementById('searchBox');
  const empty = document.getElementById('emptyState');
  const terms = [...document.querySelectorAll('.term')];
  const sections = [...document.querySelectorAll('.sec')];
  const chips = [...document.querySelectorAll('.chip')];
  let filter = 'all';

  function apply(){{
    const text = (q.value || '').trim().toLowerCase();
    box.classList.toggle('has-q', text.length > 0);
    let shown = 0;
    terms.forEach(card => {{
      const okSec = filter === 'all' || card.dataset.section === filter;
      const okQ = !text || (card.dataset.keys || '').includes(text);
      const on = okSec && okQ;
      card.hidden = !on;
      if (on) shown++;
    }});
    sections.forEach(sec => {{
      const any = [...sec.querySelectorAll('.term')].some(t => !t.hidden);
      sec.hidden = !any;
    }});
    empty.classList.toggle('show', shown === 0);
  }}

  q.addEventListener('input', apply);
  document.getElementById('clearQ').addEventListener('click', () => {{ q.value=''; q.focus(); apply(); }});
  document.getElementById('reset').addEventListener('click', () => {{
    q.value=''; filter='all';
    chips.forEach(c => c.setAttribute('aria-pressed', c.dataset.filter === 'all' ? 'true' : 'false'));
    apply(); q.focus();
  }});

  chips.forEach(chip => {{
    chip.addEventListener('click', () => {{
      filter = chip.dataset.filter;
      chips.forEach(c => c.setAttribute('aria-pressed', c === chip ? 'true' : 'false'));
      apply();
      const first = document.querySelector('.sec:not([hidden])');
      if (first) first.scrollIntoView({{behavior:'smooth', block:'start'}});
    }});
  }});

  document.addEventListener('click', (e) => {{
    const btn = e.target.closest('.copy');
    if (!btn) return;
    const text = btn.getAttribute('data-copy') || '';
    const done = () => {{
      const prev = btn.textContent;
      btn.textContent = '복사됨';
      btn.classList.add('done');
      setTimeout(() => {{ btn.textContent = prev; btn.classList.remove('done'); }}, 1400);
    }};
    if (navigator.clipboard && navigator.clipboard.writeText) {{
      navigator.clipboard.writeText(text).then(done).catch(() => {{
        const ta = document.createElement('textarea');
        ta.value = text; document.body.appendChild(ta); ta.select();
        try {{ document.execCommand('copy'); }} catch (err) {{}}
        ta.remove(); done();
      }});
    }} else {{
      const ta = document.createElement('textarea');
      ta.value = text; document.body.appendChild(ta); ta.select();
      try {{ document.execCommand('copy'); }} catch (err) {{}}
      ta.remove(); done();
    }}
  }});

  const tabCopy = {TAB_COPY!r};

  document.addEventListener('click', (e) => {{
    const hbPhone = e.target.closest('[data-widget="hamburger"]');
    if (hbPhone && (e.target.closest('.hb') || e.target.closest('.scrim') || e.target.closest('.drawer a'))) {{
      if (e.target.closest('.drawer a')) e.preventDefault();
      const open = hbPhone.classList.toggle('open');
      const b = hbPhone.querySelector('.hb');
      if (b) b.setAttribute('aria-label', open ? '메뉴 닫기' : '메뉴 열기');
    }}

    const tabs = e.target.closest('[data-widget="tabs"]');
    if (tabs && e.target.closest('[data-tab]')) {{
      const i = e.target.closest('[data-tab]').dataset.tab;
      tabs.querySelectorAll('[data-tab]').forEach(b => b.classList.toggle('on', b.dataset.tab === i));
      tabs.querySelector('.tabpanel').textContent = tabCopy[Number(i)] || '';
    }}

    const dd = e.target.closest('[data-widget="dropdown"]');
    if (dd) {{
      if (e.target.closest('.dd-btn')) dd.classList.toggle('open');
      const item = e.target.closest('.dd-list button');
      if (item) {{
        dd.querySelector('.dd-btn').childNodes[0].textContent = item.textContent + ' ';
        dd.querySelectorAll('.dd-list button').forEach(b => b.classList.toggle('on', b === item));
        dd.classList.remove('open');
      }}
    }} else {{
      document.querySelectorAll('[data-widget="dropdown"].open').forEach(el => el.classList.remove('open'));
    }}

    const pager = e.target.closest('[data-widget="pager"]');
    if (pager && e.target.closest('button') && e.target.textContent !== '›') {{
      pager.querySelectorAll('button').forEach(b => b.classList.toggle('on', b === e.target));
    }}

    const modal = e.target.closest('[data-widget="modal"]');
    if (modal) {{
      const ov = modal.querySelector('.overlay');
      if (e.target.closest('[data-open]')) ov.classList.add('show');
      if (e.target.closest('[data-close]') || e.target === ov) ov.classList.remove('show');
    }}

    const sheet = e.target.closest('[data-widget="sheet"]');
    if (sheet) {{
      const sh = sheet.querySelector('.sheet');
      const scrim = sheet.querySelector('.sheet-scrim');
      const show = (on) => {{ sh.classList.toggle('show', on); scrim.classList.toggle('show', on); }};
      if (e.target.closest('[data-open]')) show(true);
      if (e.target.closest('[data-close]')) show(false);
    }}

    const acc = e.target.closest('[data-widget="accordion"]');
    if (acc && e.target.closest('.acc-item button')) {{
      const item = e.target.closest('.acc-item');
      const open = !item.classList.contains('open');
      acc.querySelectorAll('.acc-item').forEach(it => it.classList.remove('open'));
      if (open) item.classList.add('open');
    }}

    const car = e.target.closest('[data-widget="carousel"]');
    if (car && (e.target.closest('[data-prev]') || e.target.closest('[data-next]'))) {{
      const slides = [...car.querySelectorAll('.car-slide')];
      const dots = [...car.querySelectorAll('.dots i')];
      let i = slides.findIndex(s => s.classList.contains('on'));
      if (e.target.closest('[data-next]')) i = (i + 1) % slides.length;
      else i = (i - 1 + slides.length) % slides.length;
      slides.forEach((s, n) => s.classList.toggle('on', n === i));
      dots.forEach((d, n) => d.classList.toggle('on', n === i));
    }}

    const sw = e.target.closest('[data-widget="switch"]');
    if (sw) {{
      const on = sw.classList.toggle('on');
      sw.setAttribute('aria-pressed', on ? 'true' : 'false');
    }}

    const toast = e.target.closest('[data-widget="toast"]');
    if (toast && e.target.closest('[data-open]')) {{
      const el = toast.querySelector('.toast');
      el.classList.add('show');
      clearTimeout(toast._t);
      toast._t = setTimeout(() => el.classList.remove('show'), 1600);
    }}

    const snack = e.target.closest('[data-widget="snackbar"]');
    if (snack) {{
      const el = snack.querySelector('.snack');
      if (e.target.closest('[data-open]')) {{
        el.classList.add('show');
        clearTimeout(snack._t);
        snack._t = setTimeout(() => el.classList.remove('show'), 3000);
      }}
      if (e.target.closest('[data-close]')) {{
        el.classList.remove('show');
        clearTimeout(snack._t);
      }}
    }}

    const tip = e.target.closest('[data-widget="tooltip"]');
    if (tip && e.target.closest('.tip-btn')) {{
      tip.classList.toggle('show');
    }} else if (!tip) {{
      document.querySelectorAll('[data-widget="tooltip"].show').forEach(el => el.classList.remove('show'));
    }}

    const dark = e.target.closest('[data-widget="dark"]');
    if (dark && e.target.closest('.switch')) {{
      const btn = dark.querySelector('.switch');
      const on = btn.classList.toggle('on');
      btn.setAttribute('aria-pressed', on ? 'true' : 'false');
      dark.classList.toggle('dark', on);
    }}

    const resp = e.target.closest('[data-widget="responsive"]');
    if (resp && e.target.closest('[data-size]')) {{
      const size = e.target.closest('[data-size]').dataset.size;
      resp.querySelectorAll('[data-size]').forEach(b => b.classList.toggle('on', b.dataset.size === size));
      const frame = resp.querySelector('.resp-frame');
      frame.classList.toggle('phone', size === 'phone');
      frame.classList.toggle('desk', size === 'desk');
    }}

    const align = e.target.closest('[data-widget="align"]');
    if (align && e.target.closest('[data-snap]')) {{
      const on = align.classList.toggle('snapped');
      const btn = align.querySelector('[data-snap]');
      if (btn) btn.textContent = on ? '다시 흐트러뜨리기' : '16px에 맞추기';
    }}

    const contrast = e.target.closest('[data-widget="contrast"]');
    if (contrast && e.target.closest('[data-boost]')) {{
      const on = contrast.classList.toggle('boosted');
      const btn = contrast.querySelector('[data-boost]');
      if (btn) btn.textContent = on ? '원래 대비로' : '대비 올려 보기';
    }}

    const aff = e.target.closest('[data-widget="affordance"]');
    if (aff && e.target.closest('.aff-btn')) {{
      aff.classList.add('pressed');
      clearTimeout(aff._t);
      aff._t = setTimeout(() => aff.classList.remove('pressed'), 420);
    }}
  }});
}})();
</script>
</body>
</html>
'''

out = Path(__file__).resolve().parent / 'index.html'
out.write_text(html, encoding='utf-8')
print('terms', len(TERMS))
print('bytes', out.stat().st_size)
# sanity: no em dash in Korean-facing text
text = out.read_text(encoding='utf-8')
if '—' in text or '–' in text:
    # allow the accordion CSS content "–" ? I used "–" in CSS in style.css for accordion close, and maybe in build
    print('DASHES in html:', text.count('—'), 'em,', text.count('–'), 'en')
    # find context
    import re
    for m in re.finditer(r'.{{0,30}}[—–].{{0,30}}', text):
        print(' ', m.group())
