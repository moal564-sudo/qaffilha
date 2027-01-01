// Every page and picture is a plain file served as it is. Only the clip passes through here,
// because iPhones ask for video in pieces and will not play it otherwise.
export default {
  async fetch(request, env) {
    const whole = await env.ASSETS.fetch(new Request(request.url, { method: request.method }))
    const ask = /^bytes=(\d*)-(\d*)$/.exec(request.headers.get('range') ?? '')
    const headers = new Headers(whole.headers)
    headers.set('Accept-Ranges', 'bytes')
    headers.set('Cache-Control', 'public, max-age=604800')
    if (!ask || request.method !== 'GET' || whole.status !== 200 || (!ask[1] && !ask[2])) return new Response(whole.body, { status: whole.status, headers })
    const all = await whole.arrayBuffer(), size = all.byteLength
    const from = ask[1] ? Number(ask[1]) : Math.max(0, size - Number(ask[2]))
    const to = ask[1] && ask[2] ? Math.min(Number(ask[2]), size - 1) : size - 1
    if (from > to) return new Response(null, { status: 416, headers: { 'Content-Range': `bytes */${size}` } })
    headers.set('Content-Range', `bytes ${from}-${to}/${size}`)
    headers.set('Content-Length', String(to - from + 1))
    return new Response(all.slice(from, to + 1), { status: 206, headers })
  },
}
