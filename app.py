import os, sys, webview
def resource_path(name):
    root = sys._MEIPASS if getattr(sys, "frozen", False) else os.path.dirname(os.path.abspath(__file__))
    return os.path.join(root, name)
if __name__ == "__main__":
    webview.create_window("FAMEYO GMAIL CORE", url=resource_path("app/index.html"),
                          width=1180, height=820, min_size=(850, 600),
                          background_color="#090a0d")
    webview.start()
