# Wivre 플러그인 카탈로그에 기여하기

[English](CONTRIBUTING.md) · [简体中文](CONTRIBUTING.zh-CN.md) · [日本語](CONTRIBUTING.ja-JP.md) · **한국어** · [Русский](CONTRIBUTING.ru-RU.md) · [Español](CONTRIBUTING.es-ES.md) · [Français](CONTRIBUTING.fr-FR.md)

[카탈로그](README.ko-KR.md) · [개발 안내](docs/develop.ko-KR.md) · [배포 안내](docs/registry.ko-KR.md) · [이슈 작성](https://github.com/tinelese/wivre-plugins/issues/new?template=04-ko-KR.yml)

## 기여 방법

- **문제 신고**에는 플러그인 ID와 버전, 게이트웨이 버전, 설치 소스, 최소 재현 단계와 예상 결과를 적어 주세요. 가상 데이터를 사용하고 화면 캡처와 로그에서 인증 정보와 비공개 요청을 삭제하세요. 보안 문제는 [Wivre 비공개 신고 절차](https://github.com/tinelese/wivre/blob/main/SECURITY.md)를 따릅니다.
- **안내서와 번역 개선**은 해당 언어 파일에서 진행하세요. 명령어, JSON 필드 이름, 플러그인 ID는 모든 언어에서 동일하게 유지합니다. 절차가 달라지면 다른 언어에도 반영하거나 아직 반영하지 못한 부분을 풀 리퀘스트에 적어 주세요.
- **새 플러그인 제안**에는 구체적인 사용 사례, 최소 권한과 게이트웨이 밖으로 전송하는 데이터를 설명합니다. 관련 이슈가 있으면 링크를 첨부하세요.

## 검토용 소스 제출

1. `plugins/<id>/<version>/` 디렉터리를 새로 만듭니다. 점으로 구분한 소문자 ID를 유지하고 시맨틱 버전 규칙에 따라 새 버전을 부여합니다. 기존 배포 버전은 그대로 보존합니다. `manifest.json`, 필요한 경우 `plugin.js`와 가져오는 모듈, `ui/` 리소스를 포함합니다. 설명은 버전 디렉터리의 `README.md`에 작성할 수 있습니다.
2. 작성자, 원본 출처, 리비전, 라이선스, 변경 사항을 명시하세요. 호환 범위, 권한, 네트워크 대상, 데이터 보관 방식, 비활성화 방법을 설명하고 필수 저작자 표시를 유지합니다. [LICENSE](LICENSE)와 [NOTICE](NOTICE)를 참고하세요.
3. 격리된 게이트웨이에서 설치, 정상 동작, 권한 거부, 오류 처리와 롤백을 확인하는 방법을 적습니다. 업데이트는 같은 소스에서 설치한 환경에서 진행합니다. 되돌릴 수 없는 데이터 이전 또는 외부 영향을 명시하고 필요한 경우 민감한 정보를 제거한 증빙을 첨부하세요.
4. 소스와 문서로 풀 리퀘스트를 작성하세요. `packages/`와 `legacy/`는 그대로 두고 키, 비공개 설정, 의존성 캐시, 백업, 임시 압축 파일은 제외합니다.

## 배포 과정

[카탈로그 CI](.github/workflows/catalog.yml)는 후보 버전의 메타데이터를 검사하고 서명된 패키지와 소스를 대조합니다. 플러그인을 실행하지 않으므로 실제 동작은 별도로 확인합니다. 검토자는 코드, 권한, 업데이트 기록을 확인합니다. 관리자는 검토된 버전을 패키징하고 검토 작업 외부에서 [카탈로그 전체에 서명](docs/registry.ko-KR.md)한 뒤 생성된 파일을 그대로 `packages/`에 게시합니다. [Wivre](https://github.com/tinelese/wivre)에 포함된 오프라인 사본은 해당 리비전과 해시를 기록하며 별도로 업데이트합니다.
