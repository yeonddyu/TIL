# AICE Associate Level 모의고사 오답노트

## 🎯 0. 시험 전 꼭 기억할 3가지

1. 답을 다 쓰면 문제의 조건 목록을 한 줄씩 확인하기 (출력 항목, 활성화 함수, 그래프 보조선까지)
2. RMSE는 `np.sqrt(mean_squared_error(...))`
3. Loss·MSE·MAE의 최저값은 `min`, Accuracy의 최고값은 `max`

---

## ⚠️ 1. 조건을 놓친 실수

| 회차·문항 | 놓친 조건 | 고친 코드 |
|---|---|---|
| Level 1회 2 | 앞 5개 행 출력 | `display(semi_df.head())` |
| Level 1회 4-2 | 평균과 중앙값 둘 다 (중앙값만 씀) | `groupby('shift')['yield_pct'].agg(['mean', 'median'])` |
| Level 1회 12 | `activation='selu'` (`relu` 씀) | `Dense(64, activation='selu', ...)` 등 은닉층 모두 `selu` |
| Level 1회 14-1 | y=0 빨간 점선 | `plt.axhline(0, color='red', linestyle='--')` |
| Level 3회 13-2 | 기본 threshold 0.5와 Recall 차이 해석 | 0.5일 때 Recall 0.0278 → 0.3일 때 0.4167로 증가, 지연 항공편을 더 많이 찾지만 Precision은 낮아질 수 있음 |

**대책: 답을 쓴 뒤 조건 목록을 한 줄씩 지워가며 확인**

- 4-2는 조건 목록이 없고 문제 문장에만 "평균과 중앙값"이 있음 → 문제 문장도 조건으로 읽기
- 3-2, 4-3에서 `agg(['mean', 'median'])`을 썼으므로, 같은 유형의 4-2도 같은 코드
- 12번 조건 목록의 `selu`는 은닉층 3개 모두에 해당 (출력층만 `linear`)
- '해석하세요' 누락 3회째 (기출 2회 10-2, 기출 4회 4-2, Level 3회 13-2) → 조건 목록 마지막 줄까지 확인

---

## 📐 2. 개념 실수

- RMSE: `mean_squared_error`는 MSE까지만 계산 → `np.sqrt(mean_squared_error(y_valid, pred))`
  - Level 1회 10: DT RMSE를 5.5097(= MSE)로 냄 → 정답 2.3473
  - 검산: RMSE는 MAE(1.86)와 비슷한 크기. MAE의 3배쯤이면 루트를 안 씌운 것
- 최저/최고: Loss·MSE·MAE는 `min`, Accuracy는 `max` (Level 1회 13-2에서 MSE에 `max` 씀)
  - `max`를 쓰면 최악의 epoch가 나옴 → 최저 검증 MSE 7896.4111, epoch 1
  - 검산: best epoch가 1이면 `min`/`max`를 바꿔 쓴 건지 의심
- 평균 절대 잔차: `abs(residuals.mean())`가 아니라 `np.abs(residuals).mean()` (= MAE와 같은 값, MAE로 검산 가능)
  - `abs(residuals.mean())`는 평균을 먼저 구해서 +/- 잔차가 상쇄됨 → 잔차 평균과 같은 0.019가 나옴
  - `np.abs(residuals).mean()`는 절댓값을 먼저 씌움 → 1.7133 (= RF MAE)
- 비율·율(재입원율, 연체율)은 0/1 타깃의 평균 → `agg(['mean', 'count'])` (Level 2회 5-2에서 `std` 씀)
  - `std`를 쓰면 0.459, 0.495가 나옴 → 정답 재입원율은 0.300(65세 미만), 0.572(65세 이상)
- `predict_proba()`는 `[[클래스0 확률, 클래스1 확률]]` 형태 → 항상 `[:, 1]`로 클래스 1만 선택 (Level 2회 14에서 빠뜨려 `round` 에러)
  - `[:, 1]`이 없으면 `new_proba[0]`이 확률 2개짜리 배열이라 `round()`에서 `TypeError` → 정답 0.7824
