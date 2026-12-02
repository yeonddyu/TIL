# 2026-12-02 TIL — Vue Props와 Emit: 부모 ↔ 자식 데이터 주고받기

> Vue Day5 복습. 부모가 자식에게 데이터를 내려주는 **Props**, 자식이 부모에게 변경을 요청하는 **Emit**을 정리했다.

## 오늘 배운 것
- 공통 state를 부모 컴포넌트에서 관리하는 이유
- Props: `v-bind`(`:`)로 내려주고 `defineProps`로 받기
- Props는 읽기 전용 (단방향 데이터 흐름)
- 손자에게 props 다시 전달하기
- 이름 규칙: template은 kebab-case, script는 camelCase
- Emit: `defineEmits`로 정의하고 `emit()`으로 요청, 부모는 `@이벤트`로 받기
- emit으로 값 보내기, 손자 → 자식 → 부모로 이벤트 전달 (`$event`)

---

## 1. 왜 부모가 state를 관리할까?

인스타그램처럼 **프로필 이름이 헤더와 마이페이지에 동시에** 보인다고 하자.
각 컴포넌트가 이름을 따로 가지고 있으면, 마이페이지에서 바꿔도 헤더에는 예전 이름이 남는다.

→ 여러 컴포넌트가 같이 쓰는 state는 **공통 부모**에 하나만 두고, 자식들은 그걸 받아서 쓴다.
→ 바꿀 때도 **부모의 state를 바꾼다.**

```
          ProfilePage   ← nickname, level (state 원본)
         ↓ props    ↑ emit
          ProfileCard
         ↓ props    ↑ emit
          LevelButton
```

> **데이터는 아래로(props), 요청은 위로(emit)**

---

## 2. Props — 부모 → 자식

### 부모: `:` (v-bind)로 내려주기

```vue
<!-- views/ProfilePage.vue -->
<script setup>
import { ref } from 'vue'
import ProfileCard from '@/components/ProfileCard.vue'

const nickname = ref('yeonju')
const level = ref(3)
</script>

<template>
  <h1>ProfilePage</h1>
  <ProfileCard :nickname-prop="nickname" :level-prop="level" />
</template>
```

- `v-bind`의 두 번째 쓰임: ① 태그 속성에 state 연결 (`:href`) ② **자식 컴포넌트에 state 전달**
- `:` 없이 `nickname-prop="nickname"`이라고 쓰면 변수가 아니라 `"nickname"`이라는 **글자 그대로** 전달된다.

### 자식: `defineProps`로 받기

```vue
<!-- components/ProfileCard.vue -->
<script setup>
const props = defineProps({
  nicknameProp: String,
  levelProp: Number,
})

console.log(props.levelProp)   // script에서는 props.이름
</script>

<template>
  <h2>ProfileCard</h2>
  <p>{{ nicknameProp }} (Lv.{{ levelProp }})</p>   <!-- template에서는 이름만 -->
</template>
```

- 객체의 **키 = prop 이름**, **값 = 타입** (대문자로 시작: `String`, `Number`, `Boolean`, `Array`, `Object`)
- `defineProps`, `defineEmits`는 **import 없이** 쓴다. `<script setup>`을 컴파일할 때 Vue가 처리하는 **컴파일 타임 매크로**이기 때문.
- 타입과 함께 필수 여부, 기본값도 정할 수 있다.
  ```javascript
  defineProps({
    nicknameProp: { type: String, required: true },
    levelProp: { type: Number, default: 1 },
  })
  ```

### ⭐ Props는 읽기 전용

```vue
<button @click="levelProp = 99">레벨 올리기</button>   <!-- ❌ 동작하지 않고 Vue 경고 -->
```

- 자식은 받은 값을 **보여주기만** 한다. state는 복사된 게 아니라 **부모에 하나만** 있다.
- 자식이 마음대로 바꿀 수 있으면, 어디서 값이 바뀌었는지 추적하기 어려워진다 → **단방향 데이터 흐름**
- 바꾸고 싶으면 부모에게 **emit으로 요청**한다.

### 손자에게 다시 전달하기

```vue
<!-- ProfileCard.vue (중간 컴포넌트) -->
<template>
  <h2>ProfileCard</h2>
  <LevelButton :nickname-prop="nicknameProp" :level-prop="levelProp" />
</template>
```

- 받은 prop을 그대로 `:`로 넘기면 된다.
- 단계마다 **이름을 똑같이** 쓰면 어떤 데이터가 어디서 왔는지 헷갈리지 않는다.

---

## 3. 이름 규칙: kebab-case ↔ camelCase

| 위치 | 규칙 | 예 |
|---|---|---|
| template (HTML 속성) | **kebab-case** | `:nickname-prop`, `@change-level` |
| script (JavaScript) | **camelCase** | `nicknameProp`, `'changeLevel'` |

- template에서 kebab-case로 쓰면 Vue가 자동으로 camelCase로 바꿔서 연결해 준다.
- 실습 코드처럼 camelCase(`:nameProp`)로 써도 동작은 하지만, 한 파일 안에서 `:nameProp`과 `:age-prop`을 섞어 쓰기보다 **kebab-case로 통일**하는 게 Vue 공식 권장 방식이다.

---

## 4. Emit — 자식 → 부모 (변경 요청)

