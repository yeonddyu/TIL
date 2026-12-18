# AICE Associate 실전모의고사 오답노트

## 🎯 0. 시험 전 꼭 기억할 3가지

1. `fillna()`는 반드시 다시 대입 (기출 1회 6번, 실전 1회 5번 — 2번째 실수)
2. 에러가 나면 그 문항보다 앞 단계 데이터부터 확인 → `df.isnull().sum()`
   - 실전 1회: 5번 결측치가 남아 8-2 `nan`, 9번 NaN 에러, 10·12·14번까지 막힘
3. 코드를 고치면 반드시 다시 실행해서 출력까지 확인 (실전 2회에서 고친 셀의 출력이 예전 값으로 남아 있었음)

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
```

---

## 📊 4. 회차별 기록

| 회차 | 주제 | 유형 | 오답 문항 | 예상 점수 |
|---|---|---|---|---|
| 실전 1회 | 중고차 가격 예측 | 회귀 | 1-1, 2, 4, 5-1, 8-2, 10, 11, 12, 14 | 처음 29~54점 → 수정 후 만점 수준 |
| 실전 2회 | 온라인 교육 플랫폼 회원 이탈 예측 | 이진 분류 | 8-1, 10-2, 11-2, 14-1 | 71~88점 → 수정 후 만점 수준 |
