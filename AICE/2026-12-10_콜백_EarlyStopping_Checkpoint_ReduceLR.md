# 2026-12-10 TIL — 콜백: EarlyStopping, ModelCheckpoint, ReduceLROnPlateau

> AICE Associate 대비. 12/09 학습 곡선에서 "val_loss가 가장 낮을 때 멈추면 좋겠다"고 했던 걸 자동으로 해 주는 콜백을 정리했다.
> 조기 종료, 최고 모델 저장, 학습률 자동 조절 세 가지를 따로, 그리고 같이 써 봤다.

## 오늘 배운 것
- 콜백(Callback)이란
- EarlyStopping: `monitor`, `patience`, `min_delta`, `restore_best_weights`
- ModelCheckpoint: `save_best_only`, 저장한 모델 불러오기
- ReduceLROnPlateau: `factor`, `patience`, `min_lr`
- 세 콜백을 같이 쓰는 방법

---

## 1. 콜백 (Callback)

- `fit` 도중 **정해진 시점(에포크 끝 등)에 Keras가 자동으로 불러 주는 객체**다.
- `fit(..., callbacks=[콜백1, 콜백2])`처럼 **리스트**로 넘긴다.
- 대부분 `val_loss`를 보고 판단하므로 **검증 데이터**(`validation_split` 또는 `validation_data`)가 있어야 한다.

| 콜백 | 하는 일 | 핵심 인자 |
|---|---|---|
| `EarlyStopping` | 개선이 없으면 학습을 **멈춤** | `monitor`, `patience`, `restore_best_weights` |
| `ModelCheckpoint` | 가장 좋은 모델을 **파일로 저장** | `filepath`, `monitor`, `save_best_only` |
| `ReduceLROnPlateau` | 개선이 없으면 **학습률을 낮춤** | `monitor`, `factor`, `patience`, `min_lr` |

### 공통 예제 데이터

```python
import numpy as np
from tensorflow import keras
from tensorflow.keras import layers, callbacks
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

# 가상의 이상 거래 탐지: 거래 특성 20개, 이상(1)/정상(0)
X, y = make_classification(n_samples=1200, n_features=20, n_informative=5,
                           flip_y=0.08, random_state=1)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, stratify=y, random_state=1)
X_tr, X_va, y_tr, y_va = train_test_split(X_tr, y_tr, test_size=0.25, stratify=y_tr, random_state=1)
sc = StandardScaler().fit(X_tr)
X_tr, X_va, X_te = sc.transform(X_tr), sc.transform(X_va), sc.transform(X_te)

def make_model():
    m = keras.Sequential([
        layers.Input(shape=(20,)),
        layers.Dense(128, activation='relu'),
        layers.Dense(64, activation='relu'),
        layers.Dense(1, activation='sigmoid'),
    ])
    m.compile(optimizer=keras.optimizers.Adam(0.003),
              loss='binary_crossentropy', metrics=['accuracy'])
    return m
```

- 콜백 없이 100 에포크를 돌리면 val_loss가 **3 에포크에서 0.502로 가장 낮고, 100 에포크에는 1.532**까지 올라간다. 심한 과적합이다.

---

## 2. EarlyStopping (조기 종료)

```python
keras.utils.set_random_seed(7)
model = make_model()

early_stop = callbacks.EarlyStopping(
    monitor='val_loss',          # 무엇을 보고 판단할지
    patience=5,                  # 개선이 없어도 5 에포크는 더 기다림
    min_delta=1e-4,              # 이보다 작게 줄어든 건 개선으로 안 침
    restore_best_weights=True,   # 멈출 때 가장 좋았던 가중치로 되돌림
)
history = model.fit(X_tr, y_tr, epochs=100, validation_data=(X_va, y_va),
                    callbacks=[early_stop], verbose=0)
```

| 인자 | 뜻 |
|---|---|
| `monitor` | 볼 지표. 기본값 `'val_loss'` |
| `patience` | 최고 기록이 나온 뒤 **몇 에포크 더** 기다릴지 |
| `min_delta` | 이만큼 이상 좋아져야 개선으로 인정 |
| `restore_best_weights` | `True`면 끝날 때 최고 시점 가중치로 복원. **기본값은 `False`** |
| `mode` | `'auto'`(기본)면 이름으로 판단. loss는 작을수록, accuracy는 클수록 좋음 |

### restore_best_weights 비교

| | 멈춘 에포크 | 최고 에포크 (val_loss) | 학습 후 모델의 val_loss |
|---|---|---|---|
| `False` (기본값) | 8 | 3 (0.5024) | **0.5507** (마지막 에포크 가중치) |
| `True` | 8 | 3 (0.5024) | **0.5024** (최고 에포크 가중치) |

- 3 에포크가 최고 → 4~8 에포크(5번) 동안 개선이 없어서 8 에포크에서 멈췄다.
- ⚠️ `restore_best_weights`를 안 쓰면 멈춘 시점(이미 5 에포크나 나빠진 상태)의 가중치가 남는다. **멈추기만 하고 되돌리지는 않는다.**
- `early_stop.stopped_epoch`, `early_stop.best_epoch`로 확인할 수 있다. 이 값은 **0부터** 센다. (8 에포크 → 7, 3 에포크 → 2)

---

## 3. ModelCheckpoint (최고 모델 저장)

