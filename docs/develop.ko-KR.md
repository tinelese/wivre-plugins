# 공급자 프리셋 만들기

[English](develop.md) · [简体中文](develop.zh-CN.md) · [日本語](develop.ja-JP.md) · **한국어** · [Русский](develop.ru-RU.md) · [Español](develop.es-ES.md) · [Français](develop.fr-FR.md)

[카탈로그](../README.ko-KR.md) · [배포 및 업데이트](registry.ko-KR.md) · [기여 방법](../CONTRIBUTING.ko-KR.md)

프리셋을 선택하면 새 채널의 프로토콜, 서비스 주소, 모델 목록이 자동으로 채워집니다. 이 예제는 JSON 파일 하나만 사용합니다. 자바스크립트나 인증 정보 없이, 요청을 보내지 않고도 결과를 확인할 수 있습니다.

## 1. 프로젝트 만들기

[Wivre 릴리스](https://github.com/tinelese/wivre/releases)에서 테스트 게이트웨이와 호환되는 CLI를 내려받아 SHA-256을 확인하세요. `wivre-plugin`을 PATH에 추가하고 도움말에 `.wivplug`가 표시되는지 확인한 다음 빈 작업 디렉터리에서 실행합니다.

```sh
wivre-plugin init ./sample example.provider
```

생성된 `sample/manifest.json`의 내용을 아래와 비교하세요. 실습에서는 예제 URL을 그대로 사용합니다.

```json
{
  "schemaVersion": 1,
  "id": "example.provider",
  "name": "My provider",
  "version": "1.0.0",
  "axonhubVersion": "^1.0.0",
  "pluginApiVersion": 1,
  "providers": [
    {
      "id": "default",
      "name": "My provider",
      "protocol": "openai",
      "baseURL": "https://example.invalid/v1",
      "models": ["example-model"]
    }
  ]
}
```

배포하기 전에 소문자로 된 단어를 점으로 구분해 고유한 ID를 정하고 이후 버전에서도 유지하세요. `axonhubVersion`은 게이트웨이 기본 버전의 호환 범위이고 `pluginApiVersion`은 플러그인 API 버전입니다. 실제 서비스에 연결할 때는 공급자 문서의 HTTPS 주소와 모델 ID를 정확히 입력하고 `openai` 또는 `anthropic` 프로토콜을 선택하세요. 인증 정보는 사용자가 채널에서 입력합니다.

## 2. 검사 및 패키징

```sh
wivre-plugin validate ./sample
wivre-plugin test ./sample
wivre-plugin pack ./sample ./example.provider-1.0.0.wivplug
```

`validate`와 `test`는 모두 게이트웨이 파서로 플러그인을 불러옵니다. 신뢰하는 코드에서만 실행하세요. `wivre-plugin dev ./sample`은 편집 중에 검사를 반복합니다. 파서는 선언, 리소스, 내보낸 함수를 검사합니다. 실제 동작은 Wivre에서 따로 확인하세요.

`pack`은 새 파일을 만들고 ID, 버전, SHA-256을 출력합니다. 내려받은 패키지를 확인할 때는 `SHA256`을 신뢰할 수 있는 별도 경로에서 확인한 64자리 소문자 16진수 값으로 바꾸세요.

```sh
wivre-plugin verify ./example.provider-1.0.0.wivplug SHA256
```

## 3. 결과 확인

1. 일회용 테스트 게이트웨이에 소유자로 로그인합니다. **플러그인 → 패키지 업로드**에서 파일을 선택하고 권한을 확인한 다음 설치 목록에서 활성화하세요.
2. 채널 추가 화면에서 **My provider**를 선택합니다. `openai`, `https://example.invalid/v1`, `example-model`이 표시되는지 확인하고 인증 정보를 입력하거나 요청을 보내기 전에 취소하세요.
3. 플러그인을 비활성화한 후 선택 화면을 다시 열면 프리셋이 사라집니다. 기존 채널에 저장한 값은 유지됩니다. 수동 설치 기록과 충돌하지 않도록 [카탈로그 업데이트 실습](registry.ko-KR.md)은 다른 게이트웨이에서 진행하세요.

## 기능 추가

[할당량 화면](../plugins/wivre.quota/1.0.1/)은 `read_channels` 권한을 사용합니다. [진단 로그](../plugins/wivre.diagnostics/1.0.1/)는 보관 건수를 제한하고 [장애 조치 알림](../plugins/wivre.alerts/1.0.1/)은 중복 이벤트를 모아 웹훅으로 보냅니다. 진입점은 `plugin.js`, 공통 모듈은 `lib/`, 화면 리소스는 `ui/`에 둡니다. 필요한 권한과 네트워크 대상만 요청하세요.

파일 수는 최대 200개입니다. 패키지와 개별 파일은 각각 5 MiB, 압축 해제 후 합계는 20 MiB, 루트의 `plugin.js`는 1 MiB까지 허용됩니다. 구형 게이트웨이가 이전 형식을 요구하면 호환 CLI에서 `wivre-plugin pack-legacy ./sample ./example.provider-1.0.0.axplugin`을 실행하세요.

## 필요할 때 비공개로 전송하기

검토자에게 미리 보기 버전을 보낼 때는 저장소 밖에 별도 암호 파일을 만들고 소유자만 읽을 수 있도록 유지하세요. 암호화한 패키지와 다른 경로로 전달합니다. 카탈로그 서명 키를 암호로 사용하지 마세요.

```sh
wivre-plugin passgen ../review.passphrase
wivre-plugin seal ./example.provider-1.0.0.wivplug ./review.sealed.wivplug ../review.passphrase
```

`SEALED_SHA256`을 `seal`에서 출력하고 별도 경로로 확인한 해시로 바꾸세요. 수신자는 암호화한 사본을 확인하고 복호화한 뒤 복원된 파일의 해시를 `pack` 출력과 비교합니다. 복호화된 파일만 설치하거나 배포할 수 있습니다. 같은 ID와 버전으로 두 가지 형식을 배포하지 마세요.

```sh
wivre-plugin verify ./review.sealed.wivplug SEALED_SHA256 ../review.passphrase
wivre-plugin unseal ./review.sealed.wivplug ./review.wivplug ../review.passphrase
```

[훅, 화면 및 권한](https://github.com/tinelese/wivre/blob/main/docs/ko/sdk.md) · [공급자 할당량](https://github.com/tinelese/wivre/blob/main/docs/ko/quota.md) · [API 참조(영어)](https://github.com/tinelese/wivre/blob/main/docs/en/development/plugins.md)
