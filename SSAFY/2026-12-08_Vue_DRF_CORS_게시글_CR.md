# 2026-12-08 TIL — Vue with DRF: CORS, 게시글 목록·상세·작성

> Vue Day8 복습. 지금까지 따로 써 본 Vue(화면)와 DRF(JSON API)를 연결했다.
> Vue에서 axios로 DRF 서버에 요청을 보내다가 만난 CORS 에러를 해결하고, 게시글 목록·상세 조회(R)와 작성(C)을 만들었다.

## 오늘 배운 것
- DRF 서버 준비: 목록·생성 / 상세 API
- Vue 프로젝트 구성: store, view, component 나누기
- store의 action에서 axios로 목록 받아오기, `onMounted`에서 호출
- CORS: 출처(origin), 브라우저가 막는 이유, `django-cors-headers` 설정
- 상세 조회: 동적 경로 + `route.params.id` + `v-if`
- 게시글 작성: `v-model.trim`, `@submit.prevent`, POST 후 `router.push`

---

## 1. 전체 구조

| | 서버 | 주소 | 역할 |
|---|---|---|---|
| **back** | Django + DRF | `http://127.0.0.1:8000` | DB에 저장하고 JSON으로 응답 |
| **front** | Vue (Vite) | `http://localhost:5173` | 화면을 그리고 axios로 요청 |

- 터미널 두 개에서 **두 서버를 동시에** 켜 두고 작업한다. (`runserver`, `npm run dev`)
- 흐름: Vue 화면 → axios 요청 → DRF가 JSON 응답 → store/ref에 넣음 → 화면이 다시 그려짐

---

## 2. DRF 서버 준비

11/22 DRF 정리와 같은 모양이다. 예제는 메모(Note) API로 만들었다.

```bash
python -m venv venv
source venv/bin/activate          # Mac. Windows(Git Bash)는 venv/Scripts/activate
pip install "django==5.2.*" djangorestframework django-cors-headers
pip freeze > requirements.txt
```

- Django 버전을 수업 버전(5.2)으로 고정한다. 그냥 설치하면 6.x가 깔린다.
- 로그인은 다음 시간에 하지만 `AUTH_USER_MODEL = 'accounts.User'`는 **첫 migrate 전에** 미리 해 둔다. 나중에 바꾸면 DB를 다 지워야 한다.

```python
# notes/models.py
class Note(models.Model):
    title = models.CharField(max_length=100)
    body = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
```

```python
# notes/serializers.py
class NoteListSerializer(serializers.ModelSerializer):   # 목록: 필요한 필드만
    class Meta:
        model = Note
        fields = ('id', 'title', 'body')


class NoteSerializer(serializers.ModelSerializer):       # 상세·생성: 전체 필드
    class Meta:
        model = Note
        fields = '__all__'
```

```python
# notes/views.py
@api_view(['GET', 'POST'])
def note_list(request):
    if request.method == 'GET':
        notes = Note.objects.all()
        serializer = NoteListSerializer(notes, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = NoteSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)


@api_view(['GET'])
def note_detail(request, note_pk):
    note = get_object_or_404(Note, pk=note_pk)
    serializer = NoteSerializer(note)
    return Response(serializer.data)
```

```python
# my_api/urls.py
path('api/v1/', include('notes.urls')),

# notes/urls.py
path('notes/', views.note_list),
path('notes/<int:note_pk>/', views.note_detail),
```

| 요청 | 주소 | 뷰 |
|---|---|---|
| 목록 조회 | `GET /api/v1/notes/` | `note_list` |
| 작성 | `POST /api/v1/notes/` | `note_list` |
| 상세 조회 | `GET /api/v1/notes/1/` | `note_detail` |

- ⚠️ 목록은 `get_list_or_404` 대신 `Note.objects.all()`을 쓴다. 글이 하나도 없을 때 `get_list_or_404`는 **404 에러**를 주지만, 목록 API는 **빈 배열 `[]`과 200**을 주는 게 맞다.
- 테스트 데이터는 `앱/fixtures/` 폴더에 json을 넣고 `python manage.py loaddata notes.json`

---

## 3. Vue 프로젝트 구성

```bash
npm create vue@latest     # Router, Pinia 선택
cd front
npm install
npm install axios
```

```
src/
├─ components/
│   ├─ NoteList.vue        ← 목록 (store에서 꺼내 v-for)
│   └─ NoteListItem.vue    ← 메모 하나 (props로 받음)
├─ stores/
│   └─ notes.js            ← 메모 목록 state + 요청 action
└─ views/
    ├─ NoteView.vue        ← 목록 페이지
    ├─ NoteDetailView.vue  ← 상세 페이지
    └─ NoteCreateView.vue  ← 작성 페이지
```

- 화면부터 만들 때는 store에 **가짜 데이터**를 넣고 확인한 뒤, 나중에 서버 데이터로 바꾼다.
- 여러 페이지가 쓰는 메모 목록은 store, 한 페이지에서만 쓰는 값(상세 메모, 입력값)은 그 컴포넌트의 `ref`에 둔다.

