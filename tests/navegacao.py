"""Testes locais e de CI. Nenhuma página externa ou conta é necessária."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
import os
import unittest

from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[1]


class Handler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


class TelecomQuest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        server = ThreadingHTTPServer(("127.0.0.1", 0), partial(Handler, directory=str(ROOT)))
        cls.addClassCleanup(server.server_close)
        Thread(target=server.serve_forever, daemon=True).start()
        cls.addClassCleanup(server.shutdown)
        cls.url = f"http://127.0.0.1:{server.server_port}/"
        playwright = sync_playwright().start()
        cls.addClassCleanup(playwright.stop)
        cls.browser = playwright.chromium.launch(
            executable_path=os.getenv("CHROMIUM_PATH"), args=["--mute-audio"])
        cls.addClassCleanup(cls.browser.close)

    def test_computador(self):
        self.verificar(False)

    def test_celular(self):
        self.verificar(True)

    def verificar(self, celular):
        tamanho = (390, 844) if celular else (1366, 768)
        page = self.browser.new_page(
            viewport=dict(zip(("width", "height"), tamanho)),
            has_touch=celular, is_mobile=celular, reduced_motion="reduce")
        self.addCleanup(page.close)
        page.set_default_timeout(10000)
        erros = []
        page.on("pageerror", lambda e: erros.append(str(e)))
        page.on("console", lambda msg: erros.append(msg.text) if msg.type == "error" else None)
        page.on("response", lambda r: erros.append(r.url) if r.status >= 400 else None)
        page.add_init_script("""
          localStorage.setItem('telecom-quest-sound','off');
          if (!localStorage.getItem('telecom-quest-esmeralda-v2'))
            localStorage.setItem('telecom-quest-esmeralda-v2', JSON.stringify({ver:4,mudo:true}));
        """)
        page.goto(self.url)
        self.assertTrue(page.evaluate("""() => document.documentElement.scrollWidth <= innerWidth &&
            document.images.length === 2 && Array.from(document.images).every(img => img.naturalWidth)"""))
        games = page.locator("nav a")
        expect(games).to_have_count(2)
        if celular:
            games.first.tap()
        else:
            page.keyboard.press("ArrowRight")
            expect(games.first).to_be_focused()
            page.keyboard.press("Enter")
        page.wait_for_url("**/green-leaf/index.html")
        page.locator("#splash").wait_for(state="detached")
        self.andar(page, celular, "player", ".dpad-btn.up")
        # Isola a conversa da distância entre a portaria e o diretor.
        page.evaluate("""() => {
          const npc = currentMap.interactables.find(o => o.id === 'portaria_guarda');
          player.x = npc.x + 3; player.y = npc.y + 36; updateProximity();
        }""")
        if celular:
            page.tap("#btn-action-a")
        else:
            page.keyboard.press("Space")
        expect(page.locator("#dialog-speaker")).to_contain_text("DIRETOR")
        for _ in range(20):
            if not page.evaluate("dialogState.active"):
                break
            if celular:
                page.tap("#dialog-hint")
            else:
                page.keyboard.press("Space")
        page.wait_for_function("Quest.state.directorMet && Quest.state.step === 1")
        page.reload()
        page.wait_for_function("Quest.state.directorMet && Quest.state.step === 1")
        page.goto(self.url)
        if celular:
            games.last.tap()
        else:
            page.keyboard.press("ArrowLeft")
            expect(games.last).to_be_focused()
            page.keyboard.press("Enter")
        page.wait_for_url("**/esmeralda/index.html")
        expect(page.locator("#prof")).to_be_hidden()
        acionar = page.tap if celular else page.click
        acionar("#comeca")
        page.wait_for_function("!!DLG")
        for _ in range(15):
            if not page.evaluate("!!DLG"):
                break
            if celular:
                page.tap("#btA")
            else:
                page.keyboard.press("Space")
        page.wait_for_function("!DLG && cena === 'mundo'")
        self.andar(page, celular, "EU", "#dpad .u")
        page.reload()
        expect(page.locator("#comeca")).to_have_text("Continuar")
        self.assertTrue(page.evaluate("JSON.parse(localStorage.getItem('telecom-quest-save-v1')).directorMet"))
        page.goto(self.url + "esmeralda/#professor")
        acionar("#prof")
        expect(page.locator("#prof")).to_have_attribute("aria-pressed", "true")
        acionar("#comeca")
        page.wait_for_function("cena === 'mundo'")
        # Abre e desenha cada fase, inclusive as rodadas das seis disciplinas de Geo.
        fases = page.evaluate("""async () => {
          const totais = {};
          for (const d of DISC) {
            const log = d.id === 'log', lista = log ? FASES : Geo.REG[d.id].F;
            if (!log) Geo.usa(d.id);
            for (const [i,fase] of lista.entries()) {
              if (log) { abrirPuz(i); desenhaPuz(0.02); }
              else for (let j=0; j<fase.rod.length; j++) {
                Geo.abre(i,j); Geo.desenha(0.02);
              }
              await new Promise(resolve => requestAnimationFrame(resolve));
              if (cena !== (log ? 'puz' : 'geo')) throw Error(d.id+' '+i);
            }
            totais[d.id] = lista.length;
          }
          return totais;
        }""")
        self.assertEqual(fases, dict(log=8, fun=9, int=11, ga=8, des=10, mat=9, ext=5))
        self.assertEqual(erros, [])

    def andar(self, page, celular, ator, seletor):
        y = page.evaluate(f"{ator}.y")
        if celular:
            botao = page.locator(seletor)
            expect(botao).to_be_in_viewport()
            r = botao.bounding_box()
            cdp = page.context.new_cdp_session(page)
            ponto = {"x": r["x"] + r["width"]/2, "y": r["y"] + r["height"]/2}
            cdp.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": [ponto]})
        else:
            page.keyboard.down("ArrowUp")
        page.wait_for_function(f"{ator}.y < {y}")
        if celular:
            cdp.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})
            cdp.detach()
        else:
            page.keyboard.up("ArrowUp")


if __name__ == "__main__":
    unittest.main(verbosity=2)
