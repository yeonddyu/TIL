# 2026-11-30 TIL — Vue computed, methods, watch, 라이프사이클 훅

> Vue Day3 복습. state를 바탕으로 **계산할 때**(computed), **동작할 때**(methods), **변화에 반응할 때**(watch)를 구분하고, 컴포넌트 생명주기를 정리했다.

## 오늘 배운 것
- `computed`: 다른 state로 계산한 값 (캐싱, 읽기 전용)
- `computed` vs methods(일반 함수)
- `watch`: state 변화를 감시하다가 작업 실행
- `computed` vs `watch`
- 라이프사이클 훅: `onBeforeMount`, `onMounted`, `onUpdated`
- `v-model.number` 수식어

---

## 1. computed — 계산된 값

```javascript
const { createApp, ref, computed } = Vue

setup() {
  const price = ref(4500)
  const count = ref(2)

  const total = computed(() => price.value * count.value)

  return { price, count, total }
}
```

```html
<p>합계: {{ total }}원</p>
```

- `price`나 `count`가 바뀌면 `total`이 **자동으로 다시 계산**된다.
- template에서는 일반 state처럼 `{{ total }}`, script에서는 `total.value`로 읽는다.

### 필터링에 쓰기 — v-for + v-if 대신 computed

```javascript
const tasks = ref([
  { id: 1, title: '알고리즘', done: true },
  { id: 2, title: 'TIL 작성', done: false },
  { id: 3, title: 'AICE 복습', done: false },
])

const doneTasks = computed(() => tasks.value.filter((t) => t.done))
const todoTasks = computed(() => tasks.value.filter((t) => !t.done))
```

```html
<h3>완료</h3>
<p v-for="t in doneTasks" :key="t.id">{{ t.title }}</p>
<h3>남은 일</h3>
<p v-for="t in todoTasks" :key="t.id">{{ t.title }}</p>
```

- template에는 **보여주기만** 남고, 거르는 로직은 script로 빠져서 읽기 쉽다.

### v-model.number

```html
<input type="number" v-model.number="a">
<input type="number" v-model.number="b">
<p>{{ a }} + {{ b }} = {{ sum }}</p>
```

- input 값은 원래 **문자열**이라서 `'3' + '4' = '34'`가 된다.
- `.number`를 붙이면 숫자로 바꿔서 저장한다 → `3 + 4 = 7`
- 다른 수식어: `.trim`(앞뒤 공백 제거), `.lazy`(입력 중이 아니라 change 이벤트 때 반영)

---

## 2. computed vs methods

```javascript
const cart = ref([...])

// computed: 값
const itemCount = computed(() => cart.value.length)

// methods: 동작 (일반 함수)
function addItem() {
  cart.value.push({ id: Date.now(), name: '새 상품' })
}
function removeLast() {
  cart.value.pop()
}
```

```html
<button @click="addItem">추가</button>
<button @click="removeLast">삭제</button>
<p>담은 개수: {{ itemCount }}</p>
```

| | `computed` | methods (함수) |
|---|---|---|
| 역할 | **값을 계산** | **동작을 실행** (클릭 처리, state 변경) |
| 언제 실행 | 의존하는 state가 **바뀔 때만** 다시 계산 | **호출할 때마다** 실행 |
| 캐싱 | ✅ 결과를 저장해 두고 재사용 | ❌ |
| 읽기 / 쓰기 | **읽기 전용** | 읽기 + 쓰기 |
| template에서 | `{{ itemCount }}` | `{{ getCount() }}`, `@click="addItem"` |

- **캐싱**: 화면이 다시 그려져도 의존 값이 그대로면 계산을 다시 하지 않고 저장된 결과를 쓴다 → 성능에 유리
- 계산 결과를 화면에 보여줄 거면 `computed`, 버튼을 눌러서 무언가를 바꿀 거면 함수.

---

## 3. watch — 변화를 감시하다가 작업 실행

```javascript
const { createApp, ref, watch } = Vue

setup() {
  const city = ref('')
  const message = ref('')

  watch(city, (newVal, oldVal) => {
    console.log(`${oldVal} → ${newVal}`)
    message.value = `${newVal}의 날씨를 불러오는 중...`
    // 여기서 axios로 API 요청 등
  })

  return { city, message }
}
```

```html
<input v-model="city" placeholder="도시 이름">
<p>{{ message }}</p>
```

