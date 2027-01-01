export function onEvent(ctx, event) {
  const target = (ctx.config.target || "").trim();
  const channel = event.subject && event.subject.channel;
  if (!channel || !target) return;
  // Coalesce bursts without retaining any request or credential data.
  if (ctx.counter.add("notice." + channel.id, 60) !== 1) return;
  ctx.webhook.send(target, {message: "Wivre · channel " + channel.id + " failed over"});
}
