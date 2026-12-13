import { spawn } from "node:child_process";
import { accessSync, constants, existsSync, statSync } from "node:fs";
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

const removeProfile = profileDir => rm(profileDir, {
  recursive: true,
  force: true,
  maxRetries: 20,
  retryDelay: 50,
});

function isExecutable(candidate) {
  try {
    accessSync(candidate, constants.X_OK);
    return statSync(candidate).isFile();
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

async function waitForDevTools(profileDir, browser, timeoutMs, getSpawnError) {
  const portFile = path.join(profileDir, "DevToolsActivePort");
  const deadline = Date.now() + timeoutMs;
  while (Date.now() < deadline) {
    const spawnError = getSpawnError();
    if (spawnError) throw spawnError;
    if (browser.exitCode !== null || browser.signalCode !== null) {
      throw new Error(`Chromium terminó antes de publicar DevToolsActivePort (código ${browser.exitCode}, señal ${browser.signalCode}).`);
    }
    if (existsSync(portFile)) {
      const [port, browserPath] = (await readFile(portFile, "utf8")).trim().split("\n");
      if (port && browserPath) return { port: Number(port), browserPath };
    }
    await delay(25);
  }
  throw new Error(`Chromium no publicó DevToolsActivePort en ${timeoutMs} ms.`);
}

export async function terminateProcess(browser) {
  const hasExited = () => browser.exitCode !== null || browser.signalCode !== null;
  if (browser.pid === undefined || hasExited()) return;
  const exit = new Promise(resolve => browser.once("exit", resolve));
  const waitForExit = async timeoutMs => {
    let timer;
    try {
      return await Promise.race([
        exit.then(() => true),
        new Promise(resolve => {
          timer = setTimeout(() => resolve(false), timeoutMs);
        }),
      ]);
    } finally {
      clearTimeout(timer);
    }
  };

  browser.kill("SIGTERM");
  if (await waitForExit(1_000) || hasExited()) return;
  browser.kill("SIGKILL");
  if (await waitForExit(1_000) || hasExited()) return;
  throw new Error(`El proceso Chromium ${browser.pid} no terminó después de SIGKILL.`);
}

class CdpConnection {
  constructor(socket, timeoutMs) {
    this.socket = socket;
    this.timeoutMs = timeoutMs;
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

  async send(method, params = {}, timeoutMs = this.timeoutMs) {
    const id = this.nextId++;
    const result = new Promise((resolve, reject) => {
      const timer = setTimeout(() => {
        if (!this.pending.delete(id)) return;
        reject(new Error(`CDP ${method} no respondió en ${timeoutMs} ms.`));
      }, timeoutMs);
      this.pending.set(id, {
        resolve(value) {
          clearTimeout(timer);
          resolve(value);
        },
        reject(error) {
          clearTimeout(timer);
          reject(error);
        },
      });
    });
    try {
      this.socket.send(JSON.stringify({ id, method, params }));
    } catch (error) {
      this.pending.get(id)?.reject(error);
      this.pending.delete(id);
    }
    return result;
  }

  close() {
    if (this.socket.readyState < WebSocket.CLOSING) this.socket.close();
  }
}

async function connect(url, timeoutMs, requestTimeoutMs) {
  const socket = new WebSocket(url);
  await new Promise((resolve, reject) => {
    let settled = false;
    const finish = (callback, value) => {
      if (settled) return;
      settled = true;
      clearTimeout(timer);
      callback(value);
    };
    const timer = setTimeout(() => {
      socket.close();
      finish(reject, new Error(`No se pudo conectar a CDP en ${timeoutMs} ms.`));
    }, timeoutMs);
    socket.addEventListener("open", () => {
      finish(resolve);
    }, { once: true });
    socket.addEventListener("error", () => {
      socket.close();
      finish(reject, new Error("Falló la conexión WebSocket con CDP."));
    }, { once: true });
  });
  return new CdpConnection(socket, requestTimeoutMs);
}

async function waitUntilReady(connection, url, deadline) {
  while (Date.now() < deadline) {
    const remaining = Math.max(1, deadline - Date.now());
    const response = await connection.send("Runtime.evaluate", {
      expression: "({ readyState: document.readyState, href: location.href })",
      returnByValue: true,
    }, remaining);
    if (response.result.value?.readyState === "complete" && response.result.value.href === url) return;
    await delay(25);
  }
  throw new Error(`La página ${url} no terminó de cargar antes del límite de la sesión.`);
}

export async function startBrowserSession({
  browserPath = findBrowser(),
  url,
  timeoutMs = 10_000,
  requestTimeoutMs = timeoutMs,
  profileRoot = os.tmpdir(),
}) {
  if (!url?.startsWith("file:")) throw new Error("La sesión de prueba solo admite URLs file:.");
  if (!isExecutable(browserPath)) throw new Error(`El navegador no existe o no es ejecutable: ${browserPath}`);

  const profileDir = await mkdtemp(path.join(profileRoot, "vcx-tooling-matrix-browser-"));
  let browser;
  try {
    browser = spawn(browserPath, [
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
  } catch (error) {
    await removeProfile(profileDir);
    throw new Error(`No se pudo iniciar TOOLING_MATRIX_BROWSER (${browserPath}): ${error.message}`, { cause: error });
  }
  let spawnError;
  browser.once("error", error => {
    spawnError = new Error(`No se pudo iniciar TOOLING_MATRIX_BROWSER (${browserPath}): ${error.message}`);
  });
  let connection;
  let closed = false;
  const deadline = Date.now() + timeoutMs;
  const remaining = () => {
    const value = deadline - Date.now();
    if (value <= 0) throw new Error(`La sesión de navegador agotó su límite de ${timeoutMs} ms.`);
    return value;
  };

  try {
    const { port } = await waitForDevTools(profileDir, browser, remaining(), () => spawnError);
    const response = await fetch(`http://127.0.0.1:${port}/json/new?about%3Ablank`, {
      method: "PUT",
      signal: AbortSignal.timeout(remaining()),
    });
    if (!response.ok) throw new Error(`CDP no creó la pestaña: HTTP ${response.status}.`);
    const target = await response.json();
    connection = await connect(target.webSocketDebuggerUrl, remaining(), requestTimeoutMs);
    await connection.send("Runtime.enable", {}, remaining());
    await connection.send("Page.enable", {}, remaining());
    await connection.send("Page.navigate", { url }, remaining());
    await waitUntilReady(connection, url, deadline);
  } catch (error) {
    connection?.close();
    try {
      await terminateProcess(browser);
    } finally {
      await removeProfile(profileDir);
    }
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
      try {
        await terminateProcess(browser);
      } finally {
        await removeProfile(profileDir);
      }
    },
  };
}
