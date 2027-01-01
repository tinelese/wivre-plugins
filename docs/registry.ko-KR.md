# 서명된 카탈로그 배포하기

[English](registry.md) · [简体中文](registry.zh-CN.md) · [日本語](registry.ja-JP.md) · **한국어** · [Русский](registry.ru-RU.md) · [Español](registry.es-ES.md) · [Français](registry.fr-FR.md)

[카탈로그](../README.ko-KR.md) · [예제 만들기](develop.ko-KR.md) · [검토 절차](../CONTRIBUTING.ko-KR.md)

Wivre는 정적 색인, 별도 서명, 선택한 패키지를 HTTPS로 가져옵니다. 자체 도메인에서도 제공할 수 있습니다. 이 저장소의 배포 디렉터리는 [packages/](../packages/)입니다. 아래 실습에서는 별도의 테스트 사이트와 직접 만든 키를 사용합니다.

## 1. 첫 릴리스에 서명하기

먼저 [공급자 프리셋 실습](develop.ko-KR.md)을 마치세요. `https://plugins.example.org/catalog`를 실제 배포할 HTTPS 디렉터리로 바꿉니다. 소스 트리와 웹 공개 디렉터리 밖에 키를 보관하고 처음 한 번만 생성하세요. `registry.key`의 읽기 권한을 제한하고 갱신에 필요한 백업을 안전하게 보관합니다.

```sh
wivre-plugin keygen ../catalog-keys
wivre-plugin publish ./release-1 https://plugins.example.org/catalog \
  ../catalog-keys/registry.key ./example.provider-1.0.0.wivplug
```

`publish`는 **새 로컬 디렉터리**를 만듭니다. 업로드는 수행하지 않습니다. 매번 아직 없는 출력 경로를 지정하세요. 일반 `.wivplug` 파일을 배포합니다. 비공개 전송을 위해 암호화한 파일은 게시하거나 설치하기 전에 복호화해야 합니다.

| 파일 | 배포할 내용 |
| --- | --- |
| `*.wivplug` | ID와 버전별로 내용이 고정된 패키지 |
| `registry.json` | 패키지 URL, SHA-256, 호환 범위, `expires`가 들어 있는 원본 색인 |
| `registry.json.sig` | 색인의 원본 바이트에 대한 Ed25519 서명 |
| `registry.pub` | 패딩 없는 Base64 공개 키. 신뢰할 수 있는 별도 경로로도 공유하세요 |

패키지를 먼저 올리고 색인과 서명을 함께 교체하세요. 같은 HTTPS 호스트에서 인증 정보, 쿼리, 프래그먼트, 리디렉션이 없는 직접 경로를 사용합니다. JSON이나 줄바꿈을 자동 변환하는 기능을 끄고 게이트웨이 네트워크에서 접근할 수 있는지 확인하세요. 이전에 배포한 패키지 URL은 유지합니다.

## 2. 소스 추가

소유자로 **플러그인 → 플러그인 마켓 → 소스 관리 → 소스 추가**를 엽니다. `team` 같은 고정 소문자 ID, 표시 이름, 전체 `registry.json` URL과 별도 경로에서 확인한 공개 키를 입력한 다음 **확인 후 저장**을 선택하세요. 기본 오프라인 카탈로그와 함께 사용할 수 있습니다. 서버에서 소스를 관리하면 이 화면은 읽기 전용입니다.

서버에서 관리하려면 아래 배열의 URL과 `PUBLIC_KEY`를 각각 실제 주소와 `registry.pub` 내용으로 바꾼 뒤 `WIVRE_PLUGIN_MARKETS`에 설정하세요. 명시한 목록이 기본 카탈로그를 대체합니다. 최대 16개까지 지원하며 `[]`로 지정하면 마켓을 비활성화합니다.

```json
[
  {
    "id": "team",
    "name": "Team",
    "indexURL": "https://plugins.example.org/catalog/registry.json",
    "verificationKey": "PUBLIC_KEY"
  }
]
```

환경 변수를 변경한 뒤 게이트웨이를 다시 시작합니다. Wivre Compose에서는 프로젝트의 `.env`에 JSON을 한 줄로 넣고 값 전체를 작은따옴표로 감싼 다음 서비스를 다시 만듭니다.

```sh
docker compose up -d --wait wivre
```

## 3. 롤백 실습

1. 이 ID를 수동으로 업로드한 적 없는 다른 게이트웨이에서 카탈로그를 통해 `1.0.0`을 설치하고 활성화합니다. 채널 추가 화면에서 **My provider**를 선택하고 모델이 하나인지 확인한 뒤 취소합니다. 데이터베이스와 플러그인 데이터를 포함해 [게이트웨이를 백업](https://github.com/tinelese/wivre/blob/main/RECOVERY.md)하세요.
2. `sample/manifest.json`의 버전을 `1.1.0`으로 바꾸고 `models`에 `example-model-2`를 추가하세요. 기존 ID, 첫 모델, 원본 패키지는 유지하고 원래 키로 두 버전이 담긴 색인에 서명합니다.

```sh
wivre-plugin pack ./sample ./example.provider-1.1.0.wivplug
wivre-plugin publish ./release-2 https://plugins.example.org/catalog \
  ../catalog-keys/registry.key \
  ./example.provider-1.0.0.wivplug ./example.provider-1.1.0.wivplug
```

3. 새 디렉터리를 배포하고 새로 고칩니다. 정상적으로 받은 색인은 최대 5분간 캐시됩니다. 소스, 해시, 권한을 확인하고 업데이트하세요. 채널 화면에서 확인한 뒤 다시 `1.0.0`을 선택합니다. 요청을 보내지 않고도 모델 수가 **1 → 2 → 1**로 변하는 것을 확인할 수 있습니다.
4. `expires` 전에 같은 키로 전체 패키지 목록을 다시 배포하세요. 변경된 패키지에는 새 버전을 부여합니다. 다운그레이드해도 데이터 이전이나 이미 전송한 웹훅은 취소되지 않습니다. 플러그인을 제거하면 키-값 데이터가 삭제됩니다.

## 문제 해결

- **서명이 거부되면** 색인과 서명이 한 쌍인지, 공개 키가 맞는지, 서버가 제공하는 바이트가 원본과 같은지 확인하세요.
- **버전이 보이지 않으면** 게이트웨이 시각, 만료일, 호환 범위, URL과 패키지 해시를 확인하세요.
- **소스가 충돌하면** 설치를 유지한 채 소스 ID, URL, 공개 키, 최초 설치 방식을 비교하세요. [이전 스냅샷](../legacy/)에는 과거 패키지의 정보가 보존되어 있습니다. 서명된 URL은 이전 디렉터리 구조를 가리킵니다.
