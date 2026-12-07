# 2026-12-07 TIL — 심층신경망 구현: Keras Sequential, model.summary(), Dropout

> AICE Associate 대비. 지난번(12/06)에 정리한 신경망 구조를 Keras `Sequential`로 직접 쌓아 보고,
> `summary()`로 파라미터 수를 확인했다. 과적합을 막는 Dropout을 붙이고, 유방암 데이터(`load_breast_cancer`)로 드롭아웃 비율을 바꿔 가며 비교했다.

## 오늘 배운 것
- Keras `Sequential` 모델을 만드는 3가지 방법 (리스트 / `add()` / 이름 붙이기)
- `model.summary()` 읽는 법과 파라미터 수 계산
- Dropout의 원리와 학습·예측 때의 차이
- Dropout 비율 튜닝 실험과 결과 해석

---

## 1. Keras Sequential 모델 만들기

`Sequential`은 **층을 위에서 아래로 한 줄로 쌓는** 모델이다. 입력 → 은닉층 → 출력층처럼 데이터가 한 방향으로만 흐를 때 쓴다.

### 내 말로 설명하기
- `layers.Input(shape=(피처 수,))` : "이 모델에는 피처가 몇 개짜리 데이터가 들어온다"는 선언. 층이 아니라 입구 표시다.
- `layers.Dense(유닛 수, activation=...)` : 앞층의 모든 뉴런과 연결되는 **완전 연결층(Fully Connected / Dense Layer)**. 유닛 수 = 그 층의 뉴런 수.
- 은닉층은 보통 `relu`, 이진 분류 출력층은 `sigmoid` (12/06에 정리한 출력층 설계 표 그대로).

### 예제: 고객 이탈 예측 모델 (피처 8개)

```python
from tensorflow import keras
from tensorflow.keras import layers

# 방법 1: 리스트로 한 번에 — 구조가 고정돼 있을 때 가장 간결
churn_a = keras.Sequential([
    layers.Input(shape=(8,)),
    layers.Dense(32, activation='relu'),
    layers.Dense(16, activation='relu'),
    layers.Dense(1, activation='sigmoid'),
])

# 방법 2: add()로 하나씩 — 반복문·조건문으로 층 개수를 바꿀 때 편함
churn_b = keras.Sequential()
churn_b.add(layers.Input(shape=(8,)))
for units in [32, 16]:
    churn_b.add(layers.Dense(units, activation='relu'))
churn_b.add(layers.Dense(1, activation='sigmoid'))

# 방법 3: 층과 모델에 이름 붙이기 — summary()가 읽기 쉬워짐
churn_c = keras.Sequential([
    layers.Input(shape=(8,)),
    layers.Dense(32, activation='relu', name='feat_32'),
    layers.Dropout(0.25, name='drop_25'),
    layers.Dense(16, activation='relu', name='feat_16'),
    layers.Dense(1, activation='sigmoid', name='churn_prob'),
], name='churn_model')
```

| 방법 | 장점 | 언제 쓰나 |
| --- | --- | --- |
| 리스트 | 한눈에 구조가 보임 | 층 구성이 고정일 때 |
| `add()` | 반복문으로 층을 늘리고 줄이기 쉬움 | 층 수를 실험할 때 |
| `name=` 지정 | summary·디버깅에서 층 구분이 쉬움 | 층이 많거나 나중에 특정 층을 꺼내 쓸 때 |

> 세 방법 모두 **만들어지는 모델은 똑같다.** (`count_params()` 결과 모두 833개, 방법 3은 Dropout만 추가)

---

## 2. model.summary() 읽는 법

```
Model: "churn_model"
┃ Layer (type)          ┃ Output Shape  ┃ Param # ┃
│ feat_32 (Dense)       │ (None, 32)    │     288 │
│ drop_25 (Dropout)     │ (None, 32)    │       0 │
│ feat_16 (Dense)       │ (None, 16)    │     528 │
│ churn_prob (Dense)    │ (None, 1)     │      17 │
 Total params: 833
 Trainable params: 833
 Non-trainable params: 0
```

| 칸 | 의미 |
| --- | --- |
| Layer (type) | 층 이름(지정 안 하면 `dense_6`처럼 자동) + 층 종류 |
| Output Shape | 그 층을 지난 데이터 모양. `None`은 **배치 크기 자리**라 몇 개가 들어와도 됨, 뒤 숫자는 뉴런 수 |
| Param # | 그 층에서 학습할 가중치 + 편향 개수 |
| Total params | 모든 파라미터 |
| Trainable params | 학습 중에 실제로 업데이트되는 파라미터 |
| Non-trainable params | 업데이트되지 않는 파라미터 (예: 얼려 둔(frozen) 층, BatchNormalization의 이동 평균) |

### ⭐ 파라미터 수 계산
**Dense 층 파라미터 = (이전 층 뉴런 수 × 현재 층 뉴런 수) + 현재 층 뉴런 수(편향)**

