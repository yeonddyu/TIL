# 2026-12-03 TIL — Vue Router: 라우팅, 동적 경로, 중첩 라우트, 네비게이션 가드

> Vue Day6 복습. 하나의 HTML(SPA)에서 URL마다 다른 화면을 보여주는 Vue Router와,
> 페이지 이동을 중간에 가로채는 네비게이션 가드를 정리했다.

## 오늘 배운 것
- SPA와 Vue Router, CSR과 Lazy Loading
- `RouterLink`, `RouterView`, name으로 이동하기
- `useRouter().push()`로 코드에서 이동하기
- 동적 경로(`/:id`)와 `useRoute().params`
- 같은 컴포넌트 재사용 문제 → `watch` / `onBeforeRouteUpdate`
- 중첩 라우트(`children`)
- 네비게이션 가드: 전역(`beforeEach`), 라우트(`beforeEnter`), 컴포넌트(`onBeforeRouteLeave`, `onBeforeRouteUpdate`)

---

## 1. SPA와 Vue Router

- Django는 페이지마다 HTML을 따로 보내지만, Vue는 **`index.html` 하나**(SPA)에서 컴포넌트를 바꿔 끼우며 화면을 전환한다.
- 그래도 사용자는 페이지마다 **고유한 URL**이 있기를 기대한다 → **Vue Router**가 URL에 맞는 컴포넌트를 골라 보여준다.
- 화면이 바뀌어도 **새로고침이 일어나지 않는다.**

### CSR과 Lazy Loading
- **CSR(Client Side Rendering)**: 브라우저가 JS를 받아 실행해서 화면을 직접 그린다. 처음에 받을 JS가 많으면 **초기 로딩이 느리다.**
- **Lazy Loading(지연 로딩)**: 당장 필요 없는 페이지는 **그 페이지에 들어갈 때** 불러온다 → 첫 화면이 빨라진다.

```javascript
import HomeView from '@/views/HomeView.vue'      // 처음부터 불러옴

{ path: '/', name: 'home', component: HomeView },
{ path: '/products', name: 'products',
  component: () => import('@/views/ProductListView.vue') },   // 들어갈 때 불러옴
```

- `() => import(...)`: 함수로 감싸서 **필요할 때 실행**되게 만드는 동적 import
- 같은 파일을 위에서 `import X from ...`로도 불러오면 처음부터 같이 묶여서 **지연 로딩 효과가 사라진다.** 동적 import로 쓰는 페이지는 위쪽 import 문을 지운다.
- 참고: Vue로 SSR(서버에서 HTML을 만들어 보내기)을 하려면 **Nuxt.js**를 같이 쓴다. (React는 Next.js) → 초기 로딩과 검색 노출(SEO)에 유리

---

## 2. RouterLink와 RouterView

```vue
<!-- App.vue -->
<template>
  <nav>
    <RouterLink :to="{ name: 'home' }">Home</RouterLink> |
    <RouterLink :to="{ name: 'products' }">Products</RouterLink>
  </nav>
  <RouterView />
</template>
```

| | 역할 |
|---|---|
| `<RouterLink>` | 새로고침 없이 이동하는 링크. 실제로는 `<a>` 태그로 그려진다. |
| `<RouterView />` | 현재 URL에 맞는 컴포넌트가 **들어가는 자리** |

### path보다 name을 권장
```vue
<RouterLink to="/products">상품</RouterLink>                 <!-- path -->
<RouterLink :to="{ name: 'products' }">상품</RouterLink>     <!-- name (권장) -->
```
- URL을 코드에 직접 쓰지 않아서 주소가 바뀌어도 링크를 안 고쳐도 된다.
- params를 알아서 인코딩해 주고, 주소 오타를 막아 준다.
- 객체를 넘기므로 **`:to`** (v-bind 필수)

---

## 3. 코드로 이동하기: useRouter

버튼 클릭, 로그인 성공 후처럼 **링크가 아닌 상황**에서 이동할 때.

```vue
<script setup>
import { useRouter } from 'vue-router'

const router = useRouter()

function goToProducts() {
  router.push({ name: 'products' })
}
</script>

<template>
  <button @click="goToProducts">상품 보러 가기</button>
</template>
```