---

## 4. 목록 받아오기: store action + onMounted

```javascript
// stores/notes.js
import { ref } from 'vue'
import { defineStore } from 'pinia'
import axios from 'axios'

export const useNoteStore = defineStore('notes', () => {
  const notes = ref([])                       // 서버에서 받아서 채운다
  const API_URL = 'http://127.0.0.1:8000'     // 여러 곳에서 쓰는 서버 주소

  const getNotes = function () {
    axios({
      method: 'get',
      url: `${API_URL}/api/v1/notes/`,
    })
      .then((res) => {
        notes.value = res.data
      })
      .catch((err) => console.log(err))
  }

  return { notes, API_URL, getNotes }
})
```

```vue
<!-- views/NoteView.vue -->
<script setup>
import { onMounted } from 'vue'
import { RouterLink } from 'vue-router'
import { useNoteStore } from '@/stores/notes'
import NoteList from '@/components/NoteList.vue'

const store = useNoteStore()

onMounted(() => {
  store.getNotes()        // 페이지가 화면에 붙자마자 목록 요청
})
</script>

<template>
  <h1>메모</h1>
  <RouterLink :to="{ name: 'note-create' }">[새 메모]</RouterLink>
  <NoteList />
</template>
```

- `.then`은 성공했을 때, `.catch`는 실패했을 때 실행된다. (11/23 비동기 정리)
- `notes.value = res.data`만 바꾸면 `NoteList`, `NoteListItem` 코드는 그대로인데 **화면이 알아서 다시 그려진다.** (store 반응성)
- 목록 페이지에 들어올 때마다 `onMounted`에서 다시 요청하므로, 글을 쓰고 돌아오면 새 글이 보인다.

---

## 5. CORS ⭐

처음 요청하면 콘솔에 빨간 에러가 뜬다.

```
Access to XMLHttpRequest at 'http://127.0.0.1:8000/api/v1/notes/' from origin 'http://localhost:5173'
has been blocked by CORS policy: No 'Access-Control-Allow-Origin' header is present ...
```

### 출처(origin) = 프로토콜 + 호스트 + 포트

| | 프로토콜 | 호스트 | 포트 |
|---|---|---|---|
| Vue | http | localhost | 5173 |
| DRF | http | 127.0.0.1 | 8000 |

- 셋 중 **하나라도 다르면 다른 출처**다. `localhost`와 `127.0.0.1`도 서로 다른 출처로 본다.
- 브라우저는 다른 출처에서 온 응답을 **기본적으로 막는다** (동일 출처 정책). 내가 들어간 아무 사이트가 내가 로그인해 둔 다른 사이트의 정보를 몰래 읽어 가지 못하게 하려는 것이다.
- **CORS**(Cross-Origin Resource Sharing): 서버가 응답에 "이 출처는 읽어도 된다"는 허가(`Access-Control-Allow-Origin` 헤더)를 붙이면 브라우저가 통과시켜 주는 규칙.

| | 누가 | 무엇을 |
|---|---|---|
| 막는 쪽 | **브라우저** | 허가 헤더가 없는 다른 출처 응답을 JS에 넘겨주지 않음 |
| 허가하는 쪽 | **서버(Django)** | 응답에 허가 헤더를 붙임 |
| Vue | 할 일 없음 | 설정은 전부 Django에서 |

- ⚠️ 에러가 나도 Django 터미널에는 `GET /api/v1/notes/ 200`이 찍힌다. **요청은 서버에 도착했고 응답도 왔는데, 브라우저가 JS에 넘겨주지 않은 것**이다.
- 그래서 브라우저가 아닌 Postman이나 터미널 요청에는 CORS가 적용되지 않는다.

### Django 설정

```python
# my_api/settings.py
INSTALLED_APPS = [
    ...
    'rest_framework',
    'corsheaders',
]

MIDDLEWARE = [
    ...
    'corsheaders.middleware.CorsMiddleware',          # CommonMiddleware보다 위에
    'django.middleware.common.CommonMiddleware',
    ...
]

CORS_ALLOWED_ORIGINS = [                              # 허가해 줄 Vue 주소 목록
    'http://127.0.0.1:5173',
    'http://localhost:5173',
]
```

- `CorsMiddleware`는 응답에 헤더를 붙여야 하므로 **`CommonMiddleware`보다 위에** 둔다.
- 주소 끝에 `/`를 붙이지 않는다. `'http://localhost:5173/'`로 쓰면 서버를 켤 때 `corsheaders.E014` 에러가 난다.
- `CORS_ALLOW_ALL_ORIGINS = True`로 전부 열 수도 있지만, 배포할 때는 필요한 주소만 적는다.

---

## 6. 상세 조회: 동적 경로 + v-if

