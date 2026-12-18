# AICE Associate 실전모의고사 오답노트

## 🎯 0. 시험 전 꼭 기억할 12가지

1. `fillna()`는 반드시 다시 대입 (기출 1회 6번, 실전 1회 5번 — 2번째 실수)
2. 에러가 나면 그 문항보다 앞 단계 데이터부터 확인 → `df.isnull().sum()`
   - 실전 1회: 5번 결측치가 남아 8-2 `nan`, 9번 NaN 에러, 10·12·14번까지 막힘
3. 코드를 고치면 반드시 다시 실행해서 출력까지 확인 (실전 2회에서 고친 셀의 출력이 예전 값으로 남아 있었음)
4. 빈칸 답안 셀은 원본 코드의 `<#번호>` 위치를 하나씩 대조해서 채우기 (번호가 코드 등장 순서와 다를 수 있음)
5. 한 줄 안에서 `df`와 `df_drop`처럼 다른 데이터프레임을 섞어 쓰지 않았는지 확인
6. `&`와 `|`를 같이 쓸 때는 `|` 묶음에 괄호 → `(A) & ((B) | (C))`, 또는 `isin` 사용
7. 변환 결과를 원본 변수에 덮어쓰지 않기 (`new_data = scaler.transform(new_data)` → 셀 재실행 시 스케일링이 반복됨)
8. "다중공선성 방지" / "Dummy Variable Trap" = `get_dummies(..., drop_first=True)`
9. 입력 shape 에러(expected N, received M)가 나면 앞의 인코딩·컬럼 삭제 단계를 의심
10. True/False는 따옴표 없이 (실전 3회 4-2, 실전 5회 13-2 — 2번 반복)
11. 오류 정정 문항은 한 줄씩 다 의심하기 (실전 6회 6-1: 오류 4개 중 하나도 못 고침)
12. IQR 정상 범위 필터는 `&` (`|`를 쓰면 아무것도 안 지워짐)

---

## ⚠️ 1. 조건을 놓친 실수

| 회차·문항 | 놓친 조건 | 고친 코드 |
|---|---|---|
| 실전 1회 2, 4-1 | "소수점 이하 버림, 정수 부분만" (`round` 씀) | `int(df['price'].mean())` → 1971 (`round`는 1972), 4-1은 48 (`round`는 49) |
| 실전 1회 8-2 | "반올림하여 0인지 확인" (반올림 빠짐) | `print(round(X_train_scaled.mean()))` |
| 실전 1회 11 | "모델의 전체 구조를 출력" (`print` 씀) | `dl_model.summary()` |
| 실전 1회 12 | ModelCheckpoint 설정 (`None`으로 둠) | `ModelCheckpoint('best_model.keras', monitor='val_loss', save_best_only=True)` |
| 실전 2회 8-1 | "소수점 첫째 자리에서 반올림하여 출력" (그냥 출력) | `print(round(X_valid_scaled.max()))` |
| 실전 2회 10-2 | "모델 이름(클래스명 그대로)" (`'XGBoost'` 씀) | `'XGBClassifier'` (`RandomForestClassifier`, `LogisticRegression`처럼 클래스명 그대로) |
| 실전 2회 11-2 | 코드 셀은 고쳤는데 답안 셀은 그대로 둠 | 코드를 고치면 빈칸 답안 셀(`<#11-2>`)도 같이 고치기 |
| 실전 3회 7-1 | "상향 경계값을 출력하세요" (출력 안 함) | `print(upper)` → 23097.0 |
| 실전 3회 13 | 빈칸 답안 셀 순서가 바뀜 (13-1 `'softmax'`, 13-2 `'EarlyStopping'`) | 13-1 = `'EarlyStopping'`, 13-2 = `'softmax'` |
| 실전 4회 14 | 예측 결과 소수점 둘째 자리까지 반올림 | `print(round(float(pred[0][0]), 2))` |
| 실전 4회 4-2 | "80분 초과 삭제" → 80은 남겨야 함 (`< 80` 씀) | `train_df = train_df[train_df['travel_time'] <= 80]` (이번 데이터에는 정확히 80인 행이 없어 결과는 4989로 같음) |
| 실전 5회 8-1 | "다중공선성 방지" (`drop_first=False` 씀) | `pd.get_dummies(drop_df, columns=['Position', 'Preferred_Foot'], drop_first=True)` → 컬럼 25 → 23 |
| 실전 5회 13-2 | `save_best_only` 빈칸에 문자열 `'True'` | `True` (불리언, 따옴표 없이) |
| 실전 6회 14 | 확률이 가장 높은 인덱스 → `inverse_transform`으로 활동명 변환 (`pred[0][0]`에서 멈춤) | `le.inverse_transform(np.argmax(pred, axis=1))` |
| 실전 6회 14 | 코드를 답안 셀(14-2)에 작성 | 코드는 14-1 셀, 답(활동명)은 14-2 셀 |

