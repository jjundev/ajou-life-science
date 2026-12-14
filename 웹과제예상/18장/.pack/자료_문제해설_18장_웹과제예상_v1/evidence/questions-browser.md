# 18장 v1 두 문제판의 브라우저 확인

표준 browser_check.py의 첫 실행에서는 시험형 375px에서 제출 후 해설이 열린 상태로 그 뒤의 정리노트 링크를 누르려고 해 light와 dark 두 경우에 시간 초과가 발생했다. questions-browser-initial.json에 최초 결과를 보존했다.

공용 스크립트와 문제판은 수정하지 않았다. 검사기 사본에서 roundtrip_exam의 정리노트 링크 클릭 직전에 다음 동작을 추가하여 8개 조합 전체를 재실행했다. 가려진 링크를 강제로 누르지 않고 화면의 닫기 버튼을 눌렀다.

```python
if page.locator("#panel-right.is-open").count():
    page.locator("#panel-right [data-panel-close]").click()
    page.locator("#panel-right").wait_for(state="hidden")
```

questions-browser.json에서 8회 모두 통과했다. 1280×900과 375×812의 밝은·어두운 화면에서 두 판의 첫 문항과 두 해역 막대 그림을 확인했다. 막대의 값과 단위, 라벨이 구별되며 모바일의 긴 선택지는 줄이 바뀐다. 정리노트에서 같은 탭으로 돌아올 때 응답 수를 유지하고 새로고침하면 초기화한다.
