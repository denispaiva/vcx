import { spawn } from "node:child_process";
import { accessSync, constants, existsSync } from "node:fs";
import { mkdtemp, readFile, rm } from "node:fs/promises";
import os from "node:os";
import path from "node:path";

const BROWSER_CANDIDATES = [
  "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
  "/usr/bin/brave-browser",
  "/usr/bin/google-chrome",
  "/usr/bin/chromium",
  "/usr/bin/chromium-browser",
];

const delay = milliseconds => new Promise(resolve => setTimeout(resolve, milliseconds));

function isExecutable(candidate) {
  try {
    accessSync(candidate, constants.X_OK);
    return true;
  } catch {
    return false;
  }
}

export function findBrowser(env = process.env) {
  const explicit = env.TOOLING_MATRIX_BROWSER;
  if (explicit) {
    if (isExecutable(explicit)) return explicit;
    throw new Error(`TOOLING_MATRIX_BROWSER no existe o no es ejecutable: ${explicit}`);
  }
  const detected = BROWSER_CANDIDATES.find(isExecutable);
  if (detected) return detected;
  throw new Error("No se encontró Brave, Chrome o Chromium. Define TOOLING_MATRIX_BROWSER con la ruta del ejecutable.");
}

async function waitForDevTools(profileDir, browser, timeoutMs) {
  const portFile = path.join(profileDir, "DevToolsActivePort");
  const deadline = Date.now() + timeoutMs;
  while (Date.now() < deadline) {
    if (browser.exitCode !== null) {
      throw new Error(`Chromium terminó antes de publicar DevToolsActivePort (código ${browser.exitCode}).`);
    }
    if (existsSync(portFile)) {
      const [port, browserPath] = (await readFile(portFile, "utf8")).trim().split("\n");
      if (port && browserPath) return { port: Number(port), browserPath };
    }
    await delay(25);
  }
  throw new Error(`Chromium no publicó DevToolsActivePort en ${timeoutMs} ms.`);
}

async function terminateProcess(browser) {
  if (browser.exitCode !== null) return;
  browser.kill("SIGTERM");
  await Promise.race([
    new Promise(resolve => browser.once("exit", resolve)),
    delay(1_000),
  ]);
  if (browser.exitCode === null) {
    browser.kill("SIGKILL");
    await new Promise(resolve => browser.once("exit", resolve));
  }
}

class CdpConnection {
  constructor(socket) {
    this.socket = socket;
    this.nextId = 1;
    this.pending = new Map();
    socket.addEventListener("message", event => {
      const message = JSON.parse(event.data);
      if (!message.id) return;
      const request = this.pending.get(message.id);
      if (!request) return;
      this.pending.delete(message.id);
      if (message.error) request.reject(new Error(`CDP ${message.error.code}: ${message.error.message}`));
      else request.resolve(message.result);
    });
    socket.addEventListener("close", () => {
      for (const request of this.pending.values()) request.reject(new Error("La conexión CDP se cerró."));
      this.pending.clear();
    });
  }

  async send(method, params = {}) {
    const id = this.nextId++;
    const result = new Promise((resolve, reject) => this.pending.set(id, { resolve, reject }));
    this.socket.send(JSON.stringify({ id, method, params }));
    return result;
  }

  close() {
    if (this.socket.readyState < WebSocket.CLOSING) this.socket.close();
  }
}

async function connect(url, timeoutMs) {
  const socket = new WebSocket(url);
  await new Promise((resolve, reject) => {
    const timer = setTimeout(() => reject(new Error(`No se pudo conectar a CDP en ${timeoutMs} ms.`)), timeoutMs);
    socket.addEventListener("open", () => {
      clearTimeout(timer);
      resolve();
    }, { once: true });
    socket.addEventListener("error", () => {
      clearTimeout(timer);
      reject(new Error("Falló la conexión WebSocket con CDP."));
    }, { once: true });
  });
  return new CdpConnection(socket);
}

async function waitUntilReady(connection, url, timeoutMs) {
  const deadline = Date.now() + timeoutMs;
  while (Date.now() < deadline) {
    const response = await connection.send("Runtime.evaluate", {
      expression: "({ readyState: document.readyState, href: location.href })",
      returnByValue: true,
    });
    if (response.result.value?.readyState === "complete" && response.result.value.href === url) return;
    await delay(25);
  }
  throw new Error(`La página ${url} no terminó de cargar en ${timeoutMs} ms.`);
}

export async function startBrowserSession({ browserPath = findBrowser(), url, timeoutMs = 10_000 }) {
  if (!url?.startsWith("file:")) throw new Error("La sesión de prueba solo admite URLs file:.");
  if (!isExecutable(browserPath)) throw new Error(`El navegador no existe o no es ejecutable: ${browserPath}`);

  const profileDir = await mkdtemp(path.join(os.tmpdir(), "vcx-tooling-matrix-browser-"));
  const browser = spawn(browserPath, [
    "--headless=new",
    "--no-first-run",
    "--no-default-browser-check",
    "--disable-background-networking",
    "--disable-component-update",
    "--disable-default-apps",
    "--disable-sync",
    "--metrics-recording-only",
    "--remote-debugging-port=0",
    `--user-data-dir=${profileDir}`,
    "about:blank",
  ], { stdio: "ignore" });
  let connection;
  let closed = false;

  try {
    const { port } = await waitForDevTools(profileDir, browser, timeoutMs);
    const response = await fetch(`http://127.0.0.1:${port}/json/new?about%3Ablank`, { method: "PUT" });
    if (!response.ok) throw new Error(`CDP no creó la pestaña: HTTP ${response.status}.`);
    const target = await response.json();
    connection = await connect(target.webSocketDebuggerUrl, timeoutMs);
    await connection.send("Runtime.enable");
    await connection.send("Page.enable");
    await connection.send("Page.navigate", { url });
    await waitUntilReady(connection, url, timeoutMs);
  } catch (error) {
    connection?.close();
    await terminateProcess(browser);
    await rm(profileDir, { recursive: true, force: true });
    throw error;
  }

  return {
    async evaluate(expression) {
      const response = await connection.send("Runtime.evaluate", {
        expression,
        awaitPromise: true,
        returnByValue: true,
      });
      if (response.exceptionDetails) {
        throw new Error(response.exceptionDetails.exception?.description || response.exceptionDetails.text);
      }
      return response.result.value;
    },

    async press(key) {
      await connection.send("Input.dispatchKeyEvent", { type: "keyDown", key, text: key.length === 1 ? key : undefined });
      await connection.send("Input.dispatchKeyEvent", { type: "keyUp", key });
    },

    async close() {
      if (closed) return;
      closed = true;
      connection.close();
      await terminateProcess(browser);
      await rm(profileDir, { recursive: true, force: true });
    },
  };
}