---

## 📐 2. 개념 실수

- 병합(merge) vs 붙이기(concat): "key 기준 병합(inner join)"은 `pd.merge(df1, df2, on='car_id', how='inner')`
  - `concat(axis=1)`은 key가 아니라 인덱스 기준으로 옆에 붙이기만 함 → `car_id` 컬럼이 2개 생김
- 버림 vs 반올림: 버림 = `int()`, 반올림 = `round()`
- 결측치 행 삭제: `df['col'].dropna()`는 컬럼 하나(Series)에서만 지워서 행이 안 지워짐 → `df.dropna(subset=['col'])`
- 파생변수는 같은 데이터프레임 컬럼으로: `df_na['car_age'] = 2025 - df_na['year']`
  - `df['year']`를 써도 pandas가 인덱스 라벨로 맞춰 넣어서 이번에는 값이 같음 (`prev_owners` 결측치가 0개라 삭제된 행도 없음)
  - 하지만 행 삭제 후 `reset_index()`를 했다면 행이 어긋남 → 대상 데이터프레임(`df_na`)의 컬럼으로 쓰는 습관
- 오류 정정 문항에서 X_train/X_test 바꿔치기 놓침 (10-1 `lr.predict(X_train_scaled)` → `X_test_scaled`)
- 이진 분류 출력층은 y 형태에 따라 다름 (실전 2회 11-2에서 `Dense(2)` 씀)

| y 형태 | 출력층 | loss |
|---|---|---|
| 0/1 한 열 (`to_categorical` 안 함) | `Dense(1, activation='sigmoid')` | `binary_crossentropy` |
| `to_categorical`로 2열 (공식 샘플 분류) | `Dense(2, activation='sigmoid' 또는 'softmax')` | `binary_crossentropy` / `categorical_crossentropy` |

  → 문제에 `to_categorical`이 없으면 `Dense(1, 'sigmoid')`

- Keras 모델에는 `predict_proba`가 없음 → `predict()`가 바로 확률 (실전 2회 14-1)

| | sklearn (LR, RF, XGB) | Keras 딥러닝 |
|---|---|---|
| 클래스 예측 | `model.predict(X)` → 0/1 | `np.where(model.predict(X) >= 0.5, 1, 0)` (`Dense(1)`일 때, `Dense(2)`면 `argmax(axis=1)`) |
| 확률 예측 | `model.predict_proba(X)[:, 1]` | `model.predict(X)` |

### 학습 곡선 해석 (실전 3회 14번에서 '정상 학습'으로 잘못 고름 → 정답은 과적합)

| 그래프 모양 | 진단 | 대응 |
|---|---|---|
| train·val loss 모두 감소, 간격 작음 | 정상 학습 | 유지 |
| train acc 계속 상승 + val acc 정체/하락, val loss 증가 | 과적합(Overfitting) | EarlyStopping, Dropout, 규제, 모델 단순화 |
| train·val 모두 성능 낮음 | 과소적합(Underfitting) | 모델 복잡도·epoch 늘리기 |

→ 판단 기준: 학습 후반의 val_loss가 다시 올라가는지 확인

### 다중분류 딥러닝 loss

- 타깃이 정수(LabelEncoder) → `loss='sparse_categorical_crossentropy'`
- 타깃이 원-핫(`to_categorical`) → `loss='categorical_crossentropy'`
- 출력층은 `Dense(클래스 수, activation='softmax')`

### 날짜 차이에서 일수 추출 (6번 풀이 중 질문)

