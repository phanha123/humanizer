import { isIPv4 } from "node:net";

// Python reads stdout over a private pipe.
const client = await import("@opencode/client/service").catch(() => null);
if (!client) {
  process.exitCode = 2;
} else {
  const { Service } = client;
  // discover() returns undefined for failed probes, including rejected credentials.
  let authRejected = false;
  const fetch = globalThis.fetch;
  globalThis.fetch = async (input, options) => {
    const { protocol, hostname, username, password } = new URL(input);
    const loopback = hostname === "localhost" || hostname === "[::1]"
      || (isIPv4(hostname) && hostname.startsWith("127."));
    if (!loopback || !["http:", "https:"].includes(protocol) || username || password) {
      throw new Error("Expected a loopback OpenCode endpoint");
    }
    const response = await fetch(input, { ...options, redirect: "error" });
    authRejected = response.status === 401 || response.status === 403;
    return response;
  };
  const endpoint = await Service.discover();
  if (!endpoint && authRejected) {
    process.exitCode = 3;
  } else {
    process.stdout.write(JSON.stringify(endpoint ? {
      url: endpoint.url,
      headers: Service.headers(endpoint) ?? {},
    } : null));
  }
}