```javascript
// router/index.js
{ path: '/', name: 'notes', component: NoteView },
{ path: '/notes/:id', name: 'note-detail', component: NoteDetailView },
{ path: '/create', name: 'note-create', component: NoteCreateView },
```

```vue
<!-- components/NoteListItem.vue -->
<RouterLink :to="{ name: 'note-detail', params: { id: note.id } }">[상세]</RouterLink>
```

```vue
<!-- views/NoteDetailView.vue -->
<script setup>
import axios from 'axios'
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { useNoteStore } from '@/stores/notes'

const store = useNoteStore()
const route = useRoute()
const note = ref(null)                // 이 페이지에서만 쓰니까 store가 아니라 ref

onMounted(() => {
  axios({
    method: 'get',
    url: `${store.API_URL}/api/v1/notes/${route.params.id}/`,
  })
    .then((res) => {
      note.value = res.data
    })
    .catch((err) => console.log(err))
})
</script>

<template>
  <h1>메모 상세</h1>
  <div v-if="note">
    <p>번호: {{ note.id }}</p>
    <p>제목: {{ note.title }}</p>
    <p>내용: {{ note.body }}</p>
    <p>작성: {{ note.created_at }} / 수정: {{ note.updated_at }}</p>
  </div>
</template>
```

- `route.params.id`로 URL의 번호를 꺼내 상세 API에 요청한다. (12/03 Router 정리의 `useRoute`)
- ⚠️ `v-if="note"`가 없으면, 응답이 오기 전 `note`가 `null`인 순간에 `note.id`를 읽다가 **에러**가 난다. 데이터가 도착한 뒤에만 그리게 한다.
- `created_at`은 `2026-12-08T21:43:42.915477+09:00` 같은 ISO 문자열로 온다. 보기 좋게 바꾸려면 `new Date(note.created_at).toLocaleString()`.

---

## 7. 메모 작성: POST 후 목록으로 이동

```vue
<!-- views/NoteCreateView.vue -->
<script setup>
import axios from 'axios'
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useNoteStore } from '@/stores/notes'

const store = useNoteStore()
const router = useRouter()
const title = ref('')
const body = ref('')

const createNote = function () {
  axios({
    method: 'post',
    url: `${store.API_URL}/api/v1/notes/`,
    data: {
      title: title.value,
      body: body.value,
    },
  })
    .then(() => {
      router.push({ name: 'notes' })
    })
    .catch((err) => console.log(err))
}
</script>

<template>
  <h1>새 메모</h1>
  <form @submit.prevent="createNote">
    <label for="title">제목: </label>
    <input type="text" id="title" v-model.trim="title"><br>
    <label for="body">내용: </label>
    <textarea id="body" v-model.trim="body"></textarea><br>
    <input type="submit">
  </form>
</template>
```

| 코드 | 역할 |
|---|---|
| `v-model.trim` | 입력값을 `ref`에 바로 넣고, 앞뒤 공백을 지운다 |
| `@submit.prevent` | form 제출 시 **페이지 새로고침을 막는다** (`event.preventDefault()`) |
| `method: 'post'` + `data` | 보낼 내용은 `data`에 담는다 → DRF의 `request.data` |
| `router.push({ name: 'notes' })` | 저장에 성공하면 목록으로 이동 |

- 입력값은 문자열이니 `ref('')`로 시작하는 게 자연스럽다. 다만 비워서 제출하면 어느 쪽이든 **400**이다.

| 비우고 제출 | DRF 응답 |
|---|---|
| `ref(null)` | 400 `이 필드는 null일 수 없습니다.` |
| `ref('')` | 400 `이 필드는 blank일 수 없습니다.` |

- 빈 제출을 막으려면 `<input required>`를 쓰거나 `createNote` 안에서 먼저 확인한다. 실패하면 `err.response.data`에 필드별 에러 메시지가 들어 있으니 화면에 보여 주면 더 친절하다.

---

## 헷갈렸던 점 / 기억할 것
- 출처 = 프로토콜 + 호스트 + 포트. `localhost:5173`과 `127.0.0.1:8000`은 다른 출처.
- CORS는 **브라우저**가 막고, **서버**가 허가한다. 설정은 Django에서 (`django-cors-headers`).
- CORS 에러가 나도 서버는 요청을 받고 200을 보냈다. 브라우저가 응답을 JS에 안 넘겨준 것.
- `CorsMiddleware`는 `CommonMiddleware`보다 위. `CORS_ALLOWED_ORIGINS` 주소 끝에 `/` 없이.
- 목록 API는 `objects.all()`. `get_list_or_404`는 글이 없으면 404를 준다.
- 요청은 `onMounted`에서. 여러 페이지가 쓰는 데이터는 store, 한 페이지만 쓰는 데이터는 `ref`.
- 비동기 데이터를 그릴 때는 `v-if`로 도착을 기다린다.
- form은 `@submit.prevent`로 새로고침을 막는다. 비워서 보내면 `null`이든 `''`이든 DRF가 400을 준다.