| 층 | 계산 | 결과 |
| --- | --- | --- |
| feat_32 | 8 × 32 + 32 | 288 |
| drop_25 | 학습할 값 없음 | 0 |
| feat_16 | 32 × 16 + 16 | 528 |
| churn_prob | 16 × 1 + 1 | 17 |
| 합계 | | 833 |

- 수업 예제(입력 11 → 64 → 32 → 1)도 같은 식: 11×64+64=768, 64×32+32=2,080, 32×1+1=33 → **2,881**
- Dropout을 넣은 모델(11 → 128 → 64 → 32 → 1)은 1,536 + 8,256 + 2,080 + 33 = **11,905**. Dropout 층은 모두 0이다.
- ⚠️ 첫 은닉층 계산에는 `Input`의 피처 수를 쓴다. 입력층 자체는 파라미터가 없다.

---

## 3. Dropout

### 내 말로 설명하기
학습할 때마다 **뉴런 일부를 무작위로 잠깐 꺼 두는** 방법이다.
특정 뉴런 몇 개에만 기대서 정답을 맞히는 걸 막아서, 여러 뉴런이 골고루 특징을 배우게 만든다 → **과적합 방지(규제)**.

- `rate` = 끌 뉴런의 비율. `Dropout(0.3)`이면 **각 뉴런이 30% 확률로** 꺼진다. (매번 정확히 30%가 꺼지는 건 아님)
- 꺼지는 뉴런은 **배치(스텝)마다 새로 뽑는다.**
- 파라미터가 없는 층이라 summary에서 Param #가 0.
- 출력층 뒤에는 넣지 않는다. 마지막 은닉층 뒤에는 상황에 따라 넣기도, 빼기도 한다.

### ⭐ 학습 때와 예측 때가 다르다

```python
import tensorflow as tf
from tensorflow.keras import layers

tf.random.set_seed(0)
drop = layers.Dropout(0.5)
x = tf.ones((1, 8))

print(drop(x, training=True).numpy())   # [[2. 0. 0. 2. 0. 0. 0. 0.]]
print(drop(x, training=False).numpy())  # [[1. 1. 1. 1. 1. 1. 1. 1.]]
```

- **학습 때(`fit`)**: 일부를 0으로 만들고, 살아남은 값은 `1 / (1 - rate)`배(여기서는 2배) 키운다. 출력의 평균 크기를 유지하려는 것이다.
- **예측 때(`predict`, `evaluate`)**: Dropout은 **아무것도 하지 않는다.** 모든 뉴런을 쓴다.
- 위 결과에서 8개 중 6개가 꺼졌다. 비율이 정확히 50%가 아닌 이유는 뉴런마다 따로 확률을 뽑기 때문이다.

> Keras가 `fit`일 때와 `predict`일 때를 알아서 구분해 주므로, 직접 켜고 끌 필요는 없다.

---

## 4. Dropout 비율 튜닝

| rate | 규제 효과 | 생길 수 있는 문제 |
| --- | --- | --- |
| 너무 낮음 (0 ~ 0.1) | 약함 | 과적합이 남음 |
| 적당함 (보통 0.2 ~ 0.5) | 적당함 | — |
| 너무 높음 (0.5 이상) | 너무 강함 | 충분히 못 배움 → **과소적합** |

### 실습 결과 해석 (유방암 데이터, 학습 30 에포크)

| rate | 최고 검증 정확도 |
| --- | --- |
| 0.0 | 0.9780 |
| 0.2 | 0.9890 |
| 0.5 | 0.9890 |

- 0.2와 0.5가 **동점**이고, Dropout을 쓰니 안 쓸 때보다 조금 좋아졌다.
- ⚠️ 하지만 차이를 과하게 믿으면 안 된다. `validation_split=0.2`라 검증 데이터는 455개 중 **91개**뿐이다.
  - 0.9780 = 91개 중 89개, 0.9890 = 91개 중 90개 → **딱 1개 차이**다.
  - 시드를 고정하지 않아서 다시 실행하면 순위가 바뀔 수 있다.
  - `max(val_accuracy)`는 30 에포크 중 **가장 운 좋은 한 순간**을 고른 값이라 실제보다 낙관적이다.
- 결론: 이 데이터에서는 "Dropout을 조금 넣으면 비슷하거나 약간 낫다" 정도로 해석하는 게 맞다. 작은 데이터에서는 0.2~0.3에서 시작하는 게 무난하다.

### 더 믿을 만하게 실험하는 방법

데이터 누수를 막고, 시드를 바꿔 여러 번 돌려 **평균**으로 비교했다. 테스트 데이터는 마지막에 한 번만 쓴다.

