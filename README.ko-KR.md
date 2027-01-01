# Wivre 플러그인 마켓

[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja-JP.md) · **한국어** · [Русский](README.ru-RU.md) · [Español](README.es-ES.md) · [Français](README.fr-FR.md)

[플러그인 만들기](docs/develop.ko-KR.md) · [카탈로그 배포](docs/registry.ko-KR.md) · [기여 방법](CONTRIBUTING.ko-KR.md) · [문제 신고](https://github.com/tinelese/wivre-plugins/issues/new?template=04-ko-KR.yml) · [Wivre](https://github.com/tinelese/wivre)

각 릴리스의 소스를 확인하고 Wivre에 플러그인을 설치하거나 예제를 바탕으로 서명된 카탈로그를 직접 배포할 수 있습니다. **오프라인 설치는 Wivre에서 시작하세요.** 기본 카탈로그는 GitHub 연결 없이 작동하며 게이트웨이 버전에 따라 포함된 항목이 다릅니다.

## 플러그인 선택

| 플러그인 | 기능 및 접근 범위 | 소스 | 패키지 |
| --- | --- | --- | --- |
| DeepSeek | 서비스 주소와 모델을 미리 채웁니다. API 키는 사용자가 채널에서 입력합니다. | [wivre.deepseek 1.1.1](plugins/wivre.deepseek/1.1.1/) | [`.wivplug`](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.deepseek-1.1.1.wivplug) |
| 할당량 개요 | `read_channels`로 보고된 가용 상태와 초기화 시각을 표시합니다. 보고되지 않은 값은 알 수 없음으로 남깁니다. | [wivre.quota 1.0.1](plugins/wivre.quota/1.0.1/) | [`.wivplug`](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.quota-1.0.1.wivplug) |
| 장애 조치 알림 | `webhook`으로 설정한 대상에 채널 ID를 보냅니다. `target`을 비우면 알림이 중지됩니다. | [wivre.alerts 1.0.1](plugins/wivre.alerts/1.0.1/) | [`.wivplug`](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.alerts-1.0.1.wivplug) |
| 요청 진단 | 소요 시간, 토큰 수, 마스킹된 인증 정보의 식별자를 플러그인 저장소에 보관합니다. 기본 보관 목표는 20건이며 1~50건으로 설정할 수 있습니다. | [wivre.diagnostics 1.0.1](plugins/wivre.diagnostics/1.0.1/) | [`.wivplug`](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.diagnostics-1.0.1.wivplug) |

**플러그인 → 플러그인 마켓**에서 버전을 고르고 배포자, 해시, 요청 권한을 확인한 후 **설치**를 누릅니다. **설치됨**에서 설정을 확인하고 활성화하세요. DeepSeek 프리셋을 사용하려면 채널 추가 화면에서 **DeepSeek**를 선택하고 저장하기 전에 공급자 문서의 모델 ID와 대조합니다.

## 온라인 카탈로그 연결

`.wivplug`를 지원하는 게이트웨이에서 처음 설치하기 전에 이후 업데이트에 사용할 소스를 정하세요. 소유자로 마켓의 **소스 관리 → 소스 추가**를 엽니다. `wivre-online` 같은 고유 ID, 표시 이름, 아래 URL과 공개 키를 입력하세요. 신뢰할 수 있는 별도 경로로 공개 키를 확인한 뒤 **확인 후 저장**을 선택합니다.

| 설정 | 값 |
| --- | --- |
| 색인 URL | `https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/registry.json` |
| Ed25519 공개 키 | `eso5rn4JYggiG7O9cxfJvG/rLU8LIlpOjjMFEq5DaCc` |
| 디코딩한 공개 키의 SHA-256 | `cabc95ed1df3b3d60fc384da8f814fa208024ef1b7649c88cff577408183f7ad` |

[서명된 색인](packages/registry.json) · [별도 서명](packages/registry.json.sig) · [공개 키](packages/registry.pub) · [검증 코드](scripts/verify.py)

Wivre는 색인의 서명과 만료일을 확인한 다음 선택한 패키지의 SHA-256을 대조합니다. [수동 업로드](docs/develop.ko-KR.md) 전에는 신뢰할 수 있는 해시로 파일을 확인하세요. 수동 설치와 카탈로그 설치는 서로 다른 소스로 취급합니다. 소스 ID, URL, 키를 변경하면 기존 설치를 업데이트하지 못할 수 있습니다. 소스를 변경하기 전에 설치를 유지한 채 [게이트웨이를 백업](https://github.com/tinelese/wivre/blob/main/RECOVERY.md)하세요.

## 개발 및 유지 관리

- [프리셋 만들기](docs/develop.ko-KR.md)에서는 매니페스트 하나로 요청을 보내지 않고도 결과를 확인할 수 있습니다.
- [카탈로그 배포](docs/registry.ko-KR.md)에서는 별도 테스트 게이트웨이에서 업데이트와 롤백을 실습합니다.
- `plugins/<id>/<version>/`에 [소스를 제출](CONTRIBUTING.ko-KR.md)합니다. [배포 디렉터리](packages/)에는 서명된 카탈로그와 버전별로 고정된 패키지가 있습니다.
- [이전 릴리스](legacy/)에는 `.axplugin` 패키지 5개와 원래 서명된 색인이 보존되어 있습니다. 이전 URL은 과거의 디렉터리 구조를 가리키므로 출처 확인 및 복구에 사용하세요.

이 예제에는 Wivre와 AxonHub의 작업이 포함되어 있습니다. [LICENSE](LICENSE)와 [NOTICE](NOTICE)를 확인하세요. 보안 문제는 [비공개 신고 절차](https://github.com/tinelese/wivre/blob/main/SECURITY.md)를 따르세요.