**emit** = 자식이 부모에게 이벤트를 "내보내는" 것. "부모님, 이거 바꿔 주세요!"

### 자식: `defineEmits`로 정의하고 `emit()`으로 보내기

```vue
<!-- ProfileCard.vue -->
<script setup>
const props = defineProps({ nicknameProp: String, levelProp: Number })

const emit = defineEmits(['changeNickname'])   // 보낼 이벤트 목록 (배열 → 여러 개 가능)

function requestRename() {
  emit('changeNickname', '하연주')   // (이벤트 이름, 보낼 값)
}
</script>

<template>
  <p>{{ nicknameProp }}</p>
  <button @click="requestRename">닉네임 변경 요청</button>
</template>
```

### 부모: `@이벤트이름`으로 받아서 state 변경

```vue
<!-- ProfilePage.vue -->
<script setup>
const nickname = ref('yeonju')

function changeNickname(newName) {   // emit이 보낸 값이 매개변수로 들어옴
  nickname.value = newName
}
</script>

<template>
  <ProfileCard
    :nickname-prop="nickname"
    @change-nickname="changeNickname"
  />
</template>
```

- `v-on`(`@`)의 두 번째 쓰임: ① click, keyup 같은 브라우저 이벤트 ② **자식이 emit한 이벤트**
- 실제 state 변경은 **부모의 함수**가 한다. 자식은 요청만 한다.
- emit의 두 번째 인자부터 쉼표로 구분해 값을 여러 개 보낼 수 있다: `emit('update', a, b)` → 부모 함수 `(a, b) => {...}`

### 흐름 정리

```
① 자식 버튼 클릭 → requestRename() 실행
② emit('changeNickname', '하연주') → 부모에게 이벤트 발생
③ 부모의 @change-nickname 이 감지 → changeNickname('하연주') 실행
④ 부모 state nickname 변경
⑤ props로 연결돼 있으니 자식 화면도 자동으로 바뀜
```

---

## 5. 손자 → 자식 → 부모 (이벤트 전달)

손자가 최상위 부모의 state를 바꾸고 싶으면, **중간 컴포넌트가 한 번 더 올려 줘야** 한다.
emit은 **바로 위 부모에게만** 전달되기 때문이다.

### 손자

```vue
<!-- LevelButton.vue -->
<script setup>
defineProps({ levelProp: Number })
const emit = defineEmits(['changeLevel'])

function changeLevel(newLevel) {
  emit('changeLevel', newLevel)
}
</script>

<template>
  <button @click="changeLevel(1)">레벨 초기화</button>
</template>
```

### 중간 (자식) — 받은 걸 그대로 위로

```vue
<!-- ProfileCard.vue -->
<script setup>
const emit = defineEmits(['changeNickname', 'changeLevel'])   // 올려 보낼 이벤트도 등록
</script>

<template>
  <LevelButton
    :level-prop="levelProp"
    @change-level="emit('changeLevel', $event)"
  />
</template>
```

- `$event`: 자식이 emit으로 보낸 **첫 번째 값** (여기서는 `1`)
- `"..."` 큰따옴표 안에서는 작은따옴표 `'changeLevel'`을 쓴다.
- 값을 여러 개 보냈다면 `$event`는 첫 번째 값만 담는다 → `@change-level="(a, b) => emit('changeLevel', a, b)"`

### 최상위 부모

```vue
<!-- ProfilePage.vue -->
<script setup>
const level = ref(3)
function changeLevel(newLevel) {
  level.value = newLevel
}
</script>

<template>
  <ProfileCard
    :level-prop="level"
    @change-nickname="changeNickname"
    @change-level="changeLevel"
  />
</template>
```

- 함수 이름(`changeLevel`)과 이벤트 이름(`changeLevel` / template에서 `change-level`)을 **같게 맞추면** 연결 관계를 따라가기 쉽다. 컴포넌트가 많아질수록 이 방법이 유용하다.

---

## Props vs Emit 한눈에 보기

| | Props | Emit |
|---|---|---|
| 방향 | 부모 → 자식 ⬇️ | 자식 → 부모 ⬆️ |
| 보내는 쪽 | 부모: `:prop-name="state"` | 자식: `emit('eventName', 값)` |
| 받는 쪽 | 자식: `defineProps({...})` | 부모: `@event-name="함수"` |
| 정의 | `defineProps` (객체: 이름 + 타입) | `defineEmits` (배열: 이벤트 이름) |
| 쓰는 Vue 문법 | `v-bind` | `v-on` |

---

## 헷갈렸던 점 / 기억할 것
- 자식은 props를 바꿀 수 없다 → 바꾸려면 emit으로 부모에게 요청.
- `defineProps`는 **객체**(이름: 타입), `defineEmits`는 **배열**(이벤트 이름).
- template은 kebab-case(`:level-prop`, `@change-level`), script는 camelCase(`levelProp`, `'changeLevel'`).
- `:`를 빼면 state가 아니라 문자열이 전달된다.
- emit은 바로 위 부모에게만 간다. 손자 → 최상위로 보내려면 중간에서 `emit('이벤트', $event)`로 다시 올린다.
- 중간 컴포넌트도 다시 올릴 이벤트를 `defineEmits`에 등록해야 한다.
- `$event`는 emit이 보낸 첫 번째 값.