```python
checkpoint = callbacks.ModelCheckpoint(
    'best_fraud.keras',          # 저장할 파일
    monitor='val_loss',
    save_best_only=True,         # 기록이 좋아졌을 때만 덮어씀
)

# 나중에 불러오기
best = keras.models.load_model('best_fraud.keras')
best.evaluate(X_te, y_te)
```

| 인자 | 뜻 |
|---|---|
| `filepath` | 저장 경로. `.keras` 확장자 권장 (`.h5`는 예전 형식) |
| `save_best_only` | `True`면 최고 기록일 때만 저장, `False`(기본)면 매 에포크 저장 |
| `save_weights_only` | `True`면 가중치만 저장 (파일명은 `.weights.h5`로 끝나야 함) |

- 기본 설정으로 `.keras`에 저장하면 **가중치만이 아니라 모델 구조 + 가중치 + 옵티마이저 상태까지** 통째로 저장된다. 그래서 `load_model` 한 줄로 바로 예측·평가할 수 있다.
- 학습 중 컴퓨터가 꺼져도 그때까지의 최고 모델은 파일에 남아 있다.
- ⚠️ `monitor='loss'`(훈련 손실)로 저장하면 과적합이 심해질수록 계속 "좋아졌다"고 저장한다. 최고 모델은 **`val_loss`** 기준으로 고른다.

---

## 4. ReduceLROnPlateau (학습률 자동 조절)

```python
reduce_lr = callbacks.ReduceLROnPlateau(
    monitor='val_loss',
    factor=0.5,     # 학습률 × 0.5
    patience=2,     # 2 에포크 개선이 없으면 발동
    min_lr=1e-5,    # 이보다 작아지지는 않음
)
```

- 손실이 줄다가 멈추면(plateau) 보폭(학습률)을 줄여서 최저점 근처를 더 세밀하게 찾게 한다.
- 새 학습률 = 지금 학습률 × `factor`. 발동하면 기다린 횟수가 0으로 돌아가서 다시 `patience`만큼 기다린다.
- `history.history['learning_rate']`에 에포크별 학습률이 기록된다.

### 수업 결과 해석

| 에포크 | 학습률 | val_loss |
|---|---|---|
| 1 | 0.001 | **0.7358** (최고) |
| 3 끝 | 0.001 → 0.0005 | 0.7379 |
| 5, 7, 9, 11, 13 끝 | 계속 절반 | 조금씩 증가 |
| 15 끝 | 1.5625e-05 → **1e-05** (`min_lr`에서 멈춤) | |
| 50 | 1e-05 | 0.7450 |

- 1 에포크가 최고라서 이후 **2 에포크마다** 학습률이 절반이 됐다. 15 에포크에서 7.8e-06이 될 차례였지만 `min_lr=1e-5`에서 멈췄다.
- 로그에서 `Epoch 3: reducing learning rate`가 찍힌 줄에도 `learning_rate: 0.0010`이 보이는 건, 그 에포크는 바뀌기 전 학습률로 학습했기 때문이다. 새 학습률은 다음 에포크부터 쓴다.
- 50 에포크 동안 val_loss가 한 번도 좋아지지 않았다. 학습률 문제가 아니라 **정답이 무작위(`np.random.randint`)라 배울 규칙이 없는 데이터**이기 때문이다. (val_accuracy도 내내 0.4000)

---

## 5. 세 콜백 같이 쓰기

```python
keras.utils.set_random_seed(7)
model = make_model()

cbs = [
    callbacks.EarlyStopping(monitor='val_loss', patience=6, restore_best_weights=True),
    callbacks.ModelCheckpoint('best_fraud.keras', monitor='val_loss', save_best_only=True),
    callbacks.ReduceLROnPlateau(monitor='val_loss', factor=0.5, patience=2, min_lr=1e-5),
]
history = model.fit(X_tr, y_tr, epochs=100, validation_data=(X_va, y_va),
                    callbacks=cbs, verbose=0)
```

| 결과 | 값 |
|---|---|
| 학습한 에포크 | 9 (100 중) |
| 최고 에포크 | 3 (val_loss 0.5024) |
| 학습률 | 0.003 → 0.0015 → 0.00075 |
| 불러온 모델의 val_loss | 0.5024 (복원된 모델과 같음) |
| 불러온 모델의 테스트 정확도 | 0.7750 |

- ⭐ ReduceLROnPlateau의 `patience`(2)를 EarlyStopping의 `patience`(6)보다 **작게** 둔다. 그래야 학습률을 낮춰 볼 기회가 생긴 뒤에 멈춘다.
- 같은 검증 지표(`val_loss`)를 보게 맞춘다.

---

## 헷갈렸던 점 / 기억할 것
- 콜백은 `fit(callbacks=[...])`에 리스트로. 대부분 검증 데이터가 필요하다.
- ⚠️ EarlyStopping의 `restore_best_weights` 기본값은 `False`다. 안 켜면 멈춘 시점(최고 + patience) 가중치가 남는다.
- `patience`는 "최고 기록 이후 몇 에포크 더 기다릴지".
- ModelCheckpoint는 `save_best_only=True`, `monitor='val_loss'`. `.keras`는 모델 전체를 저장 → `load_model`로 바로 사용.
- ReduceLROnPlateau: 새 학습률 = 학습률 × `factor`, `min_lr` 아래로는 안 내려감.
- ReduceLR의 patience < EarlyStopping의 patience.
- 콜백이 아무 효과가 없어 보이면 데이터부터 의심하자. 무작위 정답은 어떤 설정으로도 못 배운다.
