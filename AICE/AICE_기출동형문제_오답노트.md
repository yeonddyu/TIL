# AICE Associate 오답노트

## 🎯 0. 시험 전 꼭 기억할 5가지

1. 답을 다 쓰면 문제의 조건 목록을 한 줄씩 확인하기
2. 특성 중요도, best_epoch, evaluate() 코드는 외워두기
3. 빈 문항을 남기지 말고 부분이라도 작성하기
4. 조건이 말로만 나와도 어떤 인자인지 떠올리기 (예: "클래스 비율 유지" = `stratify=y`)
5. 해석 문항은 문제 맨 위 목적 문장에 답하기

---

## ⚠️ 1. 조건을 놓친 실수

| 회차·문항 | 놓친 조건 | 고친 코드 |
|---|---|---|
| 1회 4-1 | `sns.barplot()` 사용 조건인데 `sns.catplot(kind='bar')` 씀 | `sns.barplot(data=df, x='species', y='body_mass_g')` |
| 2회 1 | 경고 메시지 숨기기 | `import warnings; warnings.filterwarnings('ignore')` |
| 2회 6-1 | 소수점 둘째 자리 표시 | `sns.heatmap(corr, annot=True, fmt='.2f')` |
| 2회 10-2 | 모델명만 쓰고 "한계 설명" 안 함 | 모델명 + 한계 (아래 참고) |
| 2회 12-1 | 혼동 행렬 행·열 이름 지정 안 함 | `pd.DataFrame(cm, index=[...], columns=[...])` |
| 2회 13-1 | 시드 고정 안 함 | `tf.random.set_seed(42)` (모델 정의보다 먼저) |
| 3회 12-2 | `palette='viridis'` 조건 (`plt.barh`를 씀) | `sns.barplot(data=fi_top5, x='importance', y='feature', palette='viridis')` |
| 4회 7-2 | "클래스 비율을 유지" (코드 없이 말로만 나옴) | `train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)` |
| 4회 7-3 | 개수가 아닌 비율, 소수점 셋째 자리 | `y_valid.value_counts(normalize=True).round(3)` |

**대책: 답을 쓴 뒤 조건 목록을 한 줄씩 지워가며 확인**

- 조건이 코드 없이 말로만 나와도 어떤 인자인지 떠올리기
  - 클래스 비율 유지 → `stratify=y`
  - 비율 / 합이 1 → `normalize=True`
  - 색상 팔레트 → seaborn 함수 + `palette=`
- 4회 7-2를 놓치면 뒤 문항의 결과값이 모두 달라짐 (스케일링, 모델 성능, 혼동 행렬, 특성 중요도)

```python
# 2회 1: 경고 숨기기
import warnings
warnings.filterwarnings('ignore')

# 2회 6-1: 소수점 둘째 자리
sns.heatmap(corr, annot=True, fmt='.2f')

# 2회 12-1: 혼동 행렬 (행 = 실제, 열 = 예측)
from sklearn.metrics import confusion_matrix
cm = confusion_matrix(y_valid, y_pred_rf)
cm_df = pd.DataFrame(cm,
                     index=['실제 정상(0)', '실제 당뇨(1)'],
                     columns=['예측 정상(0)', '예측 당뇨(1)'])

# 2회 13-1: 시드 고정 (모델 정의보다 먼저)
import tensorflow as tf
tf.random.set_seed(42)
```

- `fmt` 없이 `annot=True`만 쓰면 기본값 `'.2g'`(유효숫자 2개) → `0.017`, `1`처럼 자릿수가 들쭉날쭉함. `'.2f'`면 `0.02`, `1.00`
- `confusion_matrix(실제, 예측)` → 행이 실제, 열이 예측. 의료 진단은 FN(당뇨인데 정상으로 예측) 칸이 중요함
- 시험 답은 `tf.random.set_seed(42)`. 다만 Keras 3에서는 이것만으로 결과가 똑같이 재현되지 않음 (두 번 돌리면 손실 0.728, 0.807). 완전히 재현하려면 `tf.keras.utils.set_random_seed(42)` (두 번 모두 0.734)