- 문제: `(target_date - df['last_login_date']).astype('str').str.split()`
  - `'123 days'`를 나누기만 해서 `['123', 'days']` 리스트가 들어감
- 해결:

```python
# 방법 1 (권장): timedelta에서 일수만 바로 꺼내기
df['days'] = (target_date - df['last_login_date']).dt.days

# 방법 2: 문자열로 꺼낼 때는 첫 번째 값 선택 + 정수 변환까지
df['days'] = (target_date - df['last_login_date']).astype('str').str.split().str[0].astype(int)
```

| 단계 | 결과 예시 |
|---|---|
| `target_date - last_login_date` | `123 days` (timedelta) |
| `.astype('str')` | `'123 days'` |
| `.str.split()` | `['123', 'days']` ← 여기서 멈추면 안 됨 |
| `.str[0].astype(int)` | `123` |
| `.dt.days` | `123` (한 번에) |

- 뺄셈 전에 두 값 모두 날짜형인지 확인: `pd.to_datetime()`

### 이상치를 상한값으로 대체 (7번 풀이 중 질문)

- 문제: `df_drop['annual_income'] = df[df['annual_income'] > upper].replace(upper)`
  1. 계산은 `df_drop`, 필터는 `df`로 섞어 씀
  2. `df[조건]`은 모든 컬럼이 담긴 데이터프레임이라 한 컬럼에 대입 불가 (`ValueError`)
  3. `replace()`는 '바꿀 값 → 새 값' 쌍이 필요 → 값 하나만 주면 대체가 안 되고 `ValueError` (pandas 3 기준)
- 해결 (셋 중 하나):

```python
df_drop.loc[df_drop['annual_income'] > upper, 'annual_income'] = upper
df_drop['annual_income'] = df_drop['annual_income'].clip(upper=upper)
df_drop['annual_income'] = np.where(df_drop['annual_income'] > upper, upper, df_drop['annual_income'])
```

- 확인: `print(df_drop['annual_income'].max() == upper)` → `True`

| 문제 표현 | 코드 |
|---|---|
| 상한값으로 대체/치환 | `df.loc[df['col'] > upper, 'col'] = upper` |
| 이상치 행 삭제 | `df = df[df['col'] <= upper]` |

### 조건 연산자 우선순위 (실전 4회 2-1)

- 틀린 코드: `df[(A) & (B == 'Saturday') | (B == 'Sunday')]`
  - `&`가 `|`보다 먼저 계산돼 "(A이면서 토요일) 또는 (모든 일요일)"이 됨 → 26.61 (정답 26.51)
- 해결:

```python
df[(df['bus_route_id'] == 'route_B') & ((df['day_of_week'] == 'Saturday') | (df['day_of_week'] == 'Sunday'))]
df[(df['bus_route_id'] == 'route_B') & (df['day_of_week'].isin(['Saturday', 'Sunday']))]   # 권장
```

### 변환 결과를 원본 변수에 덮어쓰기 (실전 4회 14)

- 틀린 코드: `new_data = scaler.transform(new_data)` → 셀을 여러 번 실행하며 스케일링이 반복돼 예측값 4.65e+10
  - 한 번만 변환하면 31.78, 두 번 61.48, 세 번 208.64, 다섯 번 17589.59 (반복할수록 값이 폭발)
- 해결: 새 변수에 저장 → `new_scaled = scaler.transform(new_data)`
- 예측값이 비정상적으로 크거나 작으면 입력 데이터가 반복 변환되지 않았는지 의심하고, 데이터 생성 셀부터 다시 실행

### 사전 기반 매핑 (실전 4회 6-1)

- "사전(dict) 기반 매핑 함수" → `map` (`replace`도 결과는 같지만 빈칸 의도는 `map`)

```python
map_6 = {'Low': 0, 'Medium': 1, 'High': 2, 'Severe': 3}
df['traffic_congestion'] = df['traffic_congestion'].map(map_6)
```

### 인코딩 실수가 뒤 문항까지 이어짐 (실전 5회)

- `drop_first`를 빠뜨려 X 피처가 24개(정답 22개)가 됨
- 그 결과: 12-2 Total params 1473(정답 1409), 14번 `new_player`(22개)에서 shape 에러
- 에러 메시지: `expected axis -1 of input shape to have value 24, but received input with shape (1, 22)`
  - 모델 입력 피처 수와 새 데이터 피처 수가 다름 → 인코딩/컬럼 삭제 단계 확인
