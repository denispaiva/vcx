import assert from "node:assert/strict";
import path from "node:path";
import test from "node:test";
import { fileURLToPath, pathToFileURL } from "node:url";

import { findBrowser, startBrowserSession } from "./browser_session.mjs";

const HERE = path.dirname(fileURLToPath(import.meta.url));
const REPOSITORY_ROOT = path.resolve(HERE, "../../..");
const MATRIX_URL = pathToFileURL(path.join(REPOSITORY_ROOT, "docs/exports/tooling-matrix.html")).href;
const REPOSITORY_URL = pathToFileURL(`${REPOSITORY_ROOT}${path.sep}`).href;
const BROWSER_PATH = findBrowser(process.env);

async function withMatrix(run) {
  const session = await startBrowserSession({ browserPath: BROWSER_PATH, url: MATRIX_URL, timeoutMs: 8_000 });
  try {
    await run(session);
  } finally {
    await session.close();
  }
}

async function waitFor(session, expression, timeoutMs = 2_000) {
  const deadline = Date.now() + timeoutMs;
  while (Date.now() < deadline) {
    const value = await session.evaluate(expression);
    if (value) return value;
    await new Promise(resolve => setTimeout(resolve, 25));
  }
  throw new Error(`La condición no se cumplió en ${timeoutMs} ms: ${expression}`);
}

test("switches between the decision and catalogue views", { concurrency: false }, async () => {
  await withMatrix(async session => {
    const initial = await session.evaluate(`(() => ({
      decisions: document.querySelector('[data-view="decisions"]').getAttribute('aria-pressed'),
      catalogue: document.querySelector('[data-view="catalogue"]').getAttribute('aria-pressed')
    }))()`);
    assert.deepEqual(initial, { decisions: "true", catalogue: "false" });

    const catalogue = await session.evaluate(`(() => {
      document.querySelector('[data-view="catalogue"]').click();
      return {
        decisions: document.querySelector('[data-view="decisions"]').getAttribute('aria-pressed'),
        catalogue: document.querySelector('[data-view="catalogue"]').getAttribute('aria-pressed'),
        groups: document.querySelectorAll('#homes section.home').length
      };
    })()`);
    assert.equal(catalogue.decisions, "false");
    assert.equal(catalogue.catalogue, "true");
    assert.ok(catalogue.groups > 0);
  });
});

test("keeps rejected admission separate from vigency", { concurrency: false }, async () => {
  await withMatrix(async session => {
    const result = await session.evaluate(`(() => {
      document.querySelector('[data-view="catalogue"]').click();
      const rejected = [...document.querySelectorAll('#admitbar button')].find(button => button.textContent.includes('Rechazada'));
      rejected.click();
      const activeRejected = [...document.querySelectorAll('#admitbar button')].find(button => button.textContent.includes('Rechazada'));
      return {
        label: activeRejected.textContent.trim(),
        pressed: activeRejected.getAttribute('aria-pressed'),
        visible: document.querySelectorAll('#homes button.tile').length,
        activeVigency: document.querySelectorAll('#revbar button[aria-pressed="true"]').length
      };
    })()`);
    assert.match(result.label, /Rechazada · 10/u);
    assert.equal(result.pressed, "true");
    assert.equal(result.visible, 10);
    assert.equal(result.activeVigency, 0);
  });
});

test("isolates every item represented by the unevaluated metric", { concurrency: false }, async () => {
  await withMatrix(async session => {
    const result = await session.evaluate(`(() => {
      const metric = [...document.querySelectorAll('#summary button.metric')].find(button => button.textContent.includes('Sin evaluación'));
      const declared = Number(metric.querySelector('b').textContent);
      metric.click();
      const names = [...document.querySelectorAll('#decisions button.tile .name')].map(node => node.textContent.trim());
      const active = [...document.querySelectorAll('#summary button.metric')].find(button => button.textContent.includes('Sin evaluación'));
      return { declared, pressed: active.getAttribute('aria-pressed'), count: names.length, unique: new Set(names).size };
    })()`);
    assert.equal(result.declared, 31);
    assert.equal(result.pressed, "true");
    assert.equal(result.count, 31);
    assert.equal(result.unique, 31);
  });
});