| 메서드 | 동작 |
|---|---|
| `router.push(위치)` | 이동 + **방문 기록에 추가** (뒤로가기 가능) |
| `router.replace(위치)` | 이동 + 현재 기록을 **바꿔치기** (뒤로가기로 못 돌아옴, 로그인 후 이동 등) |
| `router.back()` / `router.go(-1)` | 뒤로 가기 |

---

## 4. 동적 경로: /:id

상품 1번, 2번, 3번… 페이지를 하나의 컴포넌트로 처리한다.

```javascript
// router/index.js
{ path: '/products/:id', name: 'product-detail',
  component: () => import('@/views/ProductDetailView.vue') },
```

```vue
<!-- 링크: params로 값 전달 -->
<RouterLink :to="{ name: 'product-detail', params: { id: 1 } }">1번 상품</RouterLink>
```

```vue
<!-- ProductDetailView.vue -->
<script setup>
import { useRoute } from 'vue-router'

const route = useRoute()
console.log(route.params.id)   // '1' (URL에서 온 값이라 문자열)
</script>

<template>
  <h1>{{ route.params.id }}번 상품</h1>
</template>
```

| | `useRoute()` → `route` | `useRouter()` → `router` |
|---|---|---|
| 뜻 | **현재 위치** 정보 | **라우터 자체** (이동시키는 도구) |
| 주로 쓰는 것 | `route.params`, `route.query`, `route.name` | `router.push()`, `router.replace()` |
| 기억법 | 지금 **어디에** 있나 | **어디로** 갈까 |

- template에서는 `$route.params.id`로도 바로 쓸 수 있지만, script에서는 `useRoute()`를 쓴다.
- params 값은 항상 **문자열**이다. 숫자 계산이 필요하면 `Number(route.params.id)`.

### ⚠️ 같은 컴포넌트 재사용 문제

```javascript
const productId = ref(route.params.id)   // 처음 한 번만 복사됨
```

- `/products/1` → `/products/2`처럼 **params만 바뀌면** Vue Router는 성능을 위해 컴포넌트를 **새로 만들지 않고 재사용**한다.
- 그래서 `ref`에 처음 복사한 값이 그대로 남아 화면이 안 바뀐다.

해결 방법 3가지:

```javascript
// ① watch로 감시
watch(() => route.params.id, (newId) => {
  productId.value = newId
})

// ② 컴포넌트 가드
onBeforeRouteUpdate((to, from) => {
  productId.value = to.params.id
})

// ③ ref에 복사하지 않고 computed로 (가장 간단)
const productId = computed(() => route.params.id)
```

- `watch`에는 `route.params.id`(값)가 아니라 **`() => route.params.id`(함수)** 를 넘겨야 바뀌는 것을 감시할 수 있다.
- 실제로는 바뀐 id로 **서버에 상세 데이터를 다시 요청**하는 일이 많다 → watch나 onBeforeRouteUpdate 안에서 axios 호출

---

## 5. 중첩 라우트 (children)

`/products/1/reviews`, `/products/1/qna`처럼 **URL에 하위 경로**를 만든다.

```javascript
// router/index.js
{
  path: '/products/:id',
  name: 'product-detail',
  component: () => import('@/views/ProductDetailView.vue'),
  children: [
    { path: 'reviews', name: 'product-reviews',
      component: () => import('@/components/ProductReviews.vue') },
    { path: 'qna', name: 'product-qna',
      component: () => import('@/components/ProductQna.vue') },
  ],
},
```

```vue
<!-- ProductDetailView.vue : 부모 라우트 컴포넌트 안에 RouterView가 또 필요 -->
<template>
  <h1>{{ route.params.id }}번 상품</h1>
  <RouterLink :to="{ name: 'product-reviews' }">리뷰</RouterLink> |
  <RouterLink :to="{ name: 'product-qna' }">문의</RouterLink>

  <RouterView />   <!-- 자식 라우트가 들어갈 자리 -->
</template>
```

- children의 `path`는 **`/`로 시작하지 않는다** (`'reviews'`). `/`로 시작하면 부모 경로가 붙지 않는 절대 경로가 된다.
- 자식 라우트로 갈 때 `params`를 안 써도 **현재 params(id)가 그대로 유지**된다.
- ⭐ **라우트의 부모·자식 ≠ 컴포넌트의 부모·자식**
  - 라우트 부모·자식: **URL 구조**의 계층 (`/products/1` 아래 `/reviews`)
  - 컴포넌트 부모·자식: template 안에 **직접 태그로 넣은** 관계 (props/emit)
  - 여기서는 import해서 template에 넣는 게 아니라, **`<RouterView />` 자리에 라우터가 넣어 준다.**