- 8번 하나를 고치니 9~14번이 모두 해결됨 → 뒤에서 에러가 나면 앞 단계부터 확인

### Total params 계산

- Dense 층 파라미터 = (입력 노드 수 × 출력 노드 수) + 출력 노드 수(bias)
- 예: 22 → 32 → 16 → 8 → 1
  - = (22×32+32) + (32×16+16) + (16×8+8) + (8×1+1)
  - = 736 + 528 + 136 + 9 = 1409

### IQR 이상치 제거 오류 정정 (실전 6회 6-1)

| 오류 | 틀린 코드 | 정답 |
|---|---|---|
| Q1 사분위수 위치 | `Q1 = quantile(0.75)` | `Q1 = quantile(0.25)` |
| Q3 사분위수 위치 | `Q3 = quantile(0.25)` | `Q3 = quantile(0.75)` |
| IQR 계산 | `Q1 - Q3` | `Q3 - Q1` |
| 정상 범위 조건 | `(x < 하한) \| (x > 상한)` (이상치를 고름) | `(x >= 하한) & (x <= 상한)` |

- 원본 코드 그대로 실행하면 447행만 남음 (정상 범위가 아니라 이상치 쪽을 고름)
- "하한 이상 또는 상한 이하"(`>=`, `<=`에 `|`)는 모든 값이 만족 → 8000행 그대로 (정답 7990)

```python
Q1 = df['col'].quantile(0.25)
Q3 = df['col'].quantile(0.75)
IQR = Q3 - Q1
df = df[(df['col'] >= Q1 - 1.5 * IQR) & (df['col'] <= Q3 + 1.5 * IQR)]
```

- 결과 검산: 이상치 제거 후 행 수가 그대로면 조건이 틀린 것

### 다중분류 딥러닝 예측 → 원래 클래스명 (실전 6회 14)

| 단계 | 함수 |
|---|---|
| 확률 예측 | `model.predict(new_data)` → 클래스 수만큼 확률 |
| 가장 큰 확률의 위치 | `np.argmax(pred, axis=1)` |
| 숫자 → 원래 이름 | `le.inverse_transform(idx)` |

- `pred[0][0]`은 "클래스 0의 확률"일 뿐 예측 결과가 아님

---

## ✍️ 3. 작성하지 못한 문항 → 외울 코드

| 회차·문항 | 내용 |
|---|---|
| 실전 1회 10-2 | RMSE가 가장 작은 모델 선택 (LinearRegression 148.46) |
| 실전 1회 14 | 저장된 최적 모델(`load_model`)로 새 데이터 예측 |

