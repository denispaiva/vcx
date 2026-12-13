import assert from "node:assert/strict";
import { mkdtemp, rm, writeFile } from "node:fs/promises";
import os from "node:os";
import path from "node:path";
import test from "node:test";
import { pathToFileURL } from "node:url";

import { findBrowser, startBrowserSession } from "./browser_session.mjs";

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