```python
import numpy as np
from tensorflow import keras
from tensorflow.keras import layers
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

# 가상의 불량품 판별 데이터: 센서 값 20개, 불량(1)/정상(0)
X, y = make_classification(n_samples=800, n_features=20, n_informative=6,
                           flip_y=0.05, random_state=7)

# ① train / valid / test 를 먼저 나눈다 (60 / 20 / 20)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, stratify=y, random_state=7)
X_tr, X_va, y_tr, y_va = train_test_split(X_tr, y_tr, test_size=0.25, stratify=y_tr, random_state=7)

# ② 스케일러는 train에만 fit, 나머지는 transform만
sc = StandardScaler().fit(X_tr)
X_tr, X_va, X_te = sc.transform(X_tr), sc.transform(X_va), sc.transform(X_te)

def make_net(drop_rate):
    net = keras.Sequential([
        layers.Input(shape=(X_tr.shape[1],)),
        layers.Dense(64, activation='relu'),
        layers.Dropout(drop_rate),
        layers.Dense(32, activation='relu'),
        layers.Dropout(drop_rate),
        layers.Dense(1, activation='sigmoid'),
    ])
    net.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
    return net

# ③ 비율마다 시드 3개로 학습 → 검증 정확도 평균으로 비교
scores = {}
for rate in [0.0, 0.2, 0.5]:
    accs = []
    for seed in [0, 1, 2]:
        keras.utils.set_random_seed(seed)
        net = make_net(rate)
        net.fit(X_tr, y_tr, epochs=40, batch_size=32, verbose=0)
        accs.append(net.evaluate(X_va, y_va, verbose=0)[1])
    scores[rate] = np.mean(accs)
    print(f"rate={rate:.1f} | 검증 정확도 평균 {np.mean(accs):.4f} (±{np.std(accs):.4f})")

# ④ 고른 비율로 train+valid 다시 학습 → 테스트는 마지막에 딱 한 번
best = max(scores, key=scores.get)
keras.utils.set_random_seed(0)
final = make_net(best)
final.fit(np.vstack([X_tr, X_va]), np.concatenate([y_tr, y_va]), epochs=40, batch_size=32, verbose=0)
print(f"선택한 rate={best} → 테스트 정확도 {final.evaluate(X_te, y_te, verbose=0)[1]:.4f}")
```

```
rate=0.0 | 검증 정확도 평균 0.8417 (±0.0156)
rate=0.2 | 검증 정확도 평균 0.8604 (±0.0106)
rate=0.5 | 검증 정확도 평균 0.7771 (±0.0328)
선택한 rate=0.2 → 테스트 정확도 0.8125
```

- 0.2가 가장 좋고, **0.5는 오히려 크게 떨어졌다** → 너무 많이 꺼서 과소적합이 난 모습이다.
- 0.5는 시드에 따른 흔들림(±0.0328)도 가장 크다.
- 테스트 정확도(0.8125)가 검증 평균(0.8604)보다 낮다. 검증 점수가 가장 좋은 값을 골랐으니 검증 점수는 원래 조금 낙관적이다.

| 수업 코드 | 고친 방법 | 이유 |
| --- | --- | --- |
| `X_train`만 스케일링 | `X_test`도 `scaler.transform` | 나중에 테스트로 평가하면 스케일이 안 맞아 엉뚱한 결과가 나옴 |
| 스케일러를 검증 데이터까지 포함한 `X_train`에 fit | train만 fit한 뒤 검증 데이터를 분리 | ⚠️ 검증 데이터 정보가 스케일러에 섞임 (작은 데이터 누수) |
| 시드 없음, 1번 실행 | 시드 고정 + 여러 번 평균 | 1~2개 차이는 우연일 수 있음 |
| 최고 에포크 값(`max`) | 같은 기준(마지막 에포크 등)으로 비교 | 가장 운 좋은 순간만 고르면 과대평가됨 |

---

## 헷갈렸던 점 / 기억할 것
- ⭐ Dense 파라미터 = **이전 층 × 현재 층 + 현재 층(편향)**. Input·Dropout은 파라미터 0.
- `Output Shape`의 `None`은 배치 크기 자리다. 뉴런 수가 아니다.
- Dropout은 **학습 때만** 동작하고 예측 때는 모든 뉴런을 쓴다. 살아남은 값은 `1/(1-rate)`배가 된다.
- `rate`는 "끌" 비율이다. 남길 비율이 아니다. 너무 높으면 과소적합.
- Dropout은 **출력층 뒤에 넣지 않는다.**
- ⚠️ 스케일러는 **train에만 fit**, valid·test는 transform만. (지난 데이터 분할 정리와 같은 원칙)
- ⚠️ 검증 데이터가 작으면 정확도 0.01 차이가 샘플 1개일 수 있다. 시드를 바꿔 여러 번 돌리고 평균으로 비교하자.
- 하이퍼파라미터는 **검증 데이터로** 고르고, 테스트 데이터는 마지막에 한 번만 쓴다.
