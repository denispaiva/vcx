import assert from "node:assert/strict";
import { EventEmitter } from "node:events";
import { chmod, mkdir, mkdtemp, readFile, readdir, rm, writeFile } from "node:fs/promises";
import os from "node:os";
import path from "node:path";
import test from "node:test";
import { pathToFileURL } from "node:url";

import { findBrowser, startBrowserSession, terminateProcess } from "./browser_session.mjs";

const INSTALLED_BROWSER = findBrowser(process.env);

test("findBrowser accepts an explicit executable path", () => {
  assert.equal(findBrowser({ TOOLING_MATRIX_BROWSER: INSTALLED_BROWSER }), INSTALLED_BROWSER);
});

test("findBrowser rejects an invalid explicit path with an actionable diagnostic", () => {
  assert.throws(
    () => findBrowser({ TOOLING_MATRIX_BROWSER: "/missing/chromium" }),
    /TOOLING_MATRIX_BROWSER.*no existe/u,
  );
});

test("findBrowser rejects an executable directory", () => {
  assert.throws(
    () => findBrowser({ TOOLING_MATRIX_BROWSER: os.tmpdir() }),
    /TOOLING_MATRIX_BROWSER.*no existe/u,
  );
});

test("terminateProcess handles an exit emitted synchronously by SIGTERM", async () => {
  class SynchronousExitProcess extends EventEmitter {
    exitCode = null;
    signalCode = null;
    pid = 42;

    kill(signal) {
      this.signalCode = signal;
      this.emit("exit", null, signal);
      return true;
    }
  }

  const child = new SynchronousExitProcess();
  let deadline;
  try {
    await assert.doesNotReject(
      Promise.race([
        terminateProcess(child),
        new Promise((_, reject) => {
          deadline = setTimeout(() => reject(new Error("terminateProcess quedó pendiente")), 1_200);
        }),
      ]),
    );
  } finally {
    clearTimeout(deadline);
  }
  assert.equal(child.signalCode, "SIGTERM");
});

test("startBrowserSession opens a file URL, evaluates the page, and closes idempotently", async () => {
  const fixtureDir = await mkdtemp(path.join(os.tmpdir(), "vcx-browser-session-fixture-"));
  const fixture = path.join(fixtureDir, "fixture.html");
  await writeFile(fixture, "<!doctype html><title>fixture</title><main>ready</main>\n");
  const session = await startBrowserSession({
    browserPath: INSTALLED_BROWSER,
    url: pathToFileURL(fixture).href,
    timeoutMs: 8_000,
  });

  try {
    assert.equal(await session.evaluate("document.readyState"), "complete");
    assert.equal(await session.evaluate("document.querySelector('main').textContent"), "ready");
  } finally {
    await session.close();
    await session.close();
    await rm(fixtureDir, { recursive: true, force: true });
  }
});

test("startBrowserSession reports spawn errors and removes its temporary profile", async () => {
  const fixtureDir = await mkdtemp(path.join(os.tmpdir(), "vcx-browser-session-fixture-"));
  const invalidBrowser = path.join(fixtureDir, "invalid-browser");
  const profileRoot = path.join(fixtureDir, "profiles");
  await writeFile(invalidBrowser, "not an executable image\n");
  await chmod(invalidBrowser, 0o755);
  await mkdir(profileRoot);

  try {
    await assert.rejects(
      startBrowserSession({ browserPath: invalidBrowser, url: pathToFileURL(invalidBrowser).href, timeoutMs: 500, profileRoot }),
      /TOOLING_MATRIX_BROWSER/u,
    );
    assert.deepEqual(await readdir(profileRoot), []);
  } finally {
    await rm(fixtureDir, { recursive: true, force: true });
  }
});

test("startBrowserSession times out a live browser and removes process and profile", async () => {
  const fixtureDir = await mkdtemp(path.join(os.tmpdir(), "vcx-browser-session-fixture-"));
  const profileRoot = path.join(fixtureDir, "profiles");
  const pidFile = path.join(fixtureDir, "fake-browser.pid");
  const fakeBrowser = path.join(fixtureDir, "fake-browser.mjs");
  await mkdir(profileRoot);
  await writeFile(fakeBrowser, `#!/usr/bin/env node
import { writeFileSync } from "node:fs";
writeFileSync(${JSON.stringify(pidFile)}, String(process.pid));
process.on("SIGTERM", () => process.exit(0));
setInterval(() => {}, 1000);
`);
  await chmod(fakeBrowser, 0o755);

  try {
    await assert.rejects(
      startBrowserSession({ browserPath: fakeBrowser, url: pathToFileURL(fakeBrowser).href, timeoutMs: 2_000, profileRoot }),
      /no publicó DevToolsActivePort/u,
    );
    const pid = Number(await readFile(pidFile, "utf8"));
    assert.throws(() => process.kill(pid, 0), error => error.code === "ESRCH");
    assert.deepEqual(await readdir(profileRoot), []);
  } finally {
    await rm(fixtureDir, { recursive: true, force: true });
  }
});

test("evaluate rejects when a CDP request exceeds the session timeout", { timeout: 4_000 }, async () => {
  const fixtureDir = await mkdtemp(path.join(os.tmpdir(), "vcx-browser-session-fixture-"));
  const fixture = path.join(fixtureDir, "fixture.html");
  await writeFile(fixture, "<!doctype html><title>fixture</title>\n");
  const session = await startBrowserSession({
    browserPath: INSTALLED_BROWSER,
    url: pathToFileURL(fixture).href,
    timeoutMs: 8_000,
    requestTimeoutMs: 300,
  });
  const evaluation = session.evaluate("new Promise(() => {})");

  try {
    await assert.rejects(
      Promise.race([
        evaluation,
        new Promise((_, reject) => setTimeout(() => reject(new Error("límite externo agotado")), 800)),
      ]),
      /CDP Runtime\.evaluate no respondió en 300 ms/u,
    );
  } finally {
    await session.close();
    await evaluation.catch(() => {});
    await rm(fixtureDir, { recursive: true, force: true });
  }
});