---

## 6. 네비게이션 가드

페이지 이동을 **중간에 가로채서** 다른 곳으로 보내거나 막는 기능.

| 종류 | 어디에 | 범위 | 함수 |
|---|---|---|---|
| **전역 가드** | `router/index.js` | **모든** 이동 | `router.beforeEach` |
| **라우트 가드** | `router/index.js`의 각 route | **그 route로 들어갈 때** | `beforeEnter` |
| **컴포넌트 가드** | 컴포넌트 `<script setup>` | **그 컴포넌트**에서 | `onBeforeRouteLeave`, `onBeforeRouteUpdate` |

### 반환값으로 이동 제어

| 반환값 | 결과 |
|---|---|
| 아무것도 안 함 / `undefined` / `true` | 그대로 이동 |
| `false` | 이동 **취소** |
| `{ name: 'login' }` | 그 위치로 **리디렉션** |

- 예전 방식인 세 번째 인자 `next()`도 쓸 수 있지만, **`return`을 쓰는 방식이 공식 권장**이다. `next`를 쓴다면 모든 경우에 **정확히 한 번** 호출해야 한다 (안 부르면 이동이 멈춤).

### ① 전역 가드: 로그인 확인

```javascript
// router/index.js — export default router 위에
router.beforeEach((to, from) => {
  const isLoggedIn = false   // 나중에는 Django 응답 / 저장된 토큰으로 판단

  if (!isLoggedIn && to.name !== 'login') {
    return { name: 'login' }          // 로그인 안 했으면 로그인 페이지로
  }
  if (isLoggedIn && to.name === 'login') {
    return { name: 'home' }           // 이미 로그인했으면 로그인 페이지 막기
  }
})
```

- `to`: 가려는 곳, `from`: 지금 있는 곳
- `to.name !== 'login'` 조건이 없으면 로그인 페이지로 보내는 것도 다시 막혀서 **무한 리디렉션**이 된다.

### ② 라우트 가드: 관리자만

```javascript
{
  path: '/admin',
  name: 'admin',
  component: () => import('@/views/AdminView.vue'),
  beforeEnter: (to, from) => {
    const role = 'user'
    if (role !== 'admin') {
      return { name: 'home' }
    }
  },
},
```

- `beforeEnter`도 `beforeEach`처럼 **`return`으로 제어할 수 있다.**
- **다른 route에서 들어올 때만** 실행된다. 같은 route 안에서 params·query만 바뀔 때(`/products/1` → `/products/2`)는 실행되지 않는다.

### ③ 컴포넌트 가드

```javascript
import { onBeforeRouteLeave, onBeforeRouteUpdate } from 'vue-router'

// 페이지를 떠나기 직전 — 작성 중인 글 보호
onBeforeRouteLeave((to, from) => {
  const ok = window.confirm('작성 중인 내용이 사라집니다. 나가시겠어요?')
  if (!ok) return false               // 취소 → 머무름
})

// 같은 컴포넌트에서 params만 바뀔 때 (/products/1 → /products/2)
onBeforeRouteUpdate((to, from) => {
  productId.value = to.params.id
})
```

### 실행 순서
```
전역 beforeEach → 라우트 beforeEnter → (컴포넌트 표시)
떠날 때: onBeforeRouteLeave 먼저
```

---

## 헷갈렸던 점 / 기억할 것
- `RouterLink`는 이동 링크, `RouterView`는 컴포넌트가 들어갈 자리.
- name으로 이동할 때는 `:to="{ name: '...' }"` — `:` 필수.
- `useRoute`는 현재 위치(params), `useRouter`는 이동(push).
- params만 바뀌면 컴포넌트를 재사용한다 → `watch(() => route.params.id, ...)`, `onBeforeRouteUpdate`, 또는 `computed`.
- children의 path는 `/` 없이. 부모 라우트 컴포넌트에 `<RouterView />`가 하나 더 필요.
- 라우트 부모·자식과 컴포넌트 부모·자식은 다른 개념.
- 가드는 `return false`(취소), `return { name }`(리디렉션). `next`를 쓰면 반드시 한 번 호출.
- 동적 import로 지연 로딩하는 페이지를 위에서 또 import하면 지연 로딩이 안 된다.
- 라우트 `name`은 **겹치면 안 된다.**