test("shows rejected evaluation data without inventing vigency", { concurrency: false }, async () => {
  await withMatrix(async session => {
    const result = await session.evaluate(`(() => {
      document.querySelector('[data-view="catalogue"]').click();
      const target = DATA.items.find(item => item.eval?.status === 'rejected' && item.name === item.id);
      const tile = [...document.querySelectorAll('#homes button.tile')].find(button => button.querySelector('.name')?.textContent.trim() === target.name);
      tile.click();
      return {
        open: document.querySelector('#dlg').open,
        text: document.querySelector('#dlg-sub .evalbox').textContent.replace(/\\s+/g, ' ').trim()
      };
    })()`);
    assert.equal(result.open, true);
    for (const label of ["Decisión", "Rechazada", "Decidida", "Puntaje", "Riesgo", "Confianza", "Fuente"]) {
      assert.match(result.text, new RegExp(label, "u"));
    }
    assert.doesNotMatch(result.text, /Vigencia/u);
  });
});

test("distinguishes an unevaluated tool from a non-evaluable capability", { concurrency: false }, async () => {
  await withMatrix(async session => {
    const result = await session.evaluate(`(() => {
      document.querySelector('[data-view="catalogue"]').click();
      const clickItem = target => {
        const tile = [...document.querySelectorAll('#homes button.tile')].find(button => button.querySelector('.name')?.textContent.trim() === target.name);
        tile.click();
      };
      const unevaluated = DATA.items.find(item => item.eval === null && item.name === item.id);
      clickItem(unevaluated);
      const unevaluatedText = document.querySelector('#dlg-sub .evalbox')?.textContent.replace(/\\s+/g, ' ').trim();
      document.querySelector('#dlg-close').click();
      const capability = DATA.items.find(item => item.kind.startsWith('Capacidad') && !Object.hasOwn(item, 'eval'));
      clickItem(capability);
      return {
        unevaluatedText,
        capabilityHasEvaluation: Boolean(document.querySelector('#dlg-sub .evalbox'))
      };
    })()`);
    assert.match(result.unevaluatedText, /Sin evaluación registrada/u);
    assert.equal(result.capabilityHasEvaluation, false);
  });
});

test("focuses and clears search with keyboard shortcuts", { concurrency: false }, async () => {
  await withMatrix(async session => {
    await session.press("/");
    assert.equal(await session.evaluate("document.activeElement?.id"), "q");
    await session.press("x");
    await waitFor(session, "document.querySelector('#q').value === 'x' && document.querySelector('#qinfo').textContent.includes('resultado')");
    await session.press("Escape");
    assert.equal(await session.evaluate("document.querySelector('#q').value"), "");
  });
});

test("renders only repository-contained or HTTPS evidence links", { concurrency: false }, async () => {
  await withMatrix(async session => {
    const links = await session.evaluate(`(() => {
      document.querySelector('[data-view="catalogue"]').click();
      const target = DATA.items.find(item => item.evidence?.some(link => link.external));
      const tile = [...document.querySelectorAll('#homes button.tile')].find(button => button.querySelector('.name')?.textContent.trim() === target.name);
      tile.click();
      return [...document.querySelectorAll('#dlg a')].map(anchor => ({ href: anchor.href, rel: anchor.rel }));
    })()`);
    assert.ok(links.length > 0);
    assert.ok(links.some(link => link.href.startsWith("https:")));
    for (const link of links) {
      if (link.href.startsWith("https:")) assert.match(link.rel, /(?:^|\s)noopener(?:\s|$)/u);
      else assert.ok(link.href.startsWith(REPOSITORY_URL), `Enlace fuera del repositorio: ${link.href}`);
    }
  });
});
