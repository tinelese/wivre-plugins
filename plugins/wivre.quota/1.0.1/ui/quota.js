(async () => {
  const copy = {
    en: {
      title: "Quota overview",
      available: "Available",
      warning: "Warning",
      exhausted: "Exhausted",
      unknown: "Unknown",
      missing: "The provider has not reported a quota.",
      empty: "No channels yet.",
      reset: "Resets",
      more: "Load more",
      failed: "Could not load quota information.",
      retry: "Try again",
      loading: "Loading…",
    },
    zh: {
      title: "额度概览",
      available: "可用",
      warning: "预警",
      exhausted: "已耗尽",
      unknown: "未知",
      missing: "供应商暂未上报额度。",
      empty: "还没有渠道。",
      reset: "重置时间",
      more: "加载更多",
      failed: "无法加载额度信息。",
      retry: "重试",
      loading: "加载中…",
    },
    ja: {
      title: "利用枠の概要",
      available: "利用可能",
      warning: "残りわずか",
      exhausted: "上限に到達",
      unknown: "不明",
      missing: "プロバイダーから利用枠の情報が届いていません。",
      empty: "チャネルはまだありません。",
      reset: "リセット日時",
      more: "さらに読み込む",
      failed: "利用枠の情報を読み込めませんでした。",
      retry: "再試行",
      loading: "読み込み中…",
    },
    ko: {
      title: "할당량 개요",
      available: "사용 가능",
      warning: "주의",
      exhausted: "소진됨",
      unknown: "알 수 없음",
      missing: "공급자가 아직 할당량 정보를 제공하지 않았습니다.",
      empty: "채널이 없습니다.",
      reset: "초기화 시각",
      more: "더 보기",
      failed: "할당량 정보를 불러오지 못했습니다.",
      retry: "다시 시도",
      loading: "불러오는 중…",
    },
    ru: {
      title: "Обзор квот",
      available: "Доступно",
      warning: "Предупреждение",
      exhausted: "Квота исчерпана",
      unknown: "Неизвестно",
      missing: "Провайдер пока не передал данные о квоте.",
      empty: "Каналов пока нет.",
      reset: "Сброс квоты",
      more: "Загрузить ещё",
      failed: "Не удалось загрузить данные о квотах.",
      retry: "Повторить",
      loading: "Загрузка…",
    },
    es: {
      title: "Resumen de cuotas",
      available: "Disponible",
      warning: "Aviso",
      exhausted: "Agotada",
      unknown: "Desconocida",
      missing: "El proveedor aún no ha comunicado la cuota.",
      empty: "Aún no hay canales.",
      reset: "Se restablece el",
      more: "Cargar más",
      failed: "No se han podido cargar las cuotas.",
      retry: "Reintentar",
      loading: "Cargando…",
    },
    fr: {
      title: "Aperçu des quotas",
      available: "Disponible",
      warning: "Avertissement",
      exhausted: "Épuisé",
      unknown: "Inconnu",
      missing: "Le fournisseur n’a pas encore communiqué de quota.",
      empty: "Aucun canal pour le moment.",
      reset: "Réinitialisation le",
      more: "Charger la suite",
      failed: "Impossible de charger les quotas.",
      retry: "Réessayer",
      loading: "Chargement…",
    },
  };
  const rows = document.getElementById("rows");
  const more = document.getElementById("more");
  const status = document.getElementById("status");
  let locale = "en";
  try {
    const init = await window.axonhub.ready();
    locale = init.locale || "en";
  } catch {
    status.textContent = "The Wivre plugin bridge did not load.";
    return;
  }
  const language = locale.toLowerCase().split("-")[0];
  const text = Object.hasOwn(copy, language) ? copy[language] : copy.en;
  document.documentElement.lang = locale;
  document.title = text.title;
  let cursor = null;
  async function load() {
    more.disabled = true;
    status.textContent = text.loading;
    try {
      const result = await window.axonhub.graphql(
        "query Quotas($after: Cursor) { channels(first: 30, after: $after) { edges { node { name providerQuotaStatus { status nextResetAt } } } pageInfo { hasNextPage endCursor } } }",
        { after: cursor }
      );
      if (result.errors?.length) throw new Error(result.errors[0].message);
      const channels = result.data.channels;
      const page = document.createDocumentFragment();
      for (const { node } of channels.edges) {
        const item = document.createElement("article");
        const title = document.createElement("strong");
        const state = document.createElement("span");
        const quota = node.providerQuotaStatus;
        title.textContent = node.name;
        state.textContent = quota ? (text[quota.status] || text.unknown) : text.missing;
        item.append(title, state);
        if (quota?.nextResetAt) {
          const time = document.createElement("small");
          time.textContent = text.reset + " " + new Date(quota.nextResetAt).toLocaleString(locale);
          item.append(time);
        }
        page.append(item);
      }
      rows.append(page);
      status.textContent = rows.childElementCount ? "" : text.empty;
      cursor = channels.pageInfo.endCursor;
      more.textContent = text.more;
      more.hidden = !channels.pageInfo.hasNextPage;
    } catch {
      status.textContent = text.failed;
      more.textContent = text.retry;
      more.hidden = false;
    } finally {
      more.disabled = false;
    }
  }
  more.addEventListener("click", load);
  await load();
})();