### 2회 10-2: Accuracy만으로 평가할 때의 한계

- 클래스 불균형: 다수 클래스만 맞혀도 높게 나옴. 이 데이터는 정상 59% → 전부 "정상"이라고 찍어도 정확도 0.59
- FP/FN 구분 못 함: 당뇨 환자를 놓치는 FN이 더 위험함 → Recall·F1도 확인
- RF는 Accuracy 0.695지만 Recall 0.5366 → 실제 당뇨 환자의 거의 절반을 놓침

| 지표 | 뜻 | 2회 RF |
|---|---|---|
| Accuracy | 전체 중 맞힌 비율 | 0.6950 |
| Precision | 당뇨라고 예측한 사람 중 진짜 당뇨 | 0.6567 |
| Recall | 진짜 당뇨 중 당뇨라고 맞힌 비율 | 0.5366 |
| F1-score | Precision과 Recall의 조화평균 | 0.5906 |

```python
# 답안 예시
print('LogisticRegression')
# Accuracy만으로는 한계가 있음
# 1) 클래스 불균형이면 다수 클래스만 예측해도 Accuracy가 높게 나옴
# 2) FP와 FN을 구분하지 못함 → 당뇨 환자를 놓치는 FN이 중요하므로 Recall, F1-score도 확인해야 함
```

---

## 🐼 2. pandas 습관 (1회 6번)

- `mode()`는 Series를 돌려주므로 `[0]`으로 값을 꺼내야 함
- `fillna()`는 원본을 바꾸지 않으므로 다시 대입해야 함

```python
sex_mode = df['sex'].mode()[0]
df['sex'] = df['sex'].fillna(sex_mode)
```

- 참고: 이 실수로 결측치가 남아 뒤 문항(모델 성능 값)까지 영향을 받음
- 범주형은 최빈값(`mode`), 수치형은 중앙값(`median`)으로 채우는 문제가 자주 나옴 (2회 5번 insulin)

3·4회에서는 모두 맞게 씀 ✅

---

## 📏 3. sklearn 평가 함수 인자 순서 (1회 12-1)

- 평가 함수는 항상 (정답, 예측값) 순서
- MAE는 순서가 바뀌어도 같지만 R²는 값이 달라짐

```python
mae = mean_absolute_error(y_valid, pred)
r2 = r2_score(y_valid, pred)
```

- 분류 지표도 같은 순서. 당뇨(1) 기준이 기본값

```python
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
acc = accuracy_score(y_valid, pred)
precision = round(precision_score(y_valid, pred), 4)
recall = round(recall_score(y_valid, pred), 4)
f1 = round(f1_score(y_valid, pred), 4)
```

3·4회에서는 모두 맞게 씀 ✅

---

## ✍️ 4. 작성하지 못한 문항 → 외울 코드

| 회차·문항 | 내용 |
|---|---|
| 1회 14-2 | 최저 검증 Loss와 epoch |
| 1회 14-3 | 딥러닝 모델 검증 평가 |
| 2회 11 | 특성 중요도 DataFrame과 그래프 (1회·2회 모두 출제됨) |

```python
# 최저 검증 Loss / epoch (Accuracy면 max 사용)
val_loss_list = history.history['val_loss']
best_val_loss = min(val_loss_list)
best_epoch = val_loss_list.index(best_val_loss) + 1   # epoch는 1부터 세므로 +1

# 딥러닝 모델 평가 (compile의 순서대로 [loss, metric] 반환)
dl_loss, dl_mae = model.evaluate(X_valid, y_valid, verbose=0)

# 특성 중요도
fi = pd.DataFrame({'feature': X.columns,
                   'importance': model_rf.feature_importances_})
fi = fi.sort_values('importance', ascending=False)
fi.head()

sns.barplot(data=fi, x='importance', y='feature')
plt.title('특성 중요도')
plt.show()
```

- 1회 11-1 오류 수정 포인트: `importances` → `feature_importances_` (끝에 `_`), `sort_index` → `sort_values`
- best_epoch가 마지막 epoch와 같으면 EarlyStopping이 한 번도 안 멈춘 것 → 아직 덜 학습됨. 1회 딥러닝 MAE 827g이 선형 회귀 205g보다 나빴던 이유

