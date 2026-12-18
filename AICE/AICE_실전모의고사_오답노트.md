# AICE Associate 실전모의고사 오답노트

## 🎯 0. 시험 전 꼭 기억할 2가지

1. `fillna()`는 반드시 다시 대입 (기출 1회 6번, 실전 1회 5번 — 2번째 실수)
2. 에러가 나면 그 문항보다 앞 단계 데이터부터 확인 → `df.isnull().sum()`
   - 실전 1회: 5번 결측치가 남아 8-2 `nan`, 9번 NaN 에러, 10·12·14번까지 막힘

---

## ⚠️ 1. 조건을 놓친 실수

| 회차·문항 | 놓친 조건 | 고친 코드 |
|---|---|---|
| 실전 1회 2, 4-1 | "소수점 이하 버림, 정수 부분만" (`round` 씀) | `int(df['price'].mean())` → 1971 (`round`는 1972), 4-1은 48 (`round`는 49) |
| 실전 1회 8-2 | "반올림하여 0인지 확인" (반올림 빠짐) | `print(round(X_train_scaled.mean()))` |
| 실전 1회 11 | "모델의 전체 구조를 출력" (`print` 씀) | `dl_model.summary()` |
| 실전 1회 12 | ModelCheckpoint 설정 (`None`으로 둠) | `ModelCheckpoint('best_model.keras', monitor='val_loss', save_best_only=True)` |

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
```

---

## 📊 4. 회차별 기록

| 회차 | 주제 | 유형 | 오답 문항 | 예상 점수 |
|---|---|---|---|---|
| 실전 1회 | 중고차 가격 예측 | 회귀 | 1-1, 2, 4, 5-1, 8-2, 10, 11, 12, 14 | 처음 29~54점 → 수정 후 만점 수준 |
