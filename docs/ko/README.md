<h1 align="center"><img src="https://raw.githubusercontent.com/tinelese/wivre/main/frontend/public/wivre-mark.png" width="46" align="center" alt=""> Wivre Plugins</h1>

<p align="center">Wivre 플러그인 4종의 소스 코드와 서명된 카탈로그입니다.</p>
<p align="center"><a href="../../README.md">English</a> · <a href="../zh/README.md">简体中文</a> · <a href="../ja/README.md">日本語</a> · <strong>한국어</strong> · <a href="../ru/README.md">Русский</a> · <a href="../es/README.md">Español</a> · <a href="../fr/README.md">Français</a></p>
<p align="center"><a href="develop.md">플러그인 개발</a> &nbsp;·&nbsp; <a href="registry.md">카탈로그 배포</a> &nbsp;·&nbsp; <a href="contributing.md">기여하기</a> &nbsp;·&nbsp; <a href="https://github.com/tinelese/wivre-plugins/issues/new?template=04-ko-KR.yml">문제 신고</a></p>

---

플러그인 마켓에서 권한을 확인한 뒤 설치하세요. 설치된 플러그인 목록에서 설정을 마치고 활성화하세요.

> 아래 `.wivplug` 패키지는 **Beta 31** 이상에서 사용할 수 있습니다. **Beta 30**에서는 내장 마켓에서 설치하세요.

| 플러그인 | 기능 및 권한 | 패키지 |
| --- | --- | --- |
| [DeepSeek](../../plugins/wivre.deepseek/2.1.0/) | 주소와 모델 목록을 채웁니다. API 키는 채널에서 직접 추가하세요. | [2.1.0](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.deepseek-2.1.0.wivplug) |
| [할당량](../../plugins/wivre.quota/2.0.0/) | `read_channels` 권한으로 최신 보고서를 읽습니다. 보고되지 않은 잔액은 알 수 없음으로 표시합니다. | [2.0.0](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.quota-2.0.0.wivplug) |
| [장애 알림](../../plugins/wivre.alerts/2.0.0/) | 장애 조치가 발생하면 설정한 `webhook` 으로 알립니다. | [2.0.0](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.alerts-2.0.0.wivplug) |
| [요청 진단](../../plugins/wivre.diagnostics/2.0.0/) | 기본적으로 최근 20건의 처리 시간, 토큰 수, 마스킹된 키 라벨을 보관합니다. | [2.0.0](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.diagnostics-2.0.0.wivplug) |

<details>
<summary><strong>서명된 카탈로그 확인</strong></summary>

설치 전에 게시자를 확인하고 같은 출처에서 업데이트하세요. 키나 URL이 예고 없이 바뀐 경우 기존 설치를 유지하고 게시자에게 문의하세요.

[인덱스](../../packages/registry.json) · [서명](../../packages/registry.json.sig) · [공개 키](../../packages/registry.pub) · [검증 코드](../../scripts/verify.py)

```text
https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/registry.json
Ed25519   eso5rn4JYggiG7O9cxfJvG/rLU8LIlpOjjMFEq5DaCc
SHA-256   cabc95ed1df3b3d60fc384da8f814fa208024ef1b7649c88cff577408183f7ad
```

</details>

---

[Wivre](https://github.com/tinelese/wivre) · [보안 신고](https://github.com/tinelese/wivre/security/policy) · [LICENSE](../../LICENSE) · [NOTICE](../../NOTICE) · 감사의 글 [AxonHub](https://github.com/looplj/axonhub)
