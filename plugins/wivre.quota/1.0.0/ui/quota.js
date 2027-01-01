(async () => {
  const rows = document.getElementById('rows');
  const more = document.getElementById('more');
  const init = await window.axonhub.ready();
  const zh = init.locale.startsWith('zh');
  document.documentElement.lang = init.locale;
  const missing = zh ? '上游暂未提供额度' : 'No quota reported by provider';
  const names = {available:'可用',warning:'预警',exhausted:'已耗尽',unknown:'未知'};
  let cursor = null;
  more.textContent = zh ? '载入更多' : 'Load more';
  async function load() {
    more.disabled = true;
    try {
      const result = await window.axonhub.graphql(
        'query Quotas($after: Cursor) { channels(first: 30, after: $after) { edges { node { name providerQuotaStatus { status nextResetAt } } } pageInfo { hasNextPage endCursor } } }',
        {after:cursor}
      );
      if (result.errors?.length) throw new Error(result.errors[0].message);
      const channels = result.data.channels;
      for (const {node} of channels.edges) {
        const item = document.createElement('article');
        const title = document.createElement('strong');
        const state = document.createElement('span');
        const quota = node.providerQuotaStatus;
        title.textContent = node.name;
        state.textContent = quota ? (zh ? names[quota.status] || quota.status : quota.status) : missing;
        item.append(title, state);
        if (quota?.nextResetAt) {
          const time = document.createElement('small');
          time.textContent = (zh ? '重置时间 ' : 'Resets ') + new Date(quota.nextResetAt).toLocaleString(init.locale);
          item.append(time);
        }
        rows.append(item);
      }
      if (!rows.childElementCount) rows.textContent = zh ? '还没有渠道' : 'No channels yet';
      cursor = channels.pageInfo.endCursor;
      more.hidden = !channels.pageInfo.hasNextPage;
    } catch (err) {
      const msg = document.createElement('p');
      msg.textContent = err.message;
      rows.append(msg);
    } finally { more.disabled = false; }
  }
  more.onclick = load;
  await load();
})();
