"""Run the Python reference flow on a loopback copy of the offline demo."""

from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from threading import Thread

from seleniumbase import SB

DEMO = (
    Path(__file__).resolve().parents[2]
    / "examples/offline_examples/demo_page.html"
)


class Demo(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/":
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(DEMO.read_bytes())


def main():
    with HTTPServer(("127.0.0.1", 0), Demo) as server:
        worker = Thread(target=server.serve_forever, daemon=True)
        worker.start()
        try:
            with SB(headless=True, raise_test_failure=True) as sb:
                url = f"http://127.0.0.1:{server.server_port}/"
                sb.goto(url)
                assert sb.get_current_url() == url
                assert sb.find_element("#myTextInput") == sb.find_element(
                    "//input[@id='myTextInput']"
                )
                assert len(sb.find_elements("input")) > 1
                assert sb.find_elements("#missing") == []
                sb.type("#myTextInput", "old")
                sb.fill("#myTextInput", "new")
                sb.send_keys("#myTextInput", "!")
                assert sb.get_attribute("#myTextInput", "value") == "new!"
                sb.click("#myButton")
                assert sb.get_text("#pText") == "This Text is Purple"
                assert (
                    sb.execute_script("return document.title")
                    == "Web Testing Page"
                )
                sb.execute_script("""
                    const p = document.createElement("p");
                    p.id = "wait-test";
                    p.hidden = true;
                    document.body.append(p);
                    setTimeout(() => {
                        const next = p.cloneNode();
                        next.hidden = false;
                        next.textContent = "ready";
                        p.replaceWith(next);
                    }, 500);
                """)
                sb.wait_for_element_visible("#wait-test", timeout=3)
                assert sb.get_text("#wait-test") == "ready"
                sb.execute_script("""
                    let doc = document;
                    for (const id of ["outer", "inner"]) {
                        const frame = doc.createElement("iframe");
                        frame.id = id;
                        doc.body.append(frame);
                        doc = frame.contentDocument;
                    }
                    doc.body.innerHTML = "<p>Nested</p>";
                """)
                sb.switch_to_frame("#outer")
                sb.switch_to_frame("#inner")
                assert sb.get_text("p") == "Nested"
                sb.switch_to_parent_frame()
                assert sb.is_element_present("#inner")
                sb.switch_to_default_content()
                sb.execute_script("window.accepted = confirm('Continue?')")
                sb.dismiss_alert()
                assert sb.execute_script("return window.accepted") is False
                sb.execute_script("window.accepted = confirm('Continue?')")
                sb.accept_alert()
                assert sb.execute_script("return window.accepted") is True
                handle = sb.driver.current_window_handle
                sb.open_new_tab()
                assert sb.driver.current_window_handle != handle
                sb.driver.close()
                sb.switch_to_window(handle)
                assert sb.get_current_url() == url
        finally:
            server.shutdown()
            worker.join()
    print("Local Python reference flow passed")


if __name__ == "__main__":
    main()