```python
# 학습 곡선 (Accuracy면 'accuracy', 'val_accuracy')
plt.plot(history.history['loss'], label='loss')
plt.plot(history.history['val_loss'], label='val_loss')
plt.title('Model Loss')
plt.xlabel('Epoch')
plt.ylabel('Loss')
plt.legend()
plt.show()

# 마지막 epoch 기준 train - val 차이 (클수록 과적합 의심)
gap = history.history['accuracy'][-1] - history.history['val_accuracy'][-1]
```

3·4회에서는 모두 맞게 씀 ✅

---

## 🔤 5. 오타 (1회 11-2)

- `specoes_Gentoo` → `species_Gentoo`
- 변수명을 답으로 쓸 때는 출력된 이름을 복사해서 붙여넣기
- 문제에 이름이 지정돼 있으면(예: 3회 `'impotance'`) 문제에 적힌 그대로 쓰기, 지정이 없으면 `'importance'`

---

## 🔍 6. 문제 읽기 실수

- 4회 3-2: "신용 한도 사용률"인데 `credit_limit_man`(한도)을 씀 → `utilization_pct`
  - 문제의 한글 표현과 컬럼명을 대조하기
  - 바로 앞 문항(3-1)에서 쓴 컬럼, 변수명(`util_median`)도 힌트
- 4회 4-2: 해석 문항에서 분포 모양을 해석함 → 문제 목적("연체와 관련이 있는지")에 답하기
  - 예: "정상(354)과 연체(353) 그룹의 평균·중앙값이 거의 같아 연 소득만으로 연체를 구분하기 어렵다"

---

## ✨ 7. 정답이지만 다듬으면 좋은 것

- 컬럼 수 출력: `shape` 대신 `df.shape[1]`
- 평균·표준편차 출력: `round(값, 4)` (스케일링 후 평균 `8.77e-17` → `0.0`) (2·3회 반복 → 4회에서 고침 ✅)
- 타깃과 상관계수가 가장 높은 변수: `corr['outcome'].drop('outcome').idxmax()`
  - `drop` 없으면 자기 자신(상관계수 1.0)인 `outcome`이 답으로 나옴
  - `[:-1]`로 자르는 방법은 `outcome`이 마지막 컬럼일 때만 맞음
- 딥러닝 입력층: 두 방식 다 가능 (첫 번째는 Keras 3에서 경고만 뜨고 정상 동작)

```python
# 방식 1
Dense(64, activation='relu', input_shape=(X_train.shape[1],))

# 방식 2
from tensorflow.keras import layers
model = Sequential([
    layers.Input(shape=(X_train.shape[1],)),
    Dense(64, activation='relu'),
])
```

- 스케일링: train은 `fit_transform`, valid는 `transform`만 (valid에 fit하면 데이터 누수)
- StandardScaler는 0~1 변환이 아님 → 최댓값이 1보다 클 수 있음 (1회 3, 2회 4)
- 혼동 행렬 heatmap: `sns.heatmap(cm_df, annot=True, fmt='d', cmap='Blues')`
- 모델 선택 문항은 이유도 한 줄 쓰기 (예: Recall이 더 높으므로 DecisionTree)
- 클래스 비율: `value_counts() / count()` 대신 `value_counts(normalize=True)`

---

## 📊 8. 회차별 기록

| 회차 | 주제 | 유형 | 오답 문항 | 예상 점수 |
|---|---|---|---|---|
| 1회 | 펭귄 체중 예측 | 회귀 | 4-1, 6, 11-2, 12-1, 14-2·14-3 | 64~79점 |
| 2회 | 당뇨병 진단 예측 | 이진 분류 | 1, 6-1, 10-2, 11, 12-1, 13-1 | 57~71점 |
| 3회 | 온라인 쇼핑몰 매출 예측 | 회귀 | 12-2 | 93~96점 |
| 4회 | 신용카드 연체 예측 | 이진 분류 | 3-2, 4-2, 7-2, 7-3 | 79~89점 |