- `watch(감시 대상, 콜백)`: 대상이 바뀔 때마다 콜백 실행
- 콜백의 매개변수: `(새 값, 이전 값)`
- 감시 대상에는 `.value`를 붙이지 않고 ref 자체를 넘긴다: `watch(city, ...)`

### 실습: 이름으로 나이 예측 API
- input에 이름을 입력할 때마다 `watch`가 감지해서 axios로 외부 API를 호출하고, 응답의 나이를 state에 저장해 화면에 보여줬다.
- 지난주 배운 **비동기 통신(axios)** 이 Vue에서는 `watch` 안에서 이렇게 쓰인다.

> 입력할 때마다(글자 하나마다) 요청이 가기 때문에, 실제 서비스에서는 입력이 멈춘 뒤 한 번만 요청하는 **디바운스**를 쓰거나 빈 문자열일 때는 요청하지 않도록 막는다.

---

## 4. computed vs watch

| | `computed` | `watch` |
|---|---|---|
| 목적 | 다른 값으로 **새 값을 만들어 보여주기** | 값이 바뀌면 **어떤 작업을 실행** |
| 반환값 | 있음 (계산 결과) | 없음 |
| 대표 예 | 합계, 필터링된 목록, 대문자 변환 | API 호출, 로그 출력, localStorage 저장 |
| 비동기 | ❌ | ✅ |

> 기억법: **화면에 보여줄 값**이면 computed, **부수 효과(side effect)** 가 필요하면 watch.

---

## 5. 라이프사이클 훅

**라이프사이클**: 컴포넌트가 생성 → 화면에 붙음(mount) → 데이터 변경으로 다시 그려짐(update) → 사라짐(unmount) 하는 과정
**라이프사이클 훅**: 각 시점에 **자동으로 실행되는 함수**

```javascript
const { createApp, ref, onBeforeMount, onMounted, onUpdated, onUnmounted } = Vue

setup() {
  console.log('1. setup 실행')                 // 가장 먼저

  onBeforeMount(() => console.log('2. 마운트 직전', document.querySelector('#title')))  // null
  onMounted(() => console.log('3. 마운트 완료', document.querySelector('#title')))     // 요소 출력
  onUpdated(() => console.log('4. 데이터가 바뀌어 다시 그려짐'))
  onUnmounted(() => console.log('5. 컴포넌트가 사라짐'))
  ...
}
```

| 단계 | 훅 | 이때 하는 일 |
|---|---|---|
| 생성 | `setup()` 자체 | state, 함수 준비. 아직 DOM 없음 |
| 마운트 전 | `onBeforeMount` | DOM이 아직 없음 → `querySelector`가 `null` |
| 마운트 후 | `onMounted` | **DOM 접근 가능**. 처음 데이터 불러오기(API 호출)를 주로 여기서 |
| 업데이트 후 | `onUpdated` | state가 바뀌어 화면이 다시 그려진 뒤 |
| 해제 | `onUnmounted` | 타이머, 이벤트 리스너 정리 |

### 실습에서 확인한 실행 순서
```
컴포넌트 생성 전           ← app.mount() 앞에 쓴 console.log
setup: 컴포넌트 준비 중     ← mount가 시작되면서 setup 실행
마운트 전 null             ← 아직 h1이 화면에 없음
마운트 후 <h1>...</h1>      ← DOM 생성 완료
(버튼 클릭 시) updated      ← count가 바뀔 때마다
```

- `setup()` 안에 쓴 훅 함수들은 **등록만** 되고, 해당 시점이 와야 실행된다.
- Composition API에는 `beforeCreate`, `created` 훅이 따로 없다. **`setup()` 자체가 그 역할**을 한다.

---

## 헷갈렸던 점 / 기억할 것
- `computed`는 읽기 전용 값, 함수는 동작. 값을 보여줄 땐 computed(캐싱).
- `watch(city, ...)`처럼 감시 대상에는 `.value`를 붙이지 않는다.
- input 숫자는 문자열 → `v-model.number`
- DOM을 직접 만져야 하면 `onMounted`부터 가능하다.
- template에서 쓴 이름과 `return`한 이름이 정확히 같은지 확인하기. 오타가 나도 에러가 크게 나지 않고 **화면에 아무것도 안 나와서** 찾기 어렵다. (개발자 도구 콘솔의 Vue 경고 확인)
