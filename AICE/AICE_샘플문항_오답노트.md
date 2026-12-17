# AICE Associate 공식 샘플 문항 오답노트

## 🎯 0. 시험 전 꼭 기억할 3가지

1. 답은 지정된 답안 셀에만 쓰고 `답안N` 변수에 저장하기 (빈칸은 문자열, 숫자는 숫자로)
2. 오류 정정 문항은 함수명·속성명·`axis`·`fit`/`transform`을 먼저 의심하기
3. 조건에 "best_estimator"가 있으면 `gs.best_estimator_.predict()`로 조건 그대로 쓰기

---

## 🏁 1. 공식 샘플 문항 vs 교재 문제 — 실제 시험 형식

### 1-1. 문제 형식 차이

| 구분 | 교재(기출동형·Level) | 공식 샘플 (실제 시험 형식) |
|---|---|---|
| 배점 | 14문항, 배점 표시 없음 | 데이터 분석 20점 / 전처리 30점 / AI 모델링 50점 |
| 문항 유형 | 대부분 직접 코드 작성 | 직접 작성 + 빈칸 채우기(`< blank3-1 >`) + 오류 정정 |
| 답 제출 | 출력값으로 확인 | `답안3_1`, `답안7`, `답안9` 같은 '답안N' 변수에 저장 |
| 빈칸 답 | 없음 | 빈칸에 들어갈 코드를 문자열로 저장 (예: `답안3_1 = 'subplots'`) |
| 숫자 답 | 출력만 | 숫자로 저장 (예: `답안7 = 42262`, `답안9 = 237`) |
| 답안 셀 | 아무 셀이나 가능 | 지정된 답안 셀에만 작성, 문항 셀 삭제 금지 (다른 셀에 쓰면 채점 안 됨) |
| 오픈북 | - | 화면 왼쪽 위 '오픈북 허용 사이트' 버튼의 사이트만 가능 |
| 제출 | - | 중간중간 '임시저장', 마지막에 '최종제출' 클릭 |

### 1-2. 교재에 없던 내용 (공식 샘플에서 처음 나옴)

```python
# subplots로 그래프 2개 나란히
fig, axes = plt.subplots(nrows=1, ncols=2, figsize=(15, 6))
sns.countplot(data=data, x='col', ax=axes[0])
sns.histplot(data=data, x='col2', hue='Grade', ax=axes[1])
axes[0].set_title('제목1')

# 이상치 행 삭제 (index로 drop)
data_temp = data.drop(data[(조건1) | (조건2)].index, axis=0)
data_temp.reset_index(drop=True, inplace=True)

# 결측치 행 삭제
data_na = data_temp.dropna()

# 값 치환 (여러 값 → 하나로)
df.loc[df['col'].isin(['a', 'b']), ['col']] = 'new'

# GridSearchCV
from sklearn.model_selection import GridSearchCV
gs = GridSearchCV(estimator=model, param_grid={'max_depth': [3, 5]},
                  cv=3, scoring='accuracy', n_jobs=-1)
gs.fit(X_train, y_train)
gs.best_estimator_                      # 최적 모델 확인 (n_estimators 등)
gs.best_estimator_.predict(X_valid)     # 조건에 best_estimator라고 있으면 이렇게

# 타깃이 문자열(Pass/Fail)인 딥러닝
from sklearn.preprocessing import LabelEncoder
from tensorflow.keras.utils import to_categorical
le = LabelEncoder()
y_train = le.fit_transform(y_train)
y_valid = le.transform(y_valid)          # valid는 transform만
y_train = to_categorical(y_train)
y_valid = to_categorical(y_valid)
# → 출력층 Dense(2, activation='sigmoid')  (클래스 2개로 원-핫했으므로 노드 2개)
```

- 출력층 `sigmoid`는 샘플 조건에 그렇게 적혀 있었기 때문. 조건이 없으면 원-핫 2개짜리 출력은 보통 `Dense(2, activation='softmax')` + `categorical_crossentropy`

### 1-3. 오류 정정 문항에서 나온 '일부러 넣은 오류' 패턴

- 검증 데이터에 `fit_transform` → `transform`으로 수정 (9번)
- `drop(..., axis=0)`으로 컬럼 삭제 → `axis=1` (7번)
- `pd.one_hot_encoding` → `pd.get_dummies` (7번)
- `rf.importances` / `sort_index` → `best_estimator_.feature_importances_` / `sort_values` (11번)
- `from sklearn.metrics import accuracy`, `dt.pred()` → `accuracy_score`, `best_estimator_.predict()` (12번)

→ 대책: 오류 정정 문항은 함수명·속성명·`axis`·`fit`/`transform`을 먼저 의심하기

### 1-4. 공식 샘플 결과

- 분류 샘플(와인 품질 등급 예측): 14문항 모두 정답, 예상 93~100점
- 주의할 점: 12번 조건 "best_estimator를 사용하세요" → `gs.predict()`가 아니라 `gs.best_estimator_.predict()`로 조건 그대로 쓰기
  - `GridSearchCV`는 기본값(`refit=True`)으로 최적 모델을 다시 학습해 두므로 `gs.predict()`도 결과는 같음. 다만 채점 기준이 코드라면 조건 문구와 똑같이 쓰는 게 안전

---

## 📊 2. 회차별 기록

| 회차 | 주제 | 유형 | 오답 문항 | 예상 점수 |
|---|---|---|---|---|
| 공식 샘플(분류) | 와인 품질 등급 예측 | 이진 분류 | 없음 (12번 best_estimator_ 명시 권장) | 93~100점 |