```python
# 두 파일 병합
df = pd.merge(df1, df2, on='car_id', how='inner')

# 결측치: 중앙값 / 0 / 행 삭제
df_temp['engine_size'] = df_temp['engine_size'].fillna(df_temp['engine_size'].median())
df_temp[['repair_cost', 'option_count']] = df_temp[['repair_cost', 'option_count']].fillna(0)
df_na = df_temp.dropna(subset=['prev_owners'])

# 모델 구조 출력
dl_model.summary()

# 최적 모델 저장 + 조기 종료
early_stopping = EarlyStopping(monitor='val_loss', patience=5)
model_checkpoint = ModelCheckpoint('best_model.keras', monitor='val_loss', save_best_only=True)
history = dl_model.fit(X_train_scaled, y_train, epochs=50, batch_size=32,
                       validation_data=(X_test_scaled, y_test),
                       callbacks=[early_stopping, model_checkpoint])

# 저장된 모델 불러와 새 데이터 예측
loaded_model = load_model('best_model.keras')
pred = loaded_model.predict(sample_data)
print(round(float(pred[0][0]), 2))

# 여러 파일 세로로 합치기 (merge와 구분)
df = pd.concat([q1, q2, q3, q4], axis=0, ignore_index=True)

# 교차표와 비율
cross = pd.crosstab(df['membership'], df['churn'])
rate = cross.loc['vip', 1] / cross.loc['vip'].sum() * 100

# 저장된 Keras 모델로 이진 분류 예측
best_model = load_model('best_churn_model.keras')
proba = best_model.predict(sample_data)
pred = np.where(proba >= 0.5, 1, 0)
print(pred[0][0])

# CSV + JSON 병합
df_profile = pd.read_csv('traveler_profiles.csv')
df_history = pd.read_json('traveler_booking_history.json')
df = pd.merge(df_profile, df_history, on='traveler_id')

# 문자열 치환 후 정수 변환
mode_val = df['col'].mode()[0]
df['col'] = df['col'].replace('모름', mode_val).astype('int')

# 다중분류 F1, 종합 리포트
f1_score(y_valid, y_pred, average='macro')
print(classification_report(y_valid, y_pred))

# 날짜에서 월 추출
df['month'] = pd.to_datetime(df['date']).dt.month

# 원-핫 인코딩 정수형으로
pd.get_dummies(df, columns=['weather', 'day_of_week'], drop_first=True, dtype=int)

# RMSE 한 번에 (sklearn 최신 버전)
from sklearn.metrics import root_mean_squared_error
rmse = root_mean_squared_error(y_val, pred)

# test 데이터 컬럼 순서를 train과 맞추기
X_test = X_test[X_train.columns]

# 저장된 모델로 테스트 평가
loaded_model = load_model('best_dl_model.keras')
final_mse = loaded_model.evaluate(X_test_scaled, y_test)

# 통화 기호·쉼표 제거 후 숫자 변환
df['Weekly_Wage'] = df['Weekly_Wage'].str.replace('€', '').str.replace(',', '').astype(float)

# BMI 파생변수 (cm → m)
df['BMI'] = df['Weight'] / ((df['Height'] / 100) ** 2)

# 상관계수 heatmap (수치형만)
df_4 = df.corr(numeric_only=True)
plt.figure(figsize=(12, 10))
sns.heatmap(df_4, annot=True, fmt='.2f', cmap='coolwarm')

# 저장된 모델로 이진 분류 예측
loaded_model = load_model('best_model.keras')
pred = loaded_model.predict(new_player)
ans = np.where(pred >= 0.5, 1, 0)

# 여러 컬럼 결측치 한 번에 중앙값 보간
for col in nan_cols:
    df[col] = df[col].fillna(df[col].median())

# 다중분류 F1 (불균형 반영)
f1_score(y_test, pred, average='weighted')

# 다중분류 딥러닝 예측 → 활동명
pred = best_model.predict(new_data)
pred_label = le.inverse_transform(np.argmax(pred, axis=1))
print(pred_label[0])
```

---

## ✨ 4. 정답이지만 다듬으면 좋은 것

- True/False 답은 문자열 `'True'`가 아니라 불리언 `True`로
- `value_counts()`로 확인하라는 문항은 개수(`.count()`)만이 아니라 클래스별 분포 전체를 출력

---

## 📊 5. 회차별 기록

| 회차 | 주제 | 유형 | 오답 문항 | 예상 점수 |
|---|---|---|---|---|
| 실전 1회 | 중고차 가격 예측 | 회귀 | 1-1, 2, 4, 5-1, 8-2, 10, 11, 12, 14 | 처음 29~54점 → 수정 후 만점 수준 |
| 실전 2회 | 온라인 교육 플랫폼 회원 이탈 예측 | 이진 분류 | 8-1, 10-2, 11-2, 14-1 | 71~88점 → 수정 후 만점 수준 |
| 실전 3회 | 여행 상품 추천 모델 | 다중 분류 | 7-1(출력), 13(빈칸 순서), 14(과적합 해석) | 86~91점 |
| 실전 4회 | 제주 버스 운행 시간 예측 | 회귀 | 2-1(괄호), 6-1(map), 14(반복 스케일링·반올림) | 79~89점 |
| 실전 5회 | 축구 유망주 예측 | 이진 분류 | 8-1(drop_first), 12-2(params), 13-2('True'), 14(shape 에러) | 79~84점 → 수정 후 만점 수준 |
| 실전 6회 | 생체 신호 기반 행동 예측 | 다중 분류 | 6-1(IQR 오류 정정), 14(argmax·inverse_transform) | 86~88점 |