- 성능 확인용 확률·예측은 검증 데이터(`X_valid_scaled`)로 구하기 (Level 2회 12-1에서 `X_train_scaled` 씀)
  - 학습 데이터로 구하면 `y_valid`와 개수가 달라 12-2 지표 계산이 안 되고, 맞더라도 성능이 부풀려짐
- ROC-AUC는 확률로 계산 → `roc_auc_score(y_valid, model.predict_proba(X_valid_scaled)[:, 1])`
  (Level 3회 11번에서 `predict()`의 0/1 결과를 넣어 값이 달라짐. Accuracy·Precision·Recall·F1은 `predict()` 결과, ROC-AUC만 확률)
  - 0/1을 넣은 값 → 확률을 넣은 정답: RF 0.5139 → 0.6935, DT 0.6384 → 0.6523, LR 0.6801 → 0.7115

---

## ✍️ 3. 작성하지 못한 문항 → 외울 코드

| 회차·문항 | 내용 |
|---|---|
| Level 2회 12-2, 12-3 | threshold 0.4로 예측 후 성능 확인, Recall 변화 해석 |

```python
# 잔차 분석
residuals = y_valid - y_pred_rf
plt.scatter(y_pred_rf, residuals, alpha=0.4)
plt.axhline(0, color='red', linestyle='--')
print('잔차 평균:', round(residuals.mean(), 4))
print('평균 절대 잔차:', round(np.abs(residuals).mean(), 4))

# RMSE
rmse = np.sqrt(mean_squared_error(y_valid, pred))
```

```python
# threshold 조정 (Level 2회 12번, 처음 나온 유형)
rf_proba = model_rf.predict_proba(X_valid_scaled)[:, 1]
y_pred_04 = (rf_proba >= 0.4).astype(int)
recall_04 = recall_score(y_valid, y_pred_04)
# 해석: threshold를 낮추면 1로 예측하는 경우가 늘어 Recall↑, Precision↓

# 새 데이터 예측 (전처리 흐름)
new['high_risk_age'] = np.where(new['age'] >= 65, 1, 0)
new_enc = pd.get_dummies(new, columns=[...], drop_first=True)
new_enc = new_enc.reindex(columns=X.columns, fill_value=0)
new_scaled = ss.transform(new_enc)
pred = model_rf.predict(new_scaled)
proba = model_rf.predict_proba(new_scaled)[:, 1]
```

- Level 2회 12-3 답: threshold 0.5에서 Recall 0.4894 → 0.4에서 0.6596으로 증가. 재입원 환자를 더 많이 찾아냄

```python
# 여러 모델 성능 비교 (ROC-AUC 포함)
for name, model in models.items():
    pred = model.predict(X_valid_scaled)
    proba = model.predict_proba(X_valid_scaled)[:, 1]
    acc = accuracy_score(y_valid, pred)
    precision = precision_score(y_valid, pred, zero_division=0)
    recall = recall_score(y_valid, pred)
    f1 = f1_score(y_valid, pred)
    auc = roc_auc_score(y_valid, proba)
```

---

## ✨ 4. 정답이지만 다듬으면 좋은 것

- 파생변수 조건: `|` 여러 번 대신 `isin(['금', '토', '일'])`, 범위는 `between(12, 17)` (양 끝 포함)
- 예측 결과는 `pred` 변수에 한 번 저장해서 재사용

---

## 📊 5. 회차별 기록

| 회차 | 주제 | 유형 | 오답 문항 | 예상 점수 |
|---|---|---|---|---|
| Level 1회 | 반도체 공정 수율 예측 | 회귀 | 2, 4-2, 10, 12, 13-2, 14-1, 14-2 | 57~81점 |
| Level 2회 | 환자 재입원 예측 | 이진 분류 | 5-2, 12-1, 12-2, 12-3, 14 | 79~87점 |
| Level 3회 | 항공편 출발 지연 예측 | 이진 분류 | 11 (ROC-AUC), 13-2 (해석) | 86~97점 |
