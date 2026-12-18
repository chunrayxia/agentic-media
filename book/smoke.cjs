// Run with Playwright and a local server serving docs/.
const { chromium } = require("playwright");
const assert = require("node:assert/strict");
(async () => {
  const browser = await chromium.launch({
    executablePath: process.env.CHROMIUM_PATH,
  });
  try {
    for (const width of [1360, 390, 320]) {
      const p = await browser.newPage({ viewport: { width, height: 844 } });
      p.setDefaultTimeout(4000);
      const errors = [];
      p.on("pageerror", (e) => errors.push(e.message));
      await p.goto(process.env.BOOK_URL || "http://127.0.0.1:8311/");
      const click = (s) => p.locator(s).click();
      const read = (s) => p.locator(s).innerText();
      const fit = async () =>
        assert.equal(
          await p.evaluate(
            () => document.documentElement.scrollWidth <= innerWidth,
          ),
          true,
        );
      for (const zh of [false, true]) {
        if (zh) await click("#language");
        const views = new Set();
        for (const reader of ["general", "engineer", "parent", "student"]) {
          await click('[data-reader="' + reader + '"]');
          const text = await read("#reading");
          assert.ok(text.includes("A027") && text.includes("A028"));
          views.add(text);
          await fit();
        }
        assert.equal(views.size, 4);
        await click("#reading [data-open=A027]");
        assert.match(await read("dialog"), /A027/);
        await click("#detail [data-open=A028]");
        assert.match(await read("#panelTitle"), zh ? /归谁/ : /Who gets/);
        await click("#back");
        await click("#detail [data-open=evidence]");
        assert.match(await read("dialog"), /qualification-001/i);
        await click("#detail section:first-of-type [data-open=source]");
        assert.match(await read("#detail"), /author-note-001/);
        assert.match(await read("#detail"), /DEMO:/);
        await p.keyboard.press("Escape");
        await click("#atoms");
        assert.equal(await p.locator("#detail section").count(), 2);
        await click(".close");
        await click("#evidence");
        assert.match(await read("#detail"), /argument-001/i);
        await click(".close");
        await click(".suggest button:nth-child(2)");
        assert.match(await read("#reply"), /A027/);
        await p.fill("#question", zh ? "生产率提高" : "productivity");
        await p.press("#question", "Enter");
        assert.match(await read("#reply"), /A028/);
        await p.fill("#question", "<img src=x onerror=alert(1)> Neptune");
        await click(".send");
        assert.equal(await p.locator("#reply img").count(), 0);
        assert.match(await read("#reply"), zh ? /本章只/ : /only covers/);
        await click("#clear");
        await fit();
      }
      assert.deepEqual(errors, []);
      console.log(width, "OK");
      await p.close();
    }
  } finally {
    await browser.close();
  }
})().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
