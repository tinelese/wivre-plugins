const copy = {
  en: {
    title: "Request diagnostics",
    hint: "Complete a request and refresh to see timing and token counts. Request and response bodies are omitted.",
    empty: "No completed requests yet.",
    refresh: "Refresh",
    clear: "Clear log",
    cleared: "Log cleared",
    loading: "Loading…",
    channel: "Channel",
    model: "Model",
    credential: "Credential",
    completed: "Request completed",
    tokens: "tokens",
    stream: "streaming",
  },
  zh: {
    title: "请求诊断",
    hint: "完成一次请求后刷新，即可查看耗时和用量。这里不会记录请求或响应正文。",
    empty: "还没有已完成的请求。",
    refresh: "刷新",
    clear: "清空记录",
    cleared: "记录已清空",
    loading: "加载中…",
    channel: "渠道",
    model: "模型",
    credential: "凭证",
    completed: "请求已完成",
    tokens: "个词元",
    stream: "流式",
  },
  ja: {
    title: "リクエスト診断",
    hint: "リクエスト完了後に更新すると、所要時間とトークン数を確認できます。リクエストとレスポンスの本文は記録しません。",
    empty: "完了したリクエストはまだありません。",
    refresh: "更新",
    clear: "ログを消去",
    cleared: "ログを消去しました",
    loading: "読み込み中…",
    channel: "チャネル",
    model: "モデル",
    credential: "認証情報",
    completed: "リクエスト完了",
    tokens: "トークン",
    stream: "ストリーミング",
  },
  ko: {
    title: "요청 진단",
    hint: "요청이 완료된 후 새로 고치면 소요 시간과 토큰 수가 표시됩니다. 요청 및 응답 본문은 기록하지 않습니다.",
    empty: "완료된 요청이 없습니다.",
    refresh: "새로 고침",
    clear: "로그 지우기",
    cleared: "로그를 지웠습니다",
    loading: "불러오는 중…",
    channel: "채널",
    model: "모델",
    credential: "인증 정보",
    completed: "요청 완료",
    tokens: "토큰",
    stream: "스트리밍",
  },
  ru: {
    title: "Диагностика запросов",
    hint: "Обновите список после завершения запроса, чтобы увидеть время выполнения и число токенов. Тела запросов и ответов не сохраняются.",
    empty: "Завершённых запросов пока нет.",
    refresh: "Обновить",
    clear: "Очистить журнал",
    cleared: "Журнал очищен",
    loading: "Загрузка…",
    channel: "Канал",
    model: "Модель",
    credential: "Ключ",
    completed: "Запрос завершён",
    tokens: "токенов",
    stream: "потоковый режим",
  },
  es: {
    title: "Diagnóstico de solicitudes",
    hint: "Actualiza la lista tras completar una solicitud para ver la duración y el número de tokens. Se omiten los cuerpos de las solicitudes y respuestas.",
    empty: "Aún no hay solicitudes completadas.",
    refresh: "Actualizar",
    clear: "Borrar registro",
    cleared: "Registro borrado",
    loading: "Cargando…",
    channel: "Canal",
    model: "Modelo",
    credential: "Credencial",
    completed: "Solicitud completada",
    tokens: "tokens",
    stream: "transmisión continua",
  },
  fr: {
    title: "Diagnostic des requêtes",
    hint: "Actualisez la liste après une requête pour voir la durée et le nombre de jetons. Le contenu des requêtes et des réponses est exclu.",
    empty: "Aucune requête terminée pour le moment.",
    refresh: "Actualiser",
    clear: "Effacer le journal",
    cleared: "Journal effacé",
    loading: "Chargement…",
    channel: "Canal",
    model: "Modèle",
    credential: "Identifiant",
    completed: "Requête terminée",
    tokens: "jetons",
    stream: "diffusion en continu",
  },
};

export function copyFor(locale) {
  const language = String(locale || "").toLowerCase().split("-")[0];
  return Object.hasOwn(copy, language) ? copy[language] : copy.en;
}

// Keep the persistent record format compatible with earlier installations.
export function localizedDetail(record, text) {
  const detail = String(record.detail || "");
  if (record.type !== "request.completed") return detail;
  return detail.split(" · ").map((part) => {
    if (part === "stream") return text.stream;
    return part.replace(/ tokens$/, " " + text.tokens);
  }).join(" · ");
}

export function keepFrom(config) {
  const value = config && typeof config.keep === "number" ? config.keep : 20;
  if (!Number.isInteger(value) || value < 1) {
    return 20;
  }
  return Math.min(value, 50);
}

export function parseRecord(value) {
  try {
    const parsed = JSON.parse(value);
    if (!parsed || typeof parsed !== "object") {
      return null;
    }
    return parsed;
  } catch {
    return null;
  }
}

export function formatWhen(value, locale) {
  const date = new Date(value);
  if (Number.isNaN(date.getTime())) {
    return value || "";
  }
  return new Intl.DateTimeFormat(locale || "en", {
    month: "short",
    day: "numeric",
    hour: "2-digit",
    minute: "2-digit",
    second: "2-digit",
  }).format(date);
}
